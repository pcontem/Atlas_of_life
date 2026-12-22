"""Read the entry files (entries/**/*.yaml) fast, however many there are.

    from entries_io import load
    e = load(path)          # same result as yaml.safe_load(path.read_text())

Two things make it fast:
  1. libyaml's C parser when PyYAML has it (about ten times faster than the Python one, same result);
  2. a cache of the parsed entries in .cache/entries/ (not in git), one file per folder of entries/. Every item is
     stored under the SHA-256 of the file's text, so an edited file is always read again: the cache can be missing or
     old, never wrong. fmt.py keeps there, in the same way, the texts it has already found to be in canonical layout.

check.yml keeps .cache/ between runs, so a check parses and formats only the files that changed.
ATLAS_NO_CACHE=1 ignores the cache; deleting .cache/ is always safe.
"""
import atexit, hashlib, os, pathlib, pickle, sys
import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
ENTRIES = ROOT / "entries"
CACHE = ROOT / ".cache/entries"
USE_CACHE = not os.environ.get("ATLAS_NO_CACHE")
LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
# what the stored objects depend on besides the text; a change of any of these discards the cache
VERSION = f"1 yaml-{yaml.__version__} {LOADER.__name__} py-{sys.version_info[0]}.{sys.version_info[1]}"


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def read_store(name, version=VERSION):
    """A cache file's content, or {} when it is missing, unreadable or of another version."""
    if not USE_CACHE:
        return {}
    try:
        v, data = pickle.loads((CACHE / f"{name}.pickle").read_bytes())
        return data if v == version else {}
    except Exception:  # a damaged cache is only a slower run
        return {}


def write_store(name, data, version=VERSION):
    if not USE_CACHE:
        return
    try:
        CACHE.mkdir(parents=True, exist_ok=True)
        tmp = CACHE / f"{name}.{os.getpid()}.tmp"
        tmp.write_bytes(pickle.dumps((version, data), protocol=pickle.HIGHEST_PROTOCOL))
        tmp.replace(CACHE / f"{name}.pickle")
    except OSError:
        pass


_shards, _dirty = {}, set()  # folder of entries/ -> {relative path: (digest, pickled entry)}


def load(p):
    """The parsed YAML of an entry file; a new object on every call, so the caller may change it."""
    p = pathlib.Path(p)
    text = p.read_text()
    try:
        rel = p.relative_to(ENTRIES)
    except ValueError:
        return yaml.load(text, Loader=LOADER)
    shard, key, h = rel.parts[0], rel.as_posix(), digest(text)
    if shard not in _shards:
        _shards[shard] = read_store(shard)
    hit = _shards[shard].get(key)
    if hit and hit[0] == h:
        return pickle.loads(hit[1])
    e = yaml.load(text, Loader=LOADER)
    _shards[shard][key] = (h, pickle.dumps(e, protocol=pickle.HIGHEST_PROTOCOL))
    _dirty.add(shard)
    return e


@atexit.register
def save():
    for s in _dirty:
        write_store(s, {k: v for k, v in _shards[s].items() if (ENTRIES / k).exists()})
    _dirty.clear()

"""Rewrite every entry file in the canonical YAML layout (key order kept, short lists inline).

    python3 scripts/fmt.py          # rewrite in place
    python3 scripts/fmt.py --check  # exit 1 if any file is not formatted

Run after editing entries so diffs stay small and reviewable. Files whose text was already found to be canonical are
skipped (.cache/, see entries_io.py); the others are formatted on all processor cores.
"""
import contextlib, functools, hashlib, pathlib, sys
import yaml

from entries_io import LOADER, digest, read_store, write_store

ROOT = pathlib.Path(__file__).resolve().parents[1]


class Dumper(yaml.SafeDumper):
    pass


def _str(d, s):
    return d.represent_scalar("tag:yaml.org,2002:str", s, style="|" if "\n" in s else None)


def _list(d, v):
    flow = all(isinstance(x, (int, float, str, type(None))) for x in v) and sum(len(str(x)) for x in v) < 70
    return d.represent_sequence("tag:yaml.org,2002:seq", v, flow_style=flow)


Dumper.add_representer(str, _str)
Dumper.add_representer(list, _list)


def dumps(obj):
    return yaml.dump(obj, Dumper=Dumper, sort_keys=False, allow_unicode=True, width=110)


def canonical(text):
    return dumps(yaml.load(text, Loader=LOADER))


def pool_for(n):
    """Worker processes for n files; none for a few files, or where processes cannot be forked."""
    if n <= 200:
        return contextlib.nullcontext()
    here = str(ROOT / "scripts")
    sys.path[:] = [x for x in sys.path if x != here]  # scripts/queue.py would hide the standard `queue` module
    import multiprocessing
    if "fork" not in multiprocessing.get_all_start_methods():
        return contextlib.nullcontext()
    return multiprocessing.get_context("fork").Pool()


def main():
    check = "--check" in sys.argv
    # the texts known to be canonical, valid for this version of the layout rules (this file) and of PyYAML
    version = f"{hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest()} yaml-{yaml.__version__}"
    known = read_store("_fmt", version) or set()
    texts = {p: p.read_text() for p in sorted((ROOT / "entries").rglob("*.yaml"))}
    seen = {p: digest(t) for p, t in texts.items()}
    todo = [p for p in texts if seen[p] not in known]
    bad = []
    with pool_for(len(todo)) as pool:
        run = functools.partial(pool.imap, chunksize=50) if pool else map
        for p, new in zip(todo, run(canonical, [texts[p] for p in todo])):
            if new != texts[p]:
                bad.append(p.relative_to(ROOT))
                if check:
                    del seen[p]
                else:
                    p.write_text(new)
                    seen[p] = digest(new)
    if set(seen.values()) != known:
        write_store("_fmt", set(seen.values()), version)
    if check and bad:
        print("not formatted:", *bad, sep="\n  ")
        sys.exit(1)
    print(f"{'unformatted' if check else 'formatted'}: {len(bad)} file(s)")


if __name__ == "__main__":
    main()

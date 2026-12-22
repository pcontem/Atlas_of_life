"""Offline tests of the cached entry reader (scripts/entries_io.py) and of fmt.py on top of it: the cache may be
missing, damaged or out of date, and the result must always be that of reading the file itself."""
import pathlib, subprocess, sys, tempfile, shutil

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import yaml  # noqa: E402
import entries_io as io  # noqa: E402

with tempfile.TemporaryDirectory() as d:
    d = pathlib.Path(d)
    io.ENTRIES, io.CACHE, io.USE_CACHE = d / "entries", d / "cache", True
    p = io.ENTRIES / "vol/genera/Aus.yaml"
    p.parent.mkdir(parents=True)

    def fresh():  # what a new process sees: only the files on disk
        io.save()
        io._shards.clear()

    p.write_text("name: Aus\nsize: [1, 2]\n")
    a = io.load(p)
    a["size"].append(3)  # the caller may change its copy
    assert io.load(p) == {"name": "Aus", "size": [1, 2]}
    fresh()
    assert (io.CACHE / "vol.pickle").exists()
    parse, io.yaml.load = io.yaml.load, None  # an unchanged file is not parsed again
    assert io.load(p)["name"] == "Aus"
    io.yaml.load = parse
    p.write_text("name: Bus\nsize: [1, 2]\n")  # an edited file is
    fresh()
    assert io.load(p)["name"] == "Bus"
    fresh()
    (io.CACHE / "vol.pickle").write_bytes(b"damaged")
    assert io.load(p)["name"] == "Bus"
    p.unlink()  # a deleted file leaves the cache
    (p.parent / "Cus.yaml").write_text("name: Cus\n")
    io.load(p.parent / "Cus.yaml")
    fresh()
    assert set(io.read_store("vol")) == {"vol/genera/Cus.yaml"}
    assert io.read_store("vol", "another version") == {}

# fmt.py --check, few files (one process) and many (a pool): finds a badly formatted file with and without its cache
with tempfile.TemporaryDirectory() as d:
    d = pathlib.Path(d)
    (d / "scripts").mkdir()
    for f in ("fmt.py", "entries_io.py", "queue.py"):
        shutil.copy(ROOT / "scripts" / f, d / "scripts" / f)
    g = d / "entries/vol/genera"
    g.mkdir(parents=True)
    run = lambda *a: subprocess.run([sys.executable, d / "scripts/fmt.py", *a], capture_output=True, text=True)
    for n in (3, 300):
        for k in range(n):
            (g / f"G{k}.yaml").write_text(f"name: G{k}\nsize: [1, 2]\n")
        assert run("--check").returncode == 0, run("--check").stderr
        (g / "G1.yaml").write_text("name:   G1\n")
        for _ in range(2):  # a failure is not remembered as good
            r = run("--check")
            assert r.returncode == 1 and "G1.yaml" in r.stdout and "G2.yaml" not in r.stdout, r
        assert run().returncode == 0 and (g / "G1.yaml").read_text() == "name: G1\n"
        assert run("--check").returncode == 0

# the C parser reads real entries like the Python one
for p in sorted((ROOT / "entries").glob("*/_volume.yaml")) + sorted((ROOT / "entries/pterosauria").rglob("*.yaml"))[:40]:
    t = p.read_text()
    assert yaml.load(t, Loader=io.LOADER) == yaml.safe_load(t), p
print("entries_io: ok")

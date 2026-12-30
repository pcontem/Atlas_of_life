"""Offline tests of scripts/deferred.py (living genera a selective volume leaves for later). Run: python3 tests/test_deferred.py"""
import json, pathlib, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "scripts"), str(ROOT / "scripts/fetch")]
import atlas as A  # noqa: E402  (first: scripts/queue.py must not shadow the standard library)
import coverage as CV  # noqa: E402
import deferred as D  # noqa: E402

with tempfile.TemporaryDirectory() as t:
    t = pathlib.Path(t)
    W = lambda p, s: ((t / p).parent.mkdir(parents=True, exist_ok=True), (t / p).write_text(s))
    G = lambda f, living=True: dict(sources=["col"], extant=living, family=f, order="Mantodea", conflicts=[])
    assert D.all_deferred(t) == {} and D.selective(t) == []
    W("entries/bugs/_volume.yaml", "title: Bugs\nliving_genera: selected\n")
    W("entries/other/_volume.yaml", "title: Other\n")
    W("entries/bugs/genera/Star.yaml", "name: Star\n")
    W("entries/other/excluded.yaml", "- {name: Dubius}\n")
    assert "missing" in D.problems("bugs", [], t)[0]
    valid = dict(Star=G("Aidae"), Plain=G("Aidae"), Dull=G("Bidae"), Drab=G("Bidae"), Fossil=G("Bidae", False), Dubius=G("Aidae"), Chosen=G("Bidae"))
    W("data/raw/bugs/census.json", json.dumps(dict(volume="bugs", clades=["Mantodea"], exclude=["X"], pbdb_base="Mantodea^X", col_bases=["Mantodea"], valid=valid)))
    W("data/census/selected/bugs.yaml", "Star: {why: appearance, note: Petal-like legs.}\nChosen: {why: representative}\n")
    # not deferred: written, chosen, excluded, extinct
    assert D.all_deferred(t) == dict(Plain="bugs", Dull="bugs", Drab="bugs")
    assert D.problems("bugs", ["Star"], t) == [] and "Plain" in D.problems("bugs", ["Star", "Plain"], t)[0]
    r = D.complete("bugs", root=t)
    assert len(r) == 1 and r[0] == dict(volume="bugs", clade="Mantodea", exclude="X", pbdb="Mantodea^X", living="Mantodea", genera="Drab,Dull,Plain", run=1, merge=True), r
    assert [x["genera"] for x in D.complete("bugs", ["Bidae"], root=t)] == ["Drab,Dull"]
    assert [x["genera"] for x in D.complete("bugs", cap=1, root=t)] == ["Plain", "Drab", "Dull"]
    # writing a genus takes it off; dropping the flag brings everything back
    W("entries/bugs/genera/Plain.yaml", "name: Plain\n")
    assert set(D.all_deferred(t)) == {"Dull", "Drab"}
    W("entries/bugs/_volume.yaml", "title: Bugs\n")
    assert D.all_deferred(t) == {}

# coverage: deferred genera are not a gap and no request is proposed for them, but a real gap still shows
P = lambda n, f: dict(taxon_name=n, taxon_attr="Smith 2001", family=f, order="Mantodea")
c = dict(pbdb_genera=[P("Star", "Aidae"), P("Plain", "Aidae"), P("Gap", "Cidae")], pbdb_invalid=[], gbif={}, col={}, wiki={}, leads=[])
cv = CV.coverage(c, dict(entries={"Star": "bugs"}, excluded={}, backbone=set(), not_written={}, deferred={"Plain": "bugs"}))
st = {x["family"]: x for x in cv["lineages"]}
assert st["Aidae"]["status"] == "selected" and st["Aidae"]["deferred"] == 1 and st["Cidae"]["status"] == "missing"
assert cv["totals"]["valid"] == 3 and cv["totals"]["missing"] == 1 and cv["totals"]["deferred"] == 1
assert all("Plain" not in json.dumps(x) for x in cv["requests"])
assert "1 living genera deferred on purpose" in CV.report("t", ["Mantodea"], [], cv, "2026-12-30")
print("test_deferred: all passed")

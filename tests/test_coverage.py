"""Offline tests of scripts/fetch/coverage.py (lineages complete / partial / missing and the requests that fill them) and
of the "merge" mode of scripts/fetch/atlas.py. Run: python3 tests/test_coverage.py"""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts/fetch"))
import atlas as A  # noqa: E402
import coverage as CV  # noqa: E402

P = lambda n, fam, order, **k: dict(taxon_name=n, taxon_attr="Smith 2001", family=fam, order=order, **k)
c = dict(
    pbdb_genera=[P("Aa", "Alphidae", "Oneiformes"), P("Ab", "Alphidae", "Oneiformes"),            # complete family
                 P("Ba", "Betidae", "Oneiformes"), P("Bb", "Betidae", "Oneiformes"),            # partial family
                 P("Ga", "Gammidae", "Oneiformes"), P("Gb", "Gammidae", "Oneiformes"),          # missing family, order partly covered
                 P("Da", "Deltidae", "Twoiformes"), P("Ea", "Epsilidae", "Twoiformes"),         # whole order missing
                 P("Xa", "NO_FAMILY_SPECIFIED", "Twoiformes", parent_name="Basaltwo"),          # no family: PBDB parent stands in
                 P("Sx", "Alphidae", "Oneiformes")],                                            # excluded on purpose
    pbdb_invalid=[], gbif={"Gc": dict(status="ACCEPTED", family="Gammidae", order="Oneiformes")},   # GBIF-only: doubtful
    col={"Bc": dict(family="Betidae", order="Oneiformes", species=[])}, wiki={}, leads=[])
atlas = dict(entries={"Aa": "vol1", "Ab": "vol1", "Ba": "vol1"}, excluded={"Sx": "junior synonym"}, backbone={"Gb"}, not_written={})
assert CV.lineage("Xa", dict(c, _pb={r["taxon_name"]: r for r in c["pbdb_genera"]})) == ("Twoiformes", "Basaltwo (PBDB parent; no family)")
cv = CV.coverage(c, atlas, cap=400)
st = {(L["order"], L["family"]): L for L in cv["lineages"]}
assert st[("Oneiformes", "Alphidae")]["status"] == "complete" and st[("Oneiformes", "Alphidae")]["excluded"] == ["Sx"]
b = st[("Oneiformes", "Betidae")]
assert b["status"] == "partial" and b["missing_genera"] == ["Bb", "Bc"] and b["living_missing"] == 1 and b["volumes"] == {"vol1": 1}
assert st[("Oneiformes", "Gammidae")]["status"] == "missing" and st[("Oneiformes", "Gammidae")]["missing_genera"] == ["Ga", "Gb"]
assert cv["totals"]["covered"] == 3 and cv["totals"]["missing"] == 7 and "Gc" in cv["doubtful"]
o = {x["order"]: x for x in cv["orders"]}
assert o["Oneiformes"]["status"] == "partial" and o["Twoiformes"]["status"] == "missing"
R = cv["requests"]
kinds = [(r["kind"], r["request"].get("clade"), r["request"].get("volume")) for r in R]
assert ("new volume", "Twoiformes", "twoiformes") in kinds, kinds                    # the whole missing order at once
assert ("new volume", "Gammidae", "oneiformes") in kinds, kinds                      # missing family of a partly covered order
add = next(r for r in R if r["kind"] == "add to volume")
assert add["request"] == dict(volume="vol1", clade="Betidae", genera="Bb,Bc", extra="Bb,Bc", merge=True, run=1)
md = CV.report("t", ["Oneiformes", "Twoiformes"], [], cv, "2026-12-02")
assert "3 of 10 valid genera" in md and "Missing lineages" in md and '"merge": true' in md, md[:400]
# a large missing order is cut into volumes of at most `cap` genera, family by family
big = [P(f"F{i}g{k}", f"Fam{i}idae", "Bigiformes") for i in range(5) for k in range(30)]
cv2 = CV.coverage(dict(c, pbdb_genera=big, col={}, gbif={}), dict(atlas, entries={}, excluded={}), cap=70)
sizes = [r["genera"] for r in cv2["requests"]]
assert sizes == [60, 60, 30] and all(r["kind"] == "new volume" for r in cv2["requests"]), sizes
assert CV.chunks([("a", 50), ("b", 30), ("c", 10)], 60) == [["a"], ["b", "c"]]

# merge: new data joins the raw files of a volume already harvested
old = dict(downloaded="2026-11-01", records=[dict(taxon_name="Aa", x=1)], pages={"Aa": 1}, rows=["r1"])
new = dict(downloaded="2026-12-02", records=[dict(taxon_name="Bb", x=2), dict(taxon_name="Aa", x=3)], pages={"Bb": 2}, rows=["r1", "r2"])
m = A.merge(old, new)
assert m["downloaded"] == "2026-12-02" and m["pages"] == {"Aa": 1, "Bb": 2} and m["rows"] == ["r1", "r2"]
assert sorted((r["taxon_name"], r["x"]) for r in m["records"]) == [("Aa", 3), ("Bb", 2)]
assert A.merge(["a"], ["a", "b"]) == ["a", "b"] and A.merge({"files": {"x": 1}}, {"files": {"y": 2}}) == {"files": {"x": 1, "y": 2}}
print("test_coverage: all passed")

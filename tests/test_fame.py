"""Offline tests of scripts/fetch/fame.py and the spotlight weights (scripts/spotlight.py). Run: python3 tests/test_fame.py"""
import pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts/fetch"))
sys.path.insert(0, str(ROOT / "scripts"))
import fame, spotlight  # noqa: E402

# article of an entry: the cited revision, else the genus name
assert fame.article_of({"name": "Acanthisitta", "sources": [{"kind": "encyclopedia",
    "url": "https://en.wikipedia.org/w/index.php?title=Rifleman_(bird)&oldid=1"}]}) == "Rifleman (bird)"
assert fame.article_of({"name": "Xus", "sources": [{"kind": "database", "url": "https://paleobiodb.org"}]}) == "Xus"

# normalisation + redirect chain, missing pages dropped, null days counted as 0
resp = {"query": {"normalized": [{"from": "rifleman (bird)", "to": "Rifleman (bird)"}],
                  "redirects": [{"from": "Tyrannosaurus rex", "to": "Tyrannosaurus"}],
                  "pages": [{"title": "Rifleman (bird)", "pageviews": {"2026-12-01": 10, "2026-12-02": None},
                             "pageprops": {"wikibase_item": "Q1"}},
                            {"title": "Tyrannosaurus", "pageviews": {"d": 5000}, "pageprops": {"wikibase_item": "Q2"}},
                            {"title": "Nope", "missing": True}]}}
got = fame.parse_query(resp, ["rifleman (bird)", "Tyrannosaurus rex", "Nope"])
assert got == {"rifleman (bird)": ("Rifleman (bird)", 10, "Q1"), "Tyrannosaurus rex": ("Tyrannosaurus", 5000, "Q2")}, got
assert fame.parse_sitelinks({"entities": {"Q2": {"sitelinks": {"enwiki": {}, "ptwiki": {}, "commonswiki": {},
                                                              "specieswiki": {}, "enwikiquote": {}}}}}) == {"Q2": 2}

# percentiles with ties
p = spotlight.percentiles({"a": 1, "b": 1, "c": 5})
assert p["a"] == p["b"] == 0.25 and p["c"] == 1.0, p

# weights: fame and oddity raise a genus, the big group is damped, hide removes, boost gives interest 1
img = [{"kind": "life", "review": "accepted"}]
gen = [dict(name=f"P{i}", vol="big", clade="fam", images=img, _spot=None) for i in range(30)]
gen += [dict(name="Famous", vol="small", clade="c1", images=img, _spot=None),
        dict(name="Odd", vol="small", clade="c2", images=img, _spot={"oddity": 3, "oddity_why": "x"}),
        dict(name="Plain", vol="small", clade="c3", images=img, _spot=None),
        dict(name="Hidden", vol="small", clade="c3", images=img, _spot={"override": "hide"}),
        dict(name="NoPic", vol="small", clade="c3", images=[{"kind": "fossil"}], _spot=None)]
tree = [["fam", "fam", "root", "", "", "c", 1], ["c1", "c1", "root", "", "", "c", 1], ["c2", "c2", "root", "", "", "c", 1],
        ["c3", "c3", "root", "", "", "c", 1]] + [[g["name"], g["name"], g["clade"], "e", "", "g", 1] for g in gen]
cfg = dict(fame={"views": 0.6, "sitelinks": 0.4}, singularity={"distinct": 0.35, "size": 0.15, "oddity": 0.5},
           floor=0.05, damping=0.5, ed_levels=8, groups={})
rec, groups = spotlight.scores(gen, tree, cfg, fame={"Famous": {"views60": 10 ** 6, "sitelinks": 100}})
assert "Hidden" not in rec and "NoPic" not in rec
assert rec["Famous"]["sp"] > rec["Plain"]["sp"] and rec["Odd"]["sp"] > rec["Plain"]["sp"], rec
assert rec["P0"]["sp"] < rec["Plain"]["sp"], (rec["P0"], rec["Plain"])   # crowded group and crowded clade
assert max(r["sp"] for r in rec.values()) == 1000 and min(r["sp"] for r in rec.values()) >= 1
assert set(groups) == {"big", "small"}
# a tiny group gets no more than a group of min_group genera, and the star factor lifts only the best known
r2, _ = spotlight.scores(gen, tree, dict(cfg, min_group=30, star=6, star_power=30), fame={"Famous": {"views60": 10 ** 6, "sitelinks": 100}})
ratio = lambda r: r["Famous"]["sp"] / r["Odd"]["sp"]
assert r2["P0"]["sp"] / r2["Plain"]["sp"] > rec["P0"]["sp"] / rec["Plain"]["sp"] and ratio(r2) > 3 * ratio(rec)
print("test_fame: ok")

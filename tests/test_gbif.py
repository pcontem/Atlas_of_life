"""Offline tests of scripts/fetch/gbif.py and scripts/distribution.py with fake GBIF answers."""
import concurrent.futures.thread  # before scripts/ joins sys.path (scripts/queue.py would shadow the stdlib queue)
import json, pathlib, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts/fetch"))
sys.path.insert(0, str(ROOT / "scripts"))
import gbif as G
import distribution as D

G.time.sleep = lambda s: None
calls = []


def fake(url, params=None):
    calls.append((url, params))
    if url.endswith("/species/match"):
        return {"Anas": dict(matchType="EXACT", rank="GENUS", status="ACCEPTED", kingdom="Animalia", usageKey=2498,
                             family="Anatidae", order="Anseriformes", **{"class": "Aves"}),
                "Dodo": dict(matchType="FUZZY", rank="GENUS"),
                "Oldname": dict(matchType="EXACT", rank="GENUS", status="SYNONYM", kingdom="Animalia")}[params["name"]]
    if url.endswith("/occurrence/search") and params.get("gadmGid"):
        g = params["gadmGid"]
        return dict(results=[{"level1Gid": "USA.5_1", "level1Name": "California", "level2Gid": "USA.5.1_1", "level2Name": "Alameda"}])
    if url.endswith("/occurrence/search") and str(params.get("facet", "")).startswith("gadmLevel"):
        lv = params["facet"][9]
        return dict(count=10000, facets=[dict(field="x", counts=[dict(name={"1": "USA.5_1", "2": "USA.5.1_1", "3": "USA.5.1.1_1"}[lv], count=40)])])
    if url.endswith("/occurrence/search"):
        assert "FOSSIL_SPECIMEN" not in params["basisOfRecord"] and "LIVING_SPECIMEN" not in params["basisOfRecord"]
        if params.get("establishmentMeans"):
            return dict(count=60, facets=[dict(field="COUNTRY", counts=[dict(name="NZ", count=60)])])
        return dict(count=10000, facets=[dict(field="COUNTRY", counts=[dict(name="US", count=9000), dict(name="NZ", count=100),
                                                                     dict(name="IS", count=3), dict(name="FR", count=8)])])
    if url.endswith("/enumeration/country"):
        return [dict(iso2="US", title="United States of America", gbifRegion="NORTH_AMERICA")]
    return None


def test_match_and_counts():
    r = G.genus_record(fake, "Anas", {"family": "Anatidae", "class": "Aves"})
    assert r["matched"] and r["key"] == 2498 and r["records"] == 10000 and r["countries"]["US"] == 9000, r
    assert r["introduced"] == {"NZ": 60}
    p = [c for c in calls if c[0].endswith("/species/match")][-1][1]
    assert p["family"] == "Anatidae" and p["kingdom"] == "Animalia" and p["rank"] == "GENUS"
    assert not G.genus_record(fake, "Dodo", {})["matched"]
    assert "synonym" in G.genus_record(fake, "Oldname", {})["reason"]


def test_rule():
    r = G.genus_record(fake, "Anas", {})
    keep, intro = D.countries_of(r)
    assert keep == ["NZ", "US"], keep        # IS: 3 records; FR: 8 records but 0.08 % of 10,000
    assert intro == ["NZ"], intro            # 60 of 100 New Zealand records are flagged as introduced
    b = D.block(r, "2026-12-01", {"summary": "Kept.", "note": ""})
    assert b["summary"] == "Kept." and b["gbif_key"] == 2498 and b["countries"] == ["NZ", "US"]
    nb = D.block(dict(matched=False, reason="no exact genus match (FUZZY)"), "2026-12-01", None)
    assert nb["countries"] == [] and "FUZZY" in nb["note"]


def test_levels_and_names():
    r = G.genus_record(fake, "Anas", {})
    assert r["levels"]["1"] == {"USA.5_1": 40} and r["levels"]["2"] == {"USA.5.1_1": 40}, r["levels"]
    names = {}
    assert G.resolve_names(fake, {"Anas": r}, names, 1) == 1  # level 3 unit has no name in the fake record
    assert names == {"USA.5_1": "California", "USA.5.1_1": "Alameda"}, names
    b = D.block(r, "2026-12-01", None, names, {"USA": "US", "NZL": "NZ"})
    assert [(x["gid"], x["country"], x["level"]) for x in b["regions"]] == [("USA.5_1", "US", 1), ("USA.5.1_1", "US", 2)], b


def test_block_after_formations():
    e = D.with_block(dict(name="Anas", formations=[], fossil_material={}), dict(countries=["US"]))
    assert list(e) == ["name", "formations", "distribution", "fossil_material"]


if __name__ == "__main__":
    for t in (test_match_and_counts, test_rule, test_levels_and_names, test_block_after_formations):
        t()
    print("gbif tests passed")

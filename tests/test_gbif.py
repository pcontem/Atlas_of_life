"""Offline tests of scripts/fetch/gbif.py and scripts/distribution.py with fake GBIF answers."""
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
                "Oldname": dict(matchType="EXACT", rank="GENUS", status="SYNONYM", kingdom="Animalia"),
                "Panthera": dict(matchType="HIGHERRANK", rank="FAMILY")}[params["name"]]
    if url.endswith("/species/search"):   # a homonym: the moth genus and the cat genus
        return dict(results=[dict(key=1, canonicalName="Panthera", kingdom="Animalia", taxonomicStatus="ACCEPTED", family="Geometridae", order="Lepidoptera"),
                             dict(key=5219404, canonicalName="Panthera", kingdom="Animalia", taxonomicStatus="ACCEPTED", family="Felidae", order="Carnivora")])
    if url.endswith("/occurrence/search"):
        b = params["basisOfRecord"]
        assert not set(b) & {"FOSSIL_SPECIMEN", "LIVING_SPECIMEN", "MATERIAL_SAMPLE", "OCCURRENCE"}, b
        obs = "HUMAN_OBSERVATION" in b
        def facet(d):
            return dict(count=sum(d.values()), facets=[dict(field="COUNTRY", counts=[dict(name=c, count=n) for c, n in d.items()])])
        if params.get("degreeOfEstablishment"):   # captive zoo animals: 30 of the 40 observations in FR
            return facet({"FR": 30} if obs else {})
        if params.get("establishmentMeans") == ["MANAGED"]:
            return facet({"FR": 20} if obs else {})
        if params.get("establishmentMeans"):
            return facet({"NZ": 60} if obs else {})
        return facet({"US": 9000, "NZ": 100, "IS": 3, "FR": 40} if obs else {"US": 5, "BR": 500, "NZ": 1})
    if url.endswith("/enumeration/country"):
        return [dict(iso2="US", title="United States of America", gbifRegion="NORTH_AMERICA")]
    return None


def test_match_and_counts():
    r = G.genus_record(fake, "Anas", {"family": "Anatidae", "class": "Aves"})
    assert r["matched"] and r["key"] == 2498 and r["obs"]["records"] == 9143 and r["obs"]["countries"]["US"] == 9000, r
    assert r["obs"]["captive"] == {"FR": 30} and r["obs"]["introduced"] == {"NZ": 60}
    assert r["spec"]["countries"]["BR"] == 500
    p = [c for c in calls if c[0].endswith("/species/match")][-1][1]
    assert p["family"] == "Anatidae" and p["kingdom"] == "Animalia" and p["rank"] == "GENUS"
    assert not G.genus_record(fake, "Dodo", {})["matched"]
    r = G.genus_record(fake, "Panthera", {"family": "Felidae", "order": "Carnivora"})   # homonym resolved by the family hint
    assert r["matched"] and r["key"] == 5219404, r
    assert "synonym" in G.genus_record(fake, "Oldname", {})["reason"]


def test_rule():
    r = G.genus_record(fake, "Anas", {})
    keep, intro = D.countries_of(r)
    # only observations count: the 500 specimens in BR never do;
    # IS: 3 records; FR: 40 - 30 captive = 10 records but 0.1 % of 9110 is 9.1, so it stays (10 >= 9.1)
    assert keep == ["FR", "NZ", "US"], keep
    assert intro == ["NZ"], intro            # 60 of 100 New Zealand records are flagged as introduced
    few = {"obs": dict(countries={"US": 10}), "spec": dict(countries={"BR": 500})}
    assert D.countries_of(few)[0] == ["US"]        # no fallback to specimens, however few the observations
    zoo = {"obs": dict(countries={"US": 80, "FR": 10}, captive={"FR": 10}), "spec": dict(countries={"FR": 99})}
    assert D.countries_of(zoo)[0] == ["US"]        # every French observation is a captive animal
    b = D.block(r, "2026-12-01", {"summary": "Kept.", "note": ""})
    assert b["summary"] == "Kept." and b["gbif_key"] == 2498 and b["countries"] == ["FR", "NZ", "US"]
    nb = D.block(dict(matched=False, reason="no exact genus match (FUZZY)"), "2026-12-01", None)
    assert nb["countries"] == [] and "FUZZY" in nb["note"]


def test_block_after_formations():
    e = D.with_block(dict(name="Anas", formations=[], fossil_material={}), dict(countries=["US"]))
    assert list(e) == ["name", "formations", "distribution", "fossil_material"]


if __name__ == "__main__":
    for t in (test_match_and_counts, test_rule, test_block_after_formations):
        t()
    print("gbif tests passed")

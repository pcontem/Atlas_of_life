"""Offline tests of scripts/fetch/atlas.py (census → triage → raw volume file) and of the gap-tolerant entry writing of
scripts/draft_genera.py: network answers are fakes with the shapes PBDB, GBIF, the Catalogue of Life and MediaWiki
return; entries are written into a temporary copy of the repository layout. Run: python3 tests/test_atlas.py"""
import json, pathlib, shutil, sys, tempfile, types
import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts/fetch"))
sys.path.insert(0, str(ROOT / "scripts"))
import atlas as A  # noqa: E402
import draft_genera as D  # noqa: E402
import validate as VAL  # noqa: E402

# ---- small pure functions
assert A.pbdb_base(["Theropoda"], ["Maniraptora", "Aves"]) == "Theropoda^Maniraptora^Aves"
assert A.pbdb_base(["A", "B"], []) == "A,B" and A.split(" a, b ,,") == ["a", "b"]
assert A.age_from_range("{{fossil range|Rupelian}}")[:2] == (33.9, 27.3)
assert A.age_from_range("{{fossil range|83.6|66}}")[:2] == (83.6, 66.0)
a = A.age_from_range("<br/>[[Late Oligocene]] (Chattian), ~{{fossilrange|26}}")
assert a[:2] == (26.0, 26.0) and a[2] == "Chattian", a
assert A.age_from_range("[[Pleistocene]]")[2] == "Pleistocene"
assert A.age_from_range("Recent") is None and A.age_from_range("") is None

# ---- triage
atlas = dict(entries={"Oldbird": "aves5", "Mine": "testvol"}, excluded={"Sunkus": "nomen dubium"}, backbone=set(),
             not_written={"Misspelt": dict(reason="misspelling"), "Nosource": dict(reason="no source")})
P = lambda n, **k: dict(taxon_name=n, taxon_attr="Smith 2001", **k)
c = dict(
    pbdb_genera=[P("Fossilus", firstapp_max_ma=50, lastapp_min_ma=40, family="Fooidae"), P("Livus", is_extant="extant"),
                 P("Synus", difference="subjective synonym of", accepted_name="Fossilus"), P("Tracksus", flags="I"), P("Flaggedus", flags="F"),
                 P("Oldbird"), P("Mine"), P("Nosource"), P("Misspelt"), P("Sunkus")],
    pbdb_invalid=[P("Dubius", difference="nomen dubium"), P("Wikirescued", difference="nomen dubium")],
    gbif={"Livus": dict(status="ACCEPTED", family="Fooidae"), "Gbifonly": dict(status="ACCEPTED", family="Fooidae", authority="X 1900", key=1),
          "Gbifsyn": dict(status="SYNONYM", accepted="Livus"), "Colus": dict(status="ACCEPTED")},
    col={"Livus": dict(family="Fooidae", order="Fooiformes", species=[]), "Colus": dict(family="Baridae", species=[])},
    wiki={"Wikius": dict(title="Wikius", genus=True), "Wikirescued": dict(title="Wikirescued", genus=True),
          "Notagenus": dict(title="Notagenus", genus=False)},
    leads=[dict(name="Newus", title="Newus bar gen. et sp. nov."), dict(name="Fossilus", title="x")])
t = A.triage(c, atlas, "testvol", extra=["Ownerpick", "Flaggedus"])
v = t["valid"]
assert set(v) == {"Fossilus", "Livus", "Mine", "Nosource", "Colus", "Wikius", "Wikirescued", "Ownerpick", "Flaggedus"}, sorted(v)
assert v["Livus"]["extant"] and v["Colus"]["extant"] and not v["Fossilus"]["extant"]
assert v["Livus"]["sources"] == ["pbdb", "col", "gbif"] and v["Wikius"]["sources"] == ["wikipedia"]
assert v["Mine"]["has_entry"] and v["Wikirescued"]["conflicts"] == ["PBDB: nomen dubium"]
assert "subjective synonym of Fossilus" in t["rejected"]["Synus"] and "form taxon" in t["rejected"]["Tracksus"]
assert t["rejected"]["Dubius"] == "PBDB: nomen dubium" and t["rejected"]["Sunkus"].startswith("excluded.yaml")
assert t["rejected"]["Misspelt"] == "not_written.yaml: misspelling" and "GBIF: synonym of Livus" in t["rejected"]["Gbifsyn"]
assert set(t["doubtful"]) == {"Gbifonly"} and t["other_volume"] == {"Oldbird": "aves5"}
assert [x["name"] for x in t["leads"]] == ["Newus"] and "Notagenus" not in v

# ---- the census wiring, against fakes
calls = []


def fake_gbif(name):
    calls.append(("gbif", name))
    return {"Fooidae": {"Livus": dict(status="ACCEPTED", family="Fooidae", order="Fooiformes", cls="Aves")},
            "Excludeda": {"Goneus": dict(status="ACCEPTED", family="Goneidae")}}.get(name)


net = types.SimpleNamespace(
    pbdb=lambda base: ([P("Fossilus", family="Fooidae"), P("Livus", is_extant="extant", family="Fooidae")], {"Fossilus": [dict(taxon_name="Fossilus bar")]},
                       [P("Dubius", difference="nomen dubium")]),
    gbif_genera=fake_gbif,
    col_has=lambda n: n == "Fooidae",
    col_genera=lambda bases, skip: {"Livus": dict(family="Fooidae", order="Fooiformes", species=[dict(name="Livus vivus", authority="Linnaeus, 1758")]),
                                    "Goneus": dict(family="Goneidae", order="", species=[])},
    wiki_pages=lambda cats, depth: ({"Wikius": "Category:Fooidae", "Livus": "Category:Fooidae", "List of foos": "Category:Fooidae",
                                     "Redirus": "Category:Fooidae"}, [], False, {}),
    wiki_texts=lambda titles: {"Wikius": dict(wikitext="{{Automatic taxobox\n| type_species = Wikius bar\n| authority = Jones, 1999\n"
                                                       "| fossil_range = {{fossil range|Rupelian}}\n}}\n'''Wikius''' is an extinct genus of bird."),
                               "Redirus": dict(wikitext="#REDIRECT [[Fossilus]]")},
    literature=lambda terms, since: [dict(title="Newus bar gen. et sp. nov., a bird", doi="10.1/x", year=2025)])
cc = A.run_census("zzvol_test", ["Fooidae"], ["Excludeda"], "Fooidae^Excludeda", 2023, atlas, net=net)
assert cc["wiki"]["Wikius"]["genus"] and not cc["wiki"]["Redirus"]["genus"] and cc["wiki"]["Redirus"]["redirect"] == "Fossilus"
assert "Goneus" not in cc["col"] and "Livus" in cc["col"] and cc["col_bases"] == ["Fooidae"]
assert cc["wikipedia_config"]["wikipedia"]["categories"][0] == "Fooidae"   # automatic categories: the clade first
tt = A.triage(cc, atlas, "zzvol_test")
assert set(tt["valid"]) == {"Fossilus", "Livus", "Wikius"} and tt["leads"][0]["name"] == "Newus"
assert "Newus" in A.report(cc, tt) and "3 valid genera" in A.report(cc, tt)

# ---- raw volume file and gap-tolerant writing, in a temporary repository layout
tmp = pathlib.Path(tempfile.mkdtemp())
try:
    for d in ("data/raw/timescale", "data/census"):
        (tmp / d).mkdir(parents=True)
    shutil.copy(ROOT / "data/raw/timescale/pbdb_ics_2024.json", tmp / "data/raw/timescale")
    vol = tmp / "entries/tvol"
    (vol / "clades").mkdir(parents=True)
    (vol / "genera").mkdir()
    (vol / "_volume.yaml").write_text("title: T\nroot: fooiformes\nattach_to: x\nsize_measure: length\n")
    (vol / "clades/fooiformes.yaml").write_text("id: fooiformes\nname: Fooiformes\n")
    (vol / "clades/fooidae.yaml").write_text("id: fooidae\nname: Fooidae\nparent: fooiformes\n")
    raw = tmp / "data/raw/tvol"
    raw.mkdir(parents=True)
    J = lambda n, o: (raw / n).write_text(json.dumps(o))
    J("pbdb_genera.json", dict(downloaded="2026-12-02", records=[dict(taxon_name="Fossilus", taxon_attr="Smith 2001", family="Fooidae",
                                                                      firstapp_max_ma=50.0, lastapp_min_ma=40.0, early_interval="Eocene", n_occs=1)]))
    J("pbdb_species.json", dict(species={"Fossilus": [dict(taxon_name="Fossilus bar", taxon_attr="Smith 2001", firstapp_max_ma=50.0, lastapp_min_ma=40.0)]}))
    J("pbdb_occs.json", ["Fossilus|Fossilus bar|Fossilus bar|Green River|||US|Wyoming|Ypresian||50|40|col:1|ref:1|0|0|"])
    J("pbdb_colls.json", dict(cols={}))
    J("wiki.json", dict(downloaded="2026-12-02", pages={
        "Fossilus": {"missing": True}, "Livus": {"missing": True},
        "Wikius": dict(title="Wikius", revid=7, about_genus=True, text="Wikius is an extinct genus of bird. It was 20 cm long.",
                       taxobox={"type_species": "Wikius bar", "authority": "Jones, 1999", "fossil_range": "{{fossil range|Rupelian}}"}, cites=[])}))
    J("commons.json", dict(files={}))
    J("phylopic.json", dict(silhouettes={}))
    J("col_living.json", dict(downloaded="2026-12-02", genera={"Livus": dict(url="https://col/x", authority="Linnaeus, 1758", family="Fooidae",
                                                                              order="Fooiformes", species=[dict(name="Livus vivus", authority="Linnaeus, 1758")])}))
    census_j = dict(volume="tvol", clades=["Fooiformes"], exclude=[], date="2026-12-02",
                    valid={n: dict(sources=s, extant=e, conflicts=[], has_entry=False, family="Fooidae", order="Fooiformes", wikipedia=None)
                           for n, s, e in (("Fossilus", ["pbdb"], False), ("Livus", ["col"], True), ("Wikius", ["wikipedia"], False))})
    for mod in (A, D):
        mod.ROOT = tmp
    A._TS = None
    doc = A.build_volume("tvol", census_j)
    g = doc["genera"]
    assert g["Wikius"]["age"]["first_ma"] == 33.9 and g["Wikius"]["authority"]["value"] == "Jones 1999"
    assert g["Wikius"]["type_species"]["value"] == "Wikius bar" and "species" in g["Wikius"]["gaps"] and "formations" in g["Wikius"]["gaps"]
    assert g["Livus"]["age"]["last_ma"] == 0.0 and g["Livus"]["type_species"]["value"] == "Livus vivus" and "distribution" in g["Livus"]["gaps"]
    assert g["Fossilus"]["formations"][0]["formation"] == "Green River" and g["Fossilus"]["type_species"]["value"] == "Fossilus bar"
    assert doc["counts"]["valid"] == 3 and doc["counts"]["living"] == 1
    # every valid genus gets an entry, whatever is missing: fill writes them from the data alone
    R = D.raw("tvol")
    assert D.todo("tvol") == ["Fossilus", "Livus", "Wikius"]
    D.fill(R, "tvol")
    assert D.todo("tvol") == []
    clade_ids = {"fooiformes", "fooidae"}
    for n in ("Fossilus", "Livus", "Wikius"):
        e = yaml.safe_load((vol / "genera" / f"{n}.yaml").read_text())
        assert e["parent"] == "fooidae" and not e["incertae_sedis"], (n, e["parent"])
        assert any(x.startswith("PENDING") for x in e["curation"]["notes"]), e["curation"]["notes"]
        VAL.problems.clear()
        VAL.check_genus(e, vol / "genera" / f"{n}.yaml", clade_ids, set(), measure="length")
        errs = [p for p in VAL.problems if p[0] == "ERROR" and p[1] not in ("I5",)]
        assert not errs, (n, errs)
    w = yaml.safe_load((vol / "genera/Wikius.yaml").read_text())
    assert w["age"]["first_ma"] == 33.9 and "taxobox" in w["age"]["note"] and w["authority"] == "Jones 1999"
    assert w["type_species"] == "Wikius bar" and [x["name"] for x in w["species"]] == ["Wikius bar"]
    lv = yaml.safe_load((vol / "genera/Livus.yaml").read_text())
    assert lv["extant"] is True and lv["type_species"] == "Livus vivus" and lv["fossil_material"]["completeness"] == "unknown"
    # a genus with no age, no authority and no family anywhere is still written: root, incertae sedis, all pending
    D.write(R, "tvol", {"Nothingus": {}})
    e = yaml.safe_load((vol / "genera/Nothingus.yaml").read_text())
    assert e["parent"] == "fooiformes" and e["incertae_sedis"] and e["age"]["first_ma"] is None
    VAL.problems.clear()
    VAL.check_genus(e, vol / "genera/Nothingus.yaml", clade_ids, set(), measure="length")
    # the one thing nothing can replace is a source: a name no source gives is not a valid genus (S1 stays an error)
    assert [p[1] for p in VAL.problems if p[0] == "ERROR"] == ["S1"], VAL.problems
    assert {p[1] for p in VAL.problems} >= {"G4", "G9", "G11", "G12"}
finally:
    shutil.rmtree(tmp)
print("test_atlas: all passed")

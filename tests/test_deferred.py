"""Offline tests of scripts/deferred.py (genera a selective volume leaves for later). Run: python3 tests/test_deferred.py"""
import json, pathlib, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "scripts"), str(ROOT / "scripts/fetch")]
import atlas as A  # noqa: E402,F401  (first: scripts/queue.py must not shadow the standard library)
import coverage as CV  # noqa: E402
import deferred as D  # noqa: E402
import fame as FM  # noqa: E402

with tempfile.TemporaryDirectory() as t:
    t = pathlib.Path(t)
    W = lambda p, s: ((t / p).parent.mkdir(parents=True, exist_ok=True), (t / p).write_text(s))
    G = lambda f, living=True, o="Bugoptera": dict(sources=["col"], extant=living, family=f, order=o, conflicts=[])
    assert D.all_deferred(t) == {} and D.selective(t) == []
    W("entries/bugs/genera/Star.yaml", "name: Star\n")
    W("entries/other/excluded.yaml", "- {name: Dubius}\n")
    SEL = "data/census/selected/bugs.yaml"
    HEAD = "scope: {living: selected, extinct: all, complete: [Mantodea]}\ngenera:\n  Star: {why: appearance, note: Petal-like legs.}\n  Chosen: {why: representative, note: Type genus.}\n"
    W(SEL, HEAD)
    assert "missing" in D.problems("bugs", [], t)[0][0]
    valid = dict(Star=G("Aidae"), Plain=G("Aidae"), Dull=G("Bidae"), Drab=G("Bidae"), Fossil=G("Bidae", False), Dubius=G("Aidae"),
                 Chosen=G("Bidae"), Mantis=G("Mantidae", o="Mantodea"), Lone=G("Cidae"))
    W("data/raw/bugs/census.json", json.dumps(dict(volume="bugs", clades=["Insecta"], exclude=["X"], pbdb_base="Insecta^X", col_bases=["Insecta"], valid=valid)))
    # not deferred: written, chosen, excluded, extinct (scope all), order written whole
    assert D.all_deferred(t) == dict(Plain="bugs", Dull="bugs", Drab="bugs", Lone="bugs")
    err, todo = D.problems("bugs", ["Star", "Mantis"], t)
    assert err == [] and any("fame.json" in x for x in todo) and any(x.startswith("Cidae") for x in todo), (err, todo)
    assert "Plain" in D.problems("bugs", ["Star", "Plain"], t)[0][0]
    # the safety net: a famous genus left out is reported until it is selected or passed over with a note
    W("data/raw/bugs/fame.json", json.dumps(dict(genera=dict(Dull=dict(title="Dull", sitelinks=30, views60=9), Drab=dict(title="Drab", sitelinks=1, views60=10)))))
    assert list(D.review("bugs", root=t)[0]) == ["Dull"] and D.review("bugs", root=t)[1] == ["Cidae"]
    W(SEL, HEAD + "  Dull: {why: passed, note: The article is about a word.}\n  Lone: {why: representative, note: Only genus.}\n")
    assert D.review("bugs", root=t) == ({}, []) and D.problems("bugs", ["Star"], t) == ([], [])
    assert "Dull" in D.all_deferred(t) and "Lone" not in D.all_deferred(t)
    W(SEL, HEAD + "  Lone: {why: pretty}\n")
    assert len(D.problems("bugs", ["Star"], t)[0]) == 2
    # requests that complete the volume later
    W(SEL, HEAD)
    r = D.complete("bugs", root=t)
    assert len(r) == 1 and r[0] == dict(volume="bugs", clade="Insecta", exclude="X", pbdb="Insecta^X", living="Insecta", genera="Drab,Dull,Lone,Plain", run=1, merge=True), r
    assert [x["genera"] for x in D.complete("bugs", ["Bidae"], root=t)] == ["Drab,Dull"]
    assert [x["genera"] for x in D.complete("bugs", cap=1, root=t)] == ["Plain", "Drab", "Dull", "Lone"]
    # writing a genus takes it off; the scope decides for the extinct ones too; `all` brings everything back
    W("entries/bugs/genera/Plain.yaml", "name: Plain\n")
    assert set(D.all_deferred(t)) == {"Dull", "Drab", "Lone"}
    W(SEL, HEAD.replace("extinct: all", "extinct: selected"))
    assert "Fossil" in D.all_deferred(t)
    W(SEL, HEAD.replace("living: selected", "living: all"))
    assert D.all_deferred(t) == {}

# coverage: deferred genera are not a gap and no request is proposed for them, but a real gap still shows
P = lambda n, f: dict(taxon_name=n, taxon_attr="Smith 2001", family=f, order="Mantodea")
c = dict(pbdb_genera=[P("Star", "Aidae"), P("Plain", "Aidae"), P("Gap", "Cidae")], pbdb_invalid=[], gbif={}, col={}, wiki={}, leads=[])
cv = CV.coverage(c, dict(entries={"Star": "bugs"}, excluded={}, backbone=set(), not_written={}, deferred={"Plain": "bugs"}))
st = {x["family"]: x for x in cv["lineages"]}
assert st["Aidae"]["status"] == "selected" and st["Aidae"]["deferred"] == 1 and st["Cidae"]["status"] == "missing"
assert cv["totals"]["valid"] == 3 and cv["totals"]["missing"] == 1 and cv["totals"]["deferred"] == 1
assert all("Plain" not in json.dumps(x) for x in cv["requests"])
assert "1 genera deferred on purpose" in CV.report("t", ["Mantodea"], [], cv, "2026-12-30")

# fame of a list of names (fake network): an article about something else is dropped and "Name (bird)" tried instead
PG = {"Star": ("Q1", 5), "Athene": ("Q2", 900), "Athene (bird)": ("Q3", 7), "Thanos": ("Q4", 800), "Owl": ("Q5", 3)}
P31 = lambda q: dict(P31=[dict(mainsnak=dict(datavalue=dict(value=dict(id=q))))])
CL = dict(Q1=dict(P225=[{}]), Q2=P31("Q22989102"), Q3=dict(P225=[{}]), Q4={}, Q5=P31("Q55983715"))
def fake(url, p, tries=4):
    if "wikipedia" in url:
        return dict(query=dict(pages=[dict(title=x, pageviews={"d": PG[x][1], "e": None}, pageprops=dict(wikibase_item=PG[x][0])) if x in PG
                                      else dict(title=x, missing=True) for x in p["titles"].split("|")]))
    return dict(entities={q: dict(claims=CL[q], sitelinks=dict(enwiki={}, ptwiki={}, commonswiki={})) for q in p["ids"].split("|")})
FM.fetch_json = fake
got = FM.fame_of({x: x for x in ("Star", "No", "Athene", "Thanos", "Owl")})
assert got["Star"] == dict(title="Star", views60=5, qid="Q1", sitelinks=2) and got["Athene"]["title"] == "Athene (bird)"
assert set(got) == {"Star", "Athene", "Owl"}, got

# page views arrive in parts: every part counts
parts = {None: {"continue": {"pvipcontinue": "B"}, "query": {"pages": [dict(title="A", pageviews={"d": 1}), dict(title="B")]}},
         "B": {"query": {"pages": [dict(title="A"), dict(title="B", pageviews={"d": 7})]}}}
FM.fetch_json = lambda url, p, tries=4: parts[p.get("pvipcontinue")]
assert {k: v[1] for k, v in FM.parse_query(FM.query_all({}), ["A", "B"]).items()} == {"A": 1, "B": 7}

# the policy file: every group says all or selected, each taxon once
groups = D.read_yaml(ROOT / "data/census/scope.yaml")["groups"]
taxa = [x for g in groups for x in g["taxa"]]
assert all({g["living"], g["extinct"]} <= {"all", "selected"} for g in groups) and len(taxa) == len(set(taxa)), taxa
print("test_deferred: all passed")

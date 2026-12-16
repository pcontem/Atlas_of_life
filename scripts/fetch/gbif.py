#!/usr/bin/env python3
"""Present-day distribution of the atlas's living genera from GBIF (owner, 2026-11-29).

    python3 scripts/fetch/gbif.py [Genus ...]     # default: every genus entry with extant: true

Writes data/raw/gbif/distribution.json and data/raw/gbif/countries.json. Needs web access (GitHub Actions,
.github/workflows/gbif.yml); scripts/distribution.py then writes the `distribution` block of the entries.

For each genus:
1. GBIF backbone match (species/match, rank GENUS, kingdom Animalia, with the class and the family or order of the
   entry's clade as hints). Only an exact, accepted genus match is used; anything else is recorded and skipped.
2. Occurrence counts per country (occurrence/search, facet=country), counting only wild records: human and machine
   observations, preserved specimens, material samples and plain occurrences, occurrenceStatus PRESENT, no
   geospatial issue. Fossil specimens (FOSSIL_SPECIMEN) and captive animals (LIVING_SPECIMEN) are not counted.
3. The same counts restricted to records flagged as introduced, invasive, naturalised or managed
   (establishmentMeans), to mark countries where the genus is not native.
The raw counts are kept, so the rule that turns them into a country list (scripts/distribution.py) can change.
"""
import json, pathlib, sys, time, urllib.parse, urllib.request
from datetime import date

ROOT = pathlib.Path(__file__).resolve().parents[2]
API = "https://api.gbif.org/v1"
UA = {"User-Agent": "AtlasOfLife/1.0 (https://github.com/pcontem/Atlas_of_life)"}
WILD = ["HUMAN_OBSERVATION", "MACHINE_OBSERVATION", "PRESERVED_SPECIMEN", "MATERIAL_SAMPLE", "OCCURRENCE"]
NOT_NATIVE = ["INTRODUCED", "INVASIVE", "NATURALISED", "MANAGED"]
CLASS_OF_VOLUME = {"aves": "Aves"}  # volume prefix -> GBIF class hint; other volumes: from the entry's clades


def fetch_json(url, params=None, tries=4):
    if params:
        url += "?" + urllib.parse.urlencode(params, doseq=True)
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                return json.loads(r.read())
        except Exception as e:
            code = getattr(e, "code", None)
            if code and 400 <= code < 500 and code != 429:
                return None
            if k == tries - 1:
                print(f"  ! {url[:160]}: {e}")
                return None
            time.sleep(3 * (k + 1))


BACKBONE = "d7dddbf4-2cf0-4f39-9b2a-bb099caae36c"   # GBIF backbone taxonomy


def match(get, genus, hints):
    """Exact accepted GBIF backbone genus, or (None, reason)."""
    p = dict(name=genus, rank="GENUS", kingdom="Animalia", strict="true", verbose="false")
    p.update({k: v for k, v in hints.items() if v})
    m = get(f"{API}/species/match", p) or {}
    if m.get("matchType") == "HIGHERRANK":
        # homonyms (Panthera, Axis, Oryx, Lama … are also genera of insects or plants): the match service gives up and
        # answers with a higher rank; look the name up in the backbone and keep the accepted animal genus whose family
        # or order agrees with the hints (2026-12-16, 23 living artiodactyl and carnivoran genera were left unmapped)
        r = get(f"{API}/species/search", dict(q=genus, rank="GENUS", status="ACCEPTED", datasetKey=BACKBONE, limit=50)) or {}
        hit = [x for x in r.get("results") or [] if x.get("canonicalName") == genus and x.get("kingdom") == "Animalia"
               and x.get("taxonomicStatus") == "ACCEPTED"
               and any(hints.get(k) and x.get(k) == hints[k] for k in ("family", "order", "class"))]
        if len(hit) == 1:
            x = hit[0]
            return dict(usageKey=x["key"], family=x.get("family", ""), order=x.get("order", ""), **{"class": x.get("class", "")}), None
    if m.get("matchType") != "EXACT" or m.get("rank") != "GENUS":
        return None, f"no exact genus match ({m.get('matchType', 'no answer')})"
    if m.get("status") != "ACCEPTED":
        return None, f"GBIF treats it as {(m.get('status') or '?').lower()}"
    if m.get("kingdom") != "Animalia":
        return None, f"matched in {m.get('kingdom')}"
    return m, None


OBS = ["HUMAN_OBSERVATION", "MACHINE_OBSERVATION"]
SPEC = ["PRESERVED_SPECIMEN"]
CAPTIVE_DEGREE = ["CAPTIVE", "CULTIVATED", "MANAGED"]


def country_counts(get, key, basis, extra=None):
    p = dict(taxonKey=key, limit=0, facet="country", facetLimit=300, occurrenceStatus="PRESENT",
             hasGeospatialIssue="false", basisOfRecord=basis)
    p.update(extra or {})
    r = get(f"{API}/occurrence/search", p) or {}
    out = {}
    for f in r.get("facets") or []:
        if f.get("field") == "COUNTRY":
            out = {c["name"]: c["count"] for c in f.get("counts") or []}
    return r.get("count", 0), out


def group_counts(get, key, basis):
    """Counts per country for one kind of record: all, flagged captive/managed/cultivated, flagged introduced."""
    total, countries = country_counts(get, key, basis)
    _, c1 = country_counts(get, key, basis, dict(degreeOfEstablishment=CAPTIVE_DEGREE))
    _, c2 = country_counts(get, key, basis, dict(establishmentMeans=["MANAGED"]))
    captive = {c: max(c1.get(c, 0), c2.get(c, 0)) for c in set(c1) | set(c2)}  # the union is at least the larger of the two
    _, intro = country_counts(get, key, basis, dict(establishmentMeans=["INTRODUCED", "INVASIVE", "NATURALISED"]))
    return dict(records=total, countries=countries, captive=captive, introduced=intro)


def genus_record(get, genus, hints):
    m, why = match(get, genus, hints)
    if not m:
        return dict(matched=False, reason=why)
    key = m["usageKey"]
    return dict(matched=True, key=key, family=m.get("family", ""), order=m.get("order", ""), cls=m.get("class", ""),
                obs=group_counts(get, key, OBS), spec=group_counts(get, key, SPEC))


def living_entries():
    """genus -> GBIF hints (class, family or order) for every entry with extant: true."""
    import yaml
    clades = {}
    for p in (ROOT / "entries").glob("*/clades/*.yaml"):
        c = yaml.safe_load(p.read_text())
        clades[c["id"]] = c
    out = {}
    for p in sorted((ROOT / "entries").glob("*/genera/*.yaml")):
        e = yaml.safe_load(p.read_text())
        if e.get("extant") is not True:
            continue
        vol = p.parts[-3]
        hints, cid = {}, e.get("parent")
        while cid in clades:  # the nearest family and order above the genus
            c = clades[cid]
            r = (c.get("taxon_rank") or "").lower()
            if r in ("family", "order") and r not in hints:
                hints[r] = c["name"]
            if r == "class" and "class" not in hints:
                hints["class"] = c["name"]
            cid = c.get("parent")
        for pre, cls in CLASS_OF_VOLUME.items():
            if vol.startswith(pre):
                hints.setdefault("class", cls)
        out[e["name"]] = hints
    return out


def countries(get):
    r = get(f"{API}/enumeration/country") or []
    return {c["iso2"]: dict(name=c.get("title", c["iso2"]), region=c.get("gbifRegion", "")) for c in r if c.get("iso2")}


def main(args, get=fetch_json, out=ROOT / "data/raw/gbif"):
    out.mkdir(parents=True, exist_ok=True)
    todo = living_entries()
    if args:
        todo = {g: todo.get(g, {}) for g in args}
    f = out / "distribution.json"
    old = json.loads(f.read_text()) if f.exists() else {}
    gen = old.get("genera", {})
    for i, (g, hints) in enumerate(sorted(todo.items())):
        gen[g] = genus_record(get, g, hints)
        gen[g]["hints"] = hints
        if i % 50 == 0:
            print(f"  {i}/{len(todo)} {g}")
        time.sleep(0.1)
    today = date.today().isoformat()
    f.write_text(json.dumps(dict(downloaded=today, source="GBIF.org occurrence search API", api=API,
                                 basis_of_record=WILD, not_native=NOT_NATIVE,
                                 genera=dict(sorted(gen.items()))), ensure_ascii=False, indent=1) + "\n")
    cs = countries(get)
    if cs:
        (out / "countries.json").write_text(json.dumps(dict(downloaded=today, source="GBIF enumeration/country",
                                                            countries=cs), ensure_ascii=False, indent=1) + "\n")
    ok = sum(1 for x in gen.values() if x.get("matched"))
    print(f"done: {len(todo)} genera asked, {ok} matched in GBIF")


if __name__ == "__main__":
    main(sys.argv[1:])

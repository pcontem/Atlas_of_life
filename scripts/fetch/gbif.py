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
4. The same wild counts per GADM administrative unit as GBIF interprets them from the coordinates (owner, 2026-12-01:
   the finest granularity GBIF offers): level 1 (states, provinces...), level 2 (counties, municipalities...) and level 3,
   in `levels`. Names of the units (GBIF returns only the GADM code in the facet) are looked up once, from one record of
   each unit, and kept in `gadm_names.json`; the lookup stops after GBIF_NAME_MINUTES (default 60) and resumes on the
   next run, so a unit without a name yet stays out of the entries until it is resolved.
The raw counts are kept, so the rule that turns them into a country list (scripts/distribution.py) can change.
"""
import json, os, pathlib, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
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


def match(get, genus, hints):
    """Exact accepted GBIF backbone genus, or (None, reason)."""
    p = dict(name=genus, rank="GENUS", kingdom="Animalia", strict="true", verbose="false")
    p.update({k: v for k, v in hints.items() if v})
    m = get(f"{API}/species/match", p) or {}
    if m.get("matchType") != "EXACT" or m.get("rank") != "GENUS":
        return None, f"no exact genus match ({m.get('matchType', 'no answer')})"
    if m.get("status") != "ACCEPTED":
        return None, f"GBIF treats it as {(m.get('status') or '?').lower()}"
    if m.get("kingdom") != "Animalia":
        return None, f"matched in {m.get('kingdom')}"
    return m, None


def country_counts(get, key, extra=None):
    p = dict(taxonKey=key, limit=0, facet="country", facetLimit=300, occurrenceStatus="PRESENT",
             hasGeospatialIssue="false", basisOfRecord=WILD)
    p.update(extra or {})
    r = get(f"{API}/occurrence/search", p) or {}
    out = {}
    for f in r.get("facets") or []:
        if f.get("field") == "COUNTRY":
            out = {c["name"]: c["count"] for c in f.get("counts") or []}
    return r.get("count", 0), out


LEVELS = (1, 2, 3)
PAGE = 1000          # facet values per request
MAX_UNITS = 20000    # per genus and level, a safety stop


def level_counts(get, key, level):
    """GADM code -> wild record count for one administrative level (paged facet)."""
    out, off = {}, 0
    while off < MAX_UNITS:
        p = dict(taxonKey=key, limit=0, facet=f"gadmLevel{level}Gid", facetLimit=PAGE, facetOffset=off,
                 occurrenceStatus="PRESENT", hasGeospatialIssue="false", basisOfRecord=WILD)
        r = get(f"{API}/occurrence/search", p) or {}
        rows = [c for f in r.get("facets") or [] for c in f.get("counts") or []]
        out.update({c["name"]: c["count"] for c in rows})
        if len(rows) < PAGE:
            break
        off += PAGE
    return out


def unit_name(get, gid, level):
    """The name GBIF gives a GADM unit, read from one occurrence record inside it."""
    r = get(f"{API}/occurrence/search", dict(gadmGid=gid, limit=1, hasGeospatialIssue="false")) or {}
    for rec in r.get("results") or []:
        if rec.get(f"level{level}Gid") == gid and rec.get(f"level{level}Name"):
            return rec[f"level{level}Name"]
    return None


def resolve_names(get, gen, names, minutes):
    """Fill `names` (gid -> name) for every unit used by `gen`, within the time budget; returns how many are open."""
    need = {}
    for r in gen.values():
        for lv, units in (r.get("levels") or {}).items():
            for gid in units:
                if gid not in names:
                    need[gid] = int(lv)
    todo = sorted(need, key=lambda g: (need[g], g))
    end = time.time() + 60 * minutes
    def one(gid):
        if time.time() > end:
            return gid, None
        return gid, unit_name(get, gid, need[gid])
    with ThreadPoolExecutor(6) as ex:
        for i, (gid, nm) in enumerate(ex.map(one, todo)):
            if nm:
                names[gid] = nm
            if i % 2000 == 0:
                print(f"  names {i}/{len(todo)}")
    return sum(1 for g in need if g not in names)


def genus_record(get, genus, hints):
    m, why = match(get, genus, hints)
    if not m:
        return dict(matched=False, reason=why)
    key = m["usageKey"]
    total, countries = country_counts(get, key)
    _, introduced = country_counts(get, key, dict(establishmentMeans=NOT_NATIVE))
    levels = {str(lv): level_counts(get, key, lv) for lv in LEVELS}
    return dict(matched=True, key=key, family=m.get("family", ""), order=m.get("order", ""), cls=m.get("class", ""),
                records=total, countries=countries, introduced=introduced, levels=levels)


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
    return {c["iso2"]: dict(name=c.get("title", c["iso2"]), region=c.get("gbifRegion", ""), iso3=c.get("iso3", "")) for c in r if c.get("iso2")}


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
    nf = out / "gadm_names.json"
    names = json.loads(nf.read_text()).get("names", {}) if nf.exists() else {}
    open_ = resolve_names(get, gen, names, float(os.environ.get("GBIF_NAME_MINUTES", "60")))
    nf.write_text(json.dumps(dict(downloaded=today, source="GBIF occurrence records (GADM names)", names=dict(sorted(names.items()))),
                             ensure_ascii=False, indent=0) + "\n")
    print(f"unit names: {len(names)} known, {open_} still to look up")
    cs = countries(get)
    if cs:
        (out / "countries.json").write_text(json.dumps(dict(downloaded=today, source="GBIF enumeration/country",
                                                            countries=cs), ensure_ascii=False, indent=1) + "\n")
    ok = sum(1 for x in gen.values() if x.get("matched"))
    print(f"done: {len(todo)} genera asked, {ok} matched in GBIF")


if __name__ == "__main__":
    main(sys.argv[1:])

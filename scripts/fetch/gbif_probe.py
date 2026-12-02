#!/usr/bin/env python3
"""Diagnostic: why does GBIF list a country for a genus? Writes data/raw/gbif/probe_<date>.md (counts by basis of record,
dataset, establishment means and degree of establishment, plus a few sample records) for genus:country pairs.

    python3 scripts/fetch/gbif_probe.py Osteolaemus:US Gavialis:US
"""
import json, pathlib, sys
from datetime import date
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import gbif as G

ROOT = G.ROOT


def probe(genus, cc, key):
    base = dict(taxonKey=key, country=cc, occurrenceStatus="PRESENT", hasGeospatialIssue="false", basisOfRecord=G.WILD)
    f = G.fetch_json(f"{G.API}/occurrence/search", dict(base, limit=0, facet=["basisOfRecord", "datasetKey", "establishmentMeans",
                     "degreeOfEstablishment", "institutionCode", "typeStatus", "speciesKey"], facetLimit=8)) or {}
    out = [f"## {genus} in {cc}: {f.get('count')} wild records"]
    for fc in f.get("facets") or []:
        out.append(f"- {fc['field']}: " + ", ".join(f"{c['name']}={c['count']}" for c in fc.get("counts") or []))
    for fc in f.get("facets") or []:
        if fc["field"] == "DATASET_KEY":
            for c in fc["counts"][:4]:
                d = G.fetch_json(f"{G.API}/dataset/{c['name']}") or {}
                out.append(f"  - dataset {c['name']}: {d.get('title')} ({d.get('type')})")
    r = G.fetch_json(f"{G.API}/occurrence/search", dict(base, limit=8)) or {}
    for o in r.get("results") or []:
        out.append("- sample: " + json.dumps({k: o.get(k) for k in (
            "key", "species", "basisOfRecord", "datasetName", "institutionCode", "locality", "decimalLatitude", "decimalLongitude",
            "year", "establishmentMeans", "degreeOfEstablishment", "occurrenceRemarks", "habitat", "identifiedBy")
            if o.get(k) is not None}, ensure_ascii=False))
    return "\n".join(out)


def main(pairs):
    raw = json.loads((ROOT / "data/raw/gbif/distribution.json").read_text())["genera"]
    md = [f"# GBIF probe {date.today()}"]
    for p in pairs:
        g, cc = p.split(":")
        md.append(probe(g, cc, raw[g]["key"]))
    f = ROOT / "data/raw/gbif" / f"probe_{date.today()}.md"
    f.write_text("\n\n".join(md) + "\n")
    print("\n\n".join(md))


if __name__ == "__main__":
    main(sys.argv[1:])

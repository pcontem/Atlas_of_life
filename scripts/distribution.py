#!/usr/bin/env python3
"""Write the present-day `distribution` block of living genus entries from data/raw/gbif/distribution.json.

    python3 scripts/distribution.py            # every entry with extant: true that GBIF data exist for

Rule (owner, 2026-11-29; GBIF is the source): a country is listed when GBIF holds at least MIN_RECORDS wild records of
the genus there and they are at least MIN_SHARE of the genus's wild records, so vagrants, mislabelled records and stray
captive animals do not make a country; it is marked `introduced` when at least half of its records are flagged as
introduced, invasive, naturalised or managed. The block is placed after `formations`; a hand-written `summary` and
`note` are kept. A GBIF `database` source is added (or refreshed). Genera GBIF does not match get an empty country
list with the reason in `note`.
"""
import json, pathlib, sys
import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
MIN_RECORDS = 5
MIN_SHARE = 0.001
RAW = ROOT / "data/raw/gbif/distribution.json"


def countries_of(r):
    total = r.get("records") or 0
    keep = sorted(c for c, n in (r.get("countries") or {}).items()
                  if c != "ZZ" and n >= MIN_RECORDS and n >= MIN_SHARE * total)  # ZZ = GBIF "unknown country"
    intro = sorted(c for c in keep if (r.get("introduced") or {}).get(c, 0) * 2 >= r["countries"][c])
    return keep, intro


def block(r, downloaded, old):
    old = old or {}
    d = dict(summary=old.get("summary", ""))
    if not r.get("matched"):
        d.update(countries=[], introduced=[], records=0, gbif_key=None,
                 basis=f"GBIF backbone, searched {downloaded}",
                 note=old.get("note") or f"Not mapped: {r.get('reason', 'no GBIF match')}.")
        return d
    keep, intro = countries_of(r)
    d.update(countries=keep, introduced=intro, records=r.get("records", 0), gbif_key=r["key"],
             basis=(f"GBIF occurrence records per country, wild records only (observations and preserved specimens; "
                    f"no fossil or captive records), downloaded {downloaded}; a country is listed with at least "
                    f"{MIN_RECORDS} records and {MIN_SHARE:.1%} of the genus's records."),
             note=old.get("note") or ("" if keep else "No country reaches the threshold of 5 wild GBIF records and 0.1 % of the genus's records."))
    return d


def with_block(e, d):
    """The entry with `distribution` placed right after `formations`."""
    out = {}
    for k, v in e.items():
        if k == "distribution":
            continue
        out[k] = v
        if k == "formations":
            out["distribution"] = d
    if "distribution" not in out:
        out["distribution"] = d
    return out


def source(r, downloaded, g):
    if not r.get("matched"):
        return None
    return dict(kind="database", text=f"GBIF.org — occurrence records of {g} per country (GBIF occurrence search, "
                                      f"downloaded {downloaded}).", url=f"https://www.gbif.org/species/{r['key']}")


def main():
    raw = json.loads(RAW.read_text())
    day, gen = raw["downloaded"], raw["genera"]
    n = 0
    for p in sorted((ROOT / "entries").glob("*/genera/*.yaml")):
        e = yaml.safe_load(p.read_text())
        if e.get("extant") is not True or e["name"] not in gen:
            continue
        r = gen[e["name"]]
        e = with_block(e, block(r, day, e.get("distribution")))
        src = [s for s in e.get("sources") or [] if not s.get("text", "").startswith("GBIF.org — occurrence records")]
        s = source(r, day, e["name"])
        if s:
            src.append(s)
        e["sources"] = src
        p.write_text(yaml.safe_dump(e, allow_unicode=True, sort_keys=False, width=120))
        n += 1
    print(f"distribution written for {n} living genera")


if __name__ == "__main__":
    main()

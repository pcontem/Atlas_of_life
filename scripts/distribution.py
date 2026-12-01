#!/usr/bin/env python3
"""Write the present-day `distribution` block of living genus entries from data/raw/gbif/distribution.json.

    python3 scripts/distribution.py            # every entry with extant: true that GBIF data exist for

Rule (owner, 2026-11-29; GBIF is the source; refined 2026-12-01 after zoo animals, GenBank samples and fossils catalogued
as specimens put crocodiles in the wrong countries): count human and machine observations, minus those flagged captive,
cultivated or managed; add preserved specimens (also minus captive ones) only when the genus has fewer than SPEC_FALLBACK
observations. A country is listed when it has at least MIN_RECORDS of the records counted and at least MIN_SHARE of them;
it is marked `introduced` when at least half its records are flagged introduced, invasive or naturalised. The block is
placed after `formations`; a hand-written `summary` and `note` are kept. A GBIF `database` source is added (or refreshed).
Genera GBIF does not match get an empty country list with the reason in `note`.
"""
import json, pathlib, sys
import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
MIN_RECORDS = 5
MIN_SHARE = 0.001
RAW = ROOT / "data/raw/gbif/distribution.json"


SPEC_FALLBACK = 50   # preserved specimens count only when the genus has fewer net observations than this


def net(group):
    """Counts per country of one kind of record, without the records flagged captive, cultivated or managed."""
    return {c: n - (group.get("captive") or {}).get(c, 0) for c, n in (group.get("countries") or {}).items()
            if n - (group.get("captive") or {}).get(c, 0) > 0}


def used(r):
    """(counts per country, introduced counts, kinds used): observations; with specimens too if observations are scarce."""
    obs, spec = net(r.get("obs") or {}), net(r.get("spec") or {})
    kinds = ["obs"]
    if sum(obs.values()) < SPEC_FALLBACK:
        kinds.append("spec")
    cnt, intro = {}, {}
    for k in kinds:
        g = {"obs": obs, "spec": spec}[k]
        for c, n in g.items():
            cnt[c] = cnt.get(c, 0) + n
            intro[c] = intro.get(c, 0) + min(n, (r.get(k) or {}).get("introduced", {}).get(c, 0))
    return cnt, intro, kinds


def countries_of(r):
    cnt, intro_n, _ = used(r)
    total = sum(n for c, n in cnt.items())
    keep = sorted(c for c, n in cnt.items() if c != "ZZ" and n >= MIN_RECORDS and n >= MIN_SHARE * total)  # ZZ = unknown country
    intro = sorted(c for c in keep if intro_n.get(c, 0) * 2 >= cnt[c])
    return keep, intro


def records_of(r):
    return sum(used(r)[0].values())


def block(r, downloaded, old):
    old = old or {}
    d = dict(summary=old.get("summary", ""))
    if not r.get("matched"):
        d.update(countries=[], introduced=[], records=0, gbif_key=None,
                 basis=f"GBIF backbone, searched {downloaded}",
                 note=old.get("note") or f"Not mapped: {r.get('reason', 'no GBIF match')}.")
        return d
    keep, intro = countries_of(r)
    kinds = used(r)[2]
    what = "observations" if kinds == ["obs"] else "observations and preserved specimens (the genus has few observations)"
    d.update(countries=keep, introduced=intro, records=records_of(r), gbif_key=r["key"],
             basis=(f"GBIF occurrence records per country, downloaded {downloaded}: {what}; not counted: records flagged captive, "
                    f"cultivated or managed, GenBank and barcode samples, fossil and living specimens. A country is listed with at "
                    f"least {MIN_RECORDS} records and {MIN_SHARE:.1%} of those counted."),
             note=old.get("note") or ("" if keep else "No country reaches the threshold of 5 records and 0.1 % of the records counted."))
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

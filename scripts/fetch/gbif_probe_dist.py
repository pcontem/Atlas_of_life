#!/usr/bin/env python3
"""Diagnostic: what native-range (distribution) data exist for a species in GBIF and in the Catalogue of Life?
Writes data/raw/gbif/probe_dist_<date>.md.   python3 scripts/fetch/gbif_probe_dist.py "Tomistoma schlegelii:2441378" ..."""
import json, pathlib, sys, urllib.parse
from datetime import date
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import gbif as G

CB = "https://api.checklistbank.org"


def main(args):
    args = ";".join(args).split(";")
    md = [f"# Distribution probe {date.today()}"]
    for a in args:
        name, key = a.rsplit(":", 1)
        md.append(f"## {name} (GBIF {key})")
        d = G.fetch_json(f"{G.API}/species/{key}/distributions", dict(limit=200)) or {}
        res = d.get("results") or []
        md.append(f"GBIF distributions: {len(res)} (endOfRecords={d.get('endOfRecords')})")
        for r in res[:12]:
            md.append("- " + json.dumps(r, ensure_ascii=False)[:420])
        for ds in ("3LR", "3LXR", "9923"):
            s = G.fetch_json(f"{CB}/dataset/{ds}/nameusage/search", dict(q=name, limit=3)) or {}
            for u in (s.get("result") or [])[:2]:
                uid = u.get("id"); md.append(f"COL {ds} usage {uid}: {u.get('usage', {}).get('name', {}).get('scientificName')} status={u.get('usage', {}).get('status')}")
                dd = G.fetch_json(f"{CB}/dataset/{ds}/taxon/{urllib.parse.quote(str(uid))}/distribution") or []
                md.append(f"  distributions: {len(dd) if isinstance(dd, list) else dd}")
                for r in (dd if isinstance(dd, list) else [])[:10]:
                    md.append("  - " + json.dumps(r, ensure_ascii=False)[:300])
                break
    f = G.ROOT / "data/raw/gbif" / f"probe_dist_{date.today()}.md"
    f.write_text("\n".join(md) + "\n"); print("\n".join(md))


if __name__ == "__main__":
    main(sys.argv[1:])

#!/usr/bin/env python3
"""Central registry of the atlas entries, with the ordered list of what to do NEXT.

    python3 scripts/registry.py            # writes data/registry.json and docs/REGISTRY.md
    (build.py runs it too, so the registry is always in step with the entries; check.yml verifies it)

What it reads (never edits): every entry (entries/*/genera, entries/*/clades, entries/tree/clades), the excluded
names, the genus nodes still waiting in data/tree/backbone.json, and the harvests in data/raw/<volume>/
(pbdb_genera.json, wiki_only.json, col_living.json).

Content level of a genus entry (it says how much of the entry is written, not whether it was reviewed):
  full     holotype, material and biology are written from the sources;
  partial  one or two of them still say "Not given / Not read in the sources";
  thin     all three are missing, or the entry is marked "Thin draft" in curation.notes (summary from database
           data only).
Review status (draft / checked) is separate and comes from curation.status (CLAUDE.md §4.6).

Names listed in data/census/not_written.yaml (misspellings, ichnotaxa, other volumes, no source) are left out of NEXT
and shown under "Left out on purpose". Living genera that a volume with `living_genera: selected` leaves for later
(scripts/deferred.py) are counted per family under "Deferred living genera", not in NEXT.

A harvested genus is *pending* when a harvest of a volume lists it as a valid body-fossil genus (PBDB accepted
name without the ichno/form flags I/F), a Wikipedia-only genus or a Catalogue of Life living genus, and it has
no entry, no excluded name and no backbone node anywhere in the atlas. A genus harvested by several volumes is
counted once, in the smallest harvest. It is *in scope* when its PBDB family, parent or order is a clade of
that volume; otherwise it is listed under "check scope" (another volume, or not a genus page).

The output is deterministic (no dates or timings), so check.yml can compare it with the committed copy.
"""
import collections, json, pathlib, re

import yaml

import deferred as DF
import entries_io

ROOT = pathlib.Path(__file__).resolve().parents[1]
BATCH = 30          # genera per rewrite batch (one conversation = one branch/PR)
NG = ("Not given", "Not read")
FORM_FLAGS = set("IF")


def load(p):
    return entries_io.load(p) or {}


def level(e):
    fm = e.get("fossil_material") or {}
    missing = [k for k, v in (("holotype", fm.get("holotype")), ("material", fm.get("material")),
                              ("biology", e.get("biology"))) if str(v or "").strip().startswith(NG) or not v]
    notes = (e.get("curation") or {}).get("notes") or []
    if len(missing) == 3 or any(str(n).startswith("Thin draft") for n in notes):
        return "thin", missing
    return ("partial" if missing else "full"), missing


def volumes():
    out = {}
    for f in sorted((ROOT / "entries").glob("*/_volume.yaml")):
        v = load(f)
        out[f.parent.name] = dict(title=v.get("title", f.parent.name), root=v.get("root"),
                                  attach_to=v.get("attach_to"), built=str(v.get("built", "")))
    return out


def clade_order(cl, root):
    """Depth-first order of a volume's clades (parents before children); orphans at the end."""
    kids = collections.defaultdict(list)
    for c in cl.values():
        kids[c["parent"]].append(c["id"])
    roots = root if isinstance(root, list) else [root]
    seen, order = set(), []

    def walk(i):
        if i in seen or i not in cl:
            return
        seen.add(i); order.append(i)
        for k in sorted(kids[i]):
            walk(k)
    for r in roots:
        walk(r)
    order += sorted(set(cl) - seen)
    return order


def harvest_pools():
    pools, recs, src = {}, {}, {}
    for d in sorted((ROOT / "data/raw").iterdir()):
        p = d / "pbdb_genera.json"
        if not p.exists():
            continue
        pool = set()
        for r in json.loads(p.read_text())["records"]:
            n = r["taxon_name"]
            recs.setdefault(n, r)
            if r.get("accepted_name", n) == n and not set(r.get("flags") or "") & FORM_FLAGS:
                pool.add(n); src.setdefault((d.name, n), "pbdb")
        for fn, tag in (("wiki_only.json", "wikipedia-only"), ("col_living.json", "living (COL)")):
            if (d / fn).exists():
                for n in json.loads((d / fn).read_text())["genera"]:
                    pool.add(n); src.setdefault((d.name, n), tag)
        pools[d.name] = pool
    return pools, recs, src


def main(quiet=False):
    vols = volumes()
    backbone = json.loads((ROOT / "data/tree/backbone.json").read_text())
    bb = {r[0]: r for r in backbone}
    genera, clades, excluded = [], [], set()
    for f in sorted((ROOT / "entries").glob("*/genera/*.yaml")):
        e = load(f)
        lv, missing = level(e)
        cur = e.get("curation") or {}
        imgs = e.get("images") or []
        genera.append(dict(
            name=e.get("name", f.stem), volume=f.parts[-3], parent=e.get("parent"), extant=bool(e.get("extant")),
            level=lv, missing=missing, status=cur.get("status", "draft"), origin=cur.get("origin", ""),
            images=len(imgs), life_unreviewed=sum(1 for i in imgs if i.get("kind") == "life" and i.get("review") != "accepted"),
            original_source=any(s.get("kind") == "original" for s in e.get("sources") or []),
            notes=len(cur.get("notes") or [])))
    for f in sorted((ROOT / "entries").glob("*/clades/*.yaml")):
        e = load(f)
        cur = e.get("curation") or {}
        clades.append(dict(id=e.get("id", f.stem), name=e.get("name", f.stem), volume=f.parts[-3],
                           parent=e.get("parent"), status=cur.get("status", "draft"), origin=cur.get("origin", ""),
                           notes=len(cur.get("notes") or [])))
    for f in sorted((ROOT / "entries").glob("*/excluded.yaml")):
        for x in entries_io.load(f) or []:
            excluded.add(x["name"])
    entry_names = {g["name"] for g in genera}
    clade_vol = {c["id"]: c["volume"] for c in clades}
    clade_name = {c["id"]: c["name"] for c in clades}

    nw = yaml.load((ROOT / "data/census/not_written.yaml").read_text(), Loader=entries_io.LOADER) or [] \
        if (ROOT / "data/census/not_written.yaml").exists() else []
    not_written = [dict(name=x["name"], volume=x.get("volume", ""), reason=x.get("reason", ""), note=x.get("note", ""))
                   for x in nw]
    nw_names = {x["name"] for x in not_written}
    # genus nodes of the backbone that sit inside a volume clade: written together with that volume
    waiting = [dict(name=r[1], node=r[0], parent=r[2], volume=clade_vol[r[2]])
               for r in backbone if r[5] == "g" and r[2] in clade_vol and clade_vol[r[2]] != "tree"
               and r[1] not in nw_names]
    bb_names = {r[1] for r in backbone if r[5] == "g"}

    # harvested genera without an entry anywhere
    pools, recs, src = harvest_pools()
    owner = {}
    for v in sorted(pools, key=lambda v: (len(pools[v]), v)):
        for n in pools[v]:
            owner.setdefault(n, v)
    vol_cids = collections.defaultdict(set)
    for c in clades:
        vol_cids[c["volume"]].add(c["id"])
    later = {}
    for v in DF.selective():
        later[v] = DF.deferred(v, entry_names | excluded | nw_names)
    later_names = {n for d in later.values() for n in d}
    pending = []
    for n, v in sorted(owner.items()):
        if n in entry_names or n in excluded or n in bb_names or n in nw_names or n in later_names:
            continue
        r = recs.get(n, {})
        tag = src[(v, n)]
        if tag == "pbdb" and not r.get("n_occs") and r.get("is_extant") != "extant":
            tag = "pbdb, no occurrences (no age)"
        scope = any((r.get(k) or "").lower() in vol_cids[v] for k in ("family", "parent_name", "order"))
        pending.append(dict(name=n, volume=v, source=tag, in_scope=scope,
                            pbdb_family=r.get("family") or r.get("parent_name") or ""))

    # ---- summary per volume
    summ = {}
    for v in sorted(set(vols) | {"tree"}):
        gs = [g for g in genera if g["volume"] == v]
        summ[v] = dict(
            title=vols.get(v, {}).get("title", "Tree of life (backbone clades)"), built=vols.get(v, {}).get("built", ""),
            genera=len(gs), clades=sum(1 for c in clades if c["volume"] == v),
            full=sum(g["level"] == "full" for g in gs), partial=sum(g["level"] == "partial" for g in gs),
            thin=sum(g["level"] == "thin" for g in gs), checked=sum(g["status"] == "checked" for g in gs),
            no_image=sum(g["images"] == 0 for g in gs), life_unreviewed=sum(g["life_unreviewed"] for g in gs),
            pending=sum(1 for p in pending if p["volume"] == v and p["in_scope"]),
            waiting=sum(1 for w in waiting if w["volume"] == v))

    # ---- NEXT: ordered work units
    vol_order = sorted((v for v in vols), key=lambda v: (vols[v]["built"], v))
    nxt = []

    def add(kind, v, title, items, how):
        nxt.append(dict(id=f"{kind}-{v}-{sum(1 for x in nxt if x['kind'] == kind and x['volume'] == v) + 1:02d}",
                        kind=kind, volume=v, title=title, items=items, how=how))

    for v in vol_order:  # 1. genera still to write in a volume
        items = sorted([w["name"] for w in waiting if w["volume"] == v] +
                       [p["name"] for p in pending if p["volume"] == v and p["in_scope"]])
        for k in range(0, len(items), BATCH):
            add("write", v, f"Write missing genera of {vols[v]['title']}", items[k:k + BATCH],
                "harvested or in the backbone, no entry yet: skill atlas-entries; see docs/NEXT.md for why each was left out")
    for lv, label in (("thin", "Rewrite thin drafts"), ("partial", "Complete partial entries")):  # 2. and 3.
        for v in vol_order:
            vcl = {c["id"]: c for c in clades if c["volume"] == v}
            by_parent = collections.defaultdict(list)
            for g in genera:
                if g["volume"] == v and g["level"] == lv:
                    by_parent[g["parent"]].append(g["name"])
            order = clade_order(vcl, load(ROOT / "entries" / v / "_volume.yaml").get("root"))
            order += sorted(set(by_parent) - set(order), key=str)
            batch, cl = [], []
            for cid in order:
                names = sorted(by_parent.get(cid, []))
                while names:
                    room = BATCH - len(batch)
                    if room == 0 or (batch and len(names) > room and len(names) <= BATCH):
                        add(lv, v, f"{label} — {vols[v]['title']}: {', '.join(cl)}", batch,
                            "read the cited Wikipedia revision and the primary paper (papers.json); "
                            "write summary, holotype, material, biology; remove the Thin draft note")
                        batch, cl = [], []
                        continue
                    batch += names[:room]; cl.append(clade_name.get(cid, str(cid))); names = names[room:]
            if batch:
                add(lv, v, f"{label} — {vols[v]['title']}: {', '.join(cl)}", batch,
                    "read the cited Wikipedia revision and the primary paper (papers.json); "
                    "write summary, holotype, material, biology; remove the Thin draft note")
    for v in vol_order:  # 4. images
        noimg = sorted(g["name"] for g in genera if g["volume"] == v and g["images"] == 0)
        if noimg or summ[v]["life_unreviewed"]:
            add("images", v, f"Images of {vols[v]['title']}: {len(noimg)} genera without image, "
                f"{summ[v]['life_unreviewed']} life restorations not yet accepted (I4)", noimg,
                "triage page tools/triage/atlas-image-picker.html for this volume (CLAUDE.md §4.4)")
    for v in vol_order:  # 5. scope checks
        out = sorted(p["name"] for p in pending if p["volume"] == v and not p["in_scope"])
        if out:
            add("scope", v, f"Check scope: harvested with {vols[v]['title']}, family outside its clades", out,
                "decide: another volume, excluded.yaml, or not a genus (Wikipedia vernacular pages)")

    reg = dict(levels=dict(full="holotype, material and biology written", partial="one or two still missing",
                           thin="all missing or marked Thin draft"),
               summary=summ, next=nxt, pending=pending, waiting=waiting, not_written=not_written,
               genera=genera, clades=clades)
    if later:
        cnt = collections.Counter((v, x.get("order") or "", DF.family(x)) for v, d in later.items() for x in d.values())
        reg["deferred"] = [dict(volume=v, order=o, family=f, genera=n) for (v, o, f), n in sorted(cnt.items())]
    (ROOT / "data/registry.json").write_text(dump(reg))
    write_md(reg, vols, vol_order, clade_name)
    if not quiet:
        tot = collections.Counter(g["level"] for g in genera)
        print(f"registry: {len(genera)} genera ({tot['full']} full, {tot['partial']} partial, {tot['thin']} thin), "
              f"{len(clades)} clades, {sum(1 for p in pending if p['in_scope'])} pending + {len(waiting)} waiting, "
              f"{len(nxt)} NEXT units")
    return reg


def dump(reg):
    """JSON with one record per line, so a change to one entry is a one-line diff."""
    out = ["{"]
    keys = list(reg)
    for n, k in enumerate(keys):
        v, end = reg[k], ("," if n < len(keys) - 1 else "")
        if isinstance(v, list):
            rows = [json.dumps(x, ensure_ascii=False) for x in v]
            out.append(f'"{k}": [' + ("\n" + ",\n".join(rows) + "\n" if rows else "") + "]" + end)
        elif k == "summary":
            rows = [f"{json.dumps(a)}: {json.dumps(b, ensure_ascii=False)}" for a, b in v.items()]
            out.append(f'"{k}": {{\n' + ",\n".join(rows) + "\n}" + end)
        else:
            out.append(f'"{k}": {json.dumps(v, ensure_ascii=False)}{end}')
    return "\n".join(out) + "\n}\n"


def write_md(reg, vols, vol_order, clade_name):
    S, nxt = reg["summary"], reg["next"]
    L = []; w = L.append
    w("# Entry registry — every entry of the atlas, and what to do NEXT\n")
    w("Generated by `python3 scripts/registry.py` (also run by `build.py`) — **do not edit by hand**. "
      "Machine-readable copy: [`data/registry.json`](../data/registry.json). Open questions for the owner and the "
      "reasons genera were left out: [`NEXT.md`](NEXT.md). General clades of the tree: [`QUEUE.md`](QUEUE.md).\n")
    w("Content level: **full** = holotype, material and biology written from the sources; **partial** = one or two "
      "still “Not given”; **thin** = all three missing or marked *Thin draft*. Every entry is still `draft` until "
      "two people review it (CLAUDE.md §4.6).\n")
    w("## Summary\n")
    w("| Volume | Built | Genera | Full | Partial | Thin | Checked | Clades | No image | Life art not accepted | To write |")
    w("|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|")
    T = collections.Counter()
    for v in vol_order + ["tree"]:
        s = S[v]
        for k in ("genera", "full", "partial", "thin", "checked", "clades", "no_image", "life_unreviewed"):
            T[k] += s[k]
        T["todo"] += s["pending"] + s["waiting"]
        w(f"| {s['title']} (`{v}`) | {s['built']} | {s['genera']} | {s['full']} | {s['partial']} | {s['thin']} | "
          f"{s['checked']} | {s['clades']} | {s['no_image']} | {s['life_unreviewed']} | {s['pending'] + s['waiting']} |")
    w(f"| **Total** | | **{T['genera']}** | **{T['full']}** | **{T['partial']}** | **{T['thin']}** | **{T['checked']}** | "
      f"**{T['clades']}** | **{T['no_image']}** | **{T['life_unreviewed']}** | **{T['todo']}** |\n")

    w("## NEXT\n")
    w("Ordered work units. **When the owner says “continue” / “next”, take the first unit of the wanted kind** "
      "(by default the first one), work it on a branch `entry/<unit id>`, then run `build.py` (which regenerates "
      "this file): a finished unit disappears by itself. Order: kinds as below, volumes oldest first.\n")
    kinds = [("write", "1. Genera to write"), ("thin", "2. Thin drafts to rewrite"),
             ("partial", "3. Partial entries to complete"), ("images", "4. Images"), ("scope", "5. Scope checks")]
    w("| Kind | Units | Genera |")
    w("|---|--:|--:|")
    for k, t in kinds:
        us = [u for u in nxt if u["kind"] == k]
        w(f"| {t[3:]} | {len(us)} | {sum(len(u['items']) for u in us)} |")
    w("")
    for k, t in kinds:
        us = [u for u in nxt if u["kind"] == k]
        if not us:
            continue
        w(f"### {t}\n")
        w(f"_{us[0]['how']}._\n")
        for u in us:
            w(f"- [ ] **`{u['id']}`** — {u['title']} ({len(u['items'])})")
            if u["items"]:
                w(f"  {', '.join(u['items'])}")
        w("")

    if reg["not_written"]:
        w("## Left out on purpose\n")
        w("Harvested names that get neither an entry nor an `excluded.yaml` item "
          "([`data/census/not_written.yaml`](../data/census/not_written.yaml)); a `no source` name goes back to NEXT when "
          "its item is removed.\n")
        w("| Name | Volume | Reason | Note |")
        w("|---|---|---|---|")
        for x in sorted(reg["not_written"], key=lambda x: (x["volume"], x["reason"], x["name"])):
            w(f"| {x['name']} | `{x['volume']}` | {x['reason']} | {' '.join(str(x['note']).split())} |")
        w("")
    if reg.get("deferred"):
        w("## Deferred living genera\n")
        w("Valid living genera left for later by volumes that write only a selection (`living_genera: selected`). Names: "
          "`python3 scripts/deferred.py <volume> list`; to write them: `python3 scripts/deferred.py <volume> complete`.\n")
        w("| Volume | Order | Family | Deferred |")
        w("|---|---|---|--:|")
        for x in reg["deferred"]:
            w(f"| `{x['volume']}` | {x['order']} | {x['family']} | {x['genera']} |")
        w("")
    w("## All entries by volume\n")
    w("Marks: ● full · ◐ partial · ○ thin · ✓ checked · ⌀ no image.\n")
    mark = {"full": "●", "partial": "◐", "thin": "○"}
    for v in vol_order + ["tree"]:
        gs = [g for g in reg["genera"] if g["volume"] == v]
        cs = [c for c in reg["clades"] if c["volume"] == v]
        w(f"### {S[v]['title']} (`{v}`) — {len(gs)} genera, {len(cs)} clades\n")
        by_parent = collections.defaultdict(list)
        for g in gs:
            by_parent[g["parent"]].append(g)
        vcl = {c["id"]: c for c in cs}
        root = vols[v]["root"] if v in vols else None
        order = clade_order(vcl, root) if root else sorted(vcl)
        for cid in order + sorted(set(by_parent) - set(order), key=str):
            row = by_parent.get(cid, [])
            chk = " ✓" if cid in vcl and vcl[cid]["status"] == "checked" else ""
            line = f"- **{clade_name.get(cid, cid)}**{chk}"
            if row:
                line += ": " + ", ".join(f"{mark[g['level']]}{g['name']}{' ✓' if g['status'] == 'checked' else ''}"
                                         f"{' ⌀' if not g['images'] else ''}" for g in sorted(row, key=lambda g: g["name"]))
            w(line)
        w("")
    (ROOT / "docs/REGISTRY.md").write_text("\n".join(L) + "\n")


if __name__ == "__main__":
    main()

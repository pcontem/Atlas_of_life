"""One command for a new volume (owner, 2026-12-02): census → triage → collection → raw volume file.

    python3 scripts/fetch/atlas.py <volume> --clade A[,B…] [--exclude X[,Y…]] [--pbdb BASE] [--living COL taxa]
                                   [--extra A,B] [--genera A,B] [--sheets DIR] [--since YEAR] [--no-oa]
                                   [--stop census|collect] [--merge] [--fame]
    python3 scripts/fetch/atlas.py <volume> --volume-only     # rebuild volume.json from data already collected (offline)

Runs in GitHub Actions (.github/workflows/atlas.yml, triggered by data/raw/atlas_request.json): the maintainers'
sessions cannot reach these sites. Fossil and living genera go through the same steps; nothing is done twice.

1. Census. Every genus name under the clade (or the fraction of it: the clades given, minus --exclude) in
     PBDB              valid and invalid genus names (ages, authority, parent, flags)
     GBIF backbone     accepted, synonym and doubtful genus names (fossil and living)
     Catalogue of Life accepted living genera and their living species
     English Wikipedia genus articles in the group's categories (data/census/sources.yaml, or the clade and the
                       families PBDB and GBIF give, when the volume has no entry there)
     Crossref, Europe PMC  titles that announce a new genus (leads, checked by hand)
2. Triage (pure function `triage`, offline tests in tests/test_atlas.py). A genus is VALID when PBDB lists it as valid
   (no synonym, not an ichno- or oogenus), when it has an English Wikipedia genus article (owner, 2026-11-27) or when
   the Catalogue of Life accepts it as a living genus. Names only GBIF accepts are DOUBTFUL (listed, not collected:
   add them with --extra once checked). Everything else is REJECTED with its reason (synonym, nomen dubium, form
   taxon, excluded.yaml, not_written.yaml). Genera that have an entry in another volume are left to that volume.
3. Collection, for every valid genus: PBDB species, occurrences and collections; the fixed Wikipedia revision (text,
   taxobox, citations, files); Commons candidates; iNaturalist photographs and GBIF present-day distribution for the
   living ones; PhyloPic silhouettes; scientific articles (OpenAlex + Europe PMC) and open-access figures; contact
   sheets. Written in the layout harvest.py always used (data/raw/<volume>/*.json), so draft_genera.py, the triage page
   and the registry keep working.
4. Raw volume file data/raw/<volume>/volume.json: one record per valid genus with everything an entry needs (authority,
   type species, species, ages, formations, placement hints, Wikipedia lead and facts, citations, papers, image
   suggestions, silhouette, distribution) and `gaps`: what no source gave. The AI drafts are written from it, and a gap
   never stops an entry from being written (owner, 2026-12-02): it becomes a pending item of the entry.

Writes data/raw/<volume>/census.json and census.md (the run summary). Nothing in entries/ is changed.
"""
import datetime, json, os, pathlib, re, sys, time, types
# The standard library's queue (used by ThreadPoolExecutor) must be loaded before scripts/ goes on sys.path:
# scripts/queue.py would otherwise shadow it (run 46992757109 failed with "queue has no attribute SimpleQueue").
import queue, concurrent.futures.thread  # noqa: F401,E401
import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts/fetch"))
sys.path.insert(0, str(ROOT / "scripts"))
import census as C  # noqa: E402
import harvest as H  # noqa: E402
import deferred as DF  # noqa: E402

TODAY = datetime.date.today().isoformat()
GBIF = "https://api.gbif.org/v1"
GBIF_BACKBONE = "d7dddbf4-2cf0-4f39-9b2a-bb099caae36c"
EXTANT = ("extant", True, 1, "1")


# ---------------------------------------------------------------- request
def pbdb_base(clades, exclude):
    """PBDB base_name: every clade, each minus the excluded ones ("A^X^Y,B^X^Y")."""
    return ",".join(c + "".join("^" + x for x in exclude) for c in clades)


def split(s):
    return [x.strip() for x in (s or "").split(",") if x.strip()]


# ---------------------------------------------------------------- network (replaced by fakes in tests)
def gbif_get(path, params):
    return H.fetch_json(f"{GBIF}/{path}", params)


def gbif_key(name):
    """GBIF backbone key of a higher taxon given by name (exact, accepted or doubtful), or None."""
    m = gbif_get("species/match", dict(name=name, kingdom="Animalia", strict="true", verbose="false")) or {}
    if m.get("matchType") == "EXACT" and m.get("status") in ("ACCEPTED", "DOUBTFUL"):
        return m.get("usageKey")
    return None


def gbif_genera(name):
    """Genus names of the GBIF backbone under a higher taxon -> {genus: {key, status, accepted, family, order, class,
    authority, extinct}} (synonyms and doubtful names included, so the triage can say why a name is left out)."""
    key = gbif_key(name)
    if not key:
        print(f"  ! GBIF: no exact backbone taxon named {name}")
        return None
    out, off = {}, 0
    while True:
        r = gbif_get("species/search", dict(highertaxonKey=key, rank="GENUS", datasetKey=GBIF_BACKBONE, limit=1000,
                                            offset=off)) or {}
        res = r.get("results") or []
        for x in res:
            g = x.get("canonicalName") or (x.get("scientificName") or "").split(" ")[0]
            if not re.fullmatch(r"[A-Z][a-z]+", g or ""):
                continue
            rec = dict(key=x.get("key"), status=x.get("taxonomicStatus") or "", accepted=x.get("accepted", ""),
                       family=x.get("family", ""), order=x.get("order", ""), cls=x.get("class", ""),
                       authority=x.get("authorship", "").strip(), extinct=x.get("extinct"))
            if g not in out or out[g]["status"] != "ACCEPTED":  # an accepted usage wins over a synonym of the same name
                out[g] = rec
        off += len(res)
        if not res or r.get("endOfRecords") or off >= 100000:
            return out
        time.sleep(0.2)


def col_has(name):
    import living as L
    return L.col_taxon(H.fetch_json, name) is not None


def col_genera(bases, skip):
    import living as L
    return L.col_genera(H.fetch_json, bases, skip=skip)


NET = types.SimpleNamespace(pbdb=H.pbdb, gbif_genera=gbif_genera, col_has=col_has, col_genera=col_genera,
                            wiki_pages=C.wiki_category_pages, wiki_texts=C.wiki_texts, literature=C.literature)


# ---------------------------------------------------------------- the atlas as it is
def load_atlas():
    a = C.load_atlas()
    nw = yaml.safe_load((ROOT / "data/census/not_written.yaml").read_text()) or [] if (ROOT / "data/census/not_written.yaml").exists() else []
    a["not_written"] = {x["name"]: x for x in nw}
    a["deferred"] = DF.all_deferred(ROOT)  # genera a selective volume leaves for later (2026-12-31): still valid
    return a


# ---------------------------------------------------------------- 1. census
def wiki_config(vol, clades, families, terms=None):
    """Wikipedia categories and literature words: from data/census/sources.yaml when the volume is there, else the
    clades and their families (Wikipedia names most bird, mammal and dinosaur categories after the taxon)."""
    src = yaml.safe_load((ROOT / "data/census/sources.yaml").read_text()) or {}
    if vol in src:
        return src[vol], "data/census/sources.yaml"
    cats = list(dict.fromkeys(clades + sorted(families)))[:60]
    return dict(wikipedia=dict(categories=cats, depth=2), literature=terms or clades), "clades and families (automatic)"


def run_census(vol, clades, exclude, base, since, atlas, net=NET, living_bases=None, wiki_on=True, lit_on=True, extra=()):
    print("PBDB…", flush=True)
    gen, species, inv = net.pbdb(base)
    pbv = {r["taxon_name"]: r for r in gen}
    pbi = {r["taxon_name"]: r for r in inv if r["taxon_name"] not in pbv}

    print("GBIF backbone…", flush=True)
    gb, gb_missing = {}, []
    for c in clades:
        got = net.gbif_genera(c)
        if got is None:
            gb_missing.append(c)
            continue
        for g, r in got.items():
            if g not in gb or gb[g]["status"] != "ACCEPTED":
                gb[g] = r
    for x in exclude:  # the fraction: genera of the excluded clades leave the GBIF list
        for g in (net.gbif_genera(x) or {}):
            gb.pop(g, None)
    families = {r.get("family") for r in gen if r.get("family") not in (None, "", "NO_FAMILY_SPECIFIED")}
    families |= {r["family"] for r in gb.values() if r.get("family") and r.get("status") == "ACCEPTED"}
    excl_fam = {r.get("family") for x in exclude for r in (net.gbif_genera(x) or {}).values()} if exclude else set()
    families -= excl_fam

    print("Catalogue of Life (living genera)…", flush=True)
    bases = []
    for b in (living_bases or clades):  # a clade COL lacks (superorders, unranked clades) is replaced by its families
        bases += [b] if net.col_has(b) else sorted(f for f in families if f)
    bases = list(dict.fromkeys(bases))
    # GBIF "doubtful" does not outweigh COL (2026-12-27: ten catfish genera were lost); its synonyms do, unless named in `extra`.
    skip = (set(pbi) | {g for g, v in gb.items() if v["status"] not in ("ACCEPTED", "DOUBTFUL") and g not in pbv}) - set(extra or ())
    col = net.col_genera(bases, skip) if bases else {}
    if exclude:
        gone = {g for x in exclude for g in (net.gbif_genera(x) or {})}
        col = {g: d for g, d in col.items() if g not in gone and d.get("family") not in excl_fam and d.get("order") not in exclude}

    print("Wikipedia…", flush=True)
    cfg, cfg_from = wiki_config(vol, clades, families)
    w = cfg.get("wikipedia") or {}
    pages, missing_cats, truncated, _ = (net.wiki_pages(w.get("categories", []), w.get("depth", 2)) if w.get("categories") and wiki_on
                                         else ({}, [], False, {}))
    cand = {}
    for t in pages:
        n = C.title_to_name(t)
        if n:
            cand.setdefault(n, t)
    vouched = set(pbv) | set(col)
    texts = net.wiki_texts(sorted(t for n, t in cand.items() if n not in vouched)) if cand else {}
    wiki = {}
    for n, t in cand.items():
        if n in vouched:
            wiki[n] = dict(title=t, genus=True)
            continue
        wt = (texts.get(t) or {}).get("wikitext", "")
        red = re.match(r"#REDIRECT\s*\[\[([^\]|#]+)", wt, re.I)
        wiki[n] = dict(title=t, genus=bool(wt) and not red and C.wiki_is_genus(wt, n), redirect=red.group(1) if red else None)
        if wiki[n]["genus"]:
            tb = H.taxobox(wt)
            wiki[n].update(authority=tb.get("authority", ""), fossil_range=tb.get("fossil_range", ""))

    print("Literature leads…", flush=True)
    leads = []
    for p in net.literature(cfg.get("literature") or clades, since) if lit_on else []:
        for n in C.genus_leads(p["title"]):
            leads.append(dict(name=n, **p))
    return dict(volume=vol, clades=clades, exclude=exclude, pbdb_base=base, date=TODAY, since=since,
                wikipedia_config=dict(cfg, source=cfg_from), wikipedia_missing_categories=missing_cats,
                wikipedia_truncated=truncated, gbif_missing=gb_missing, col_bases=bases,
                pbdb_genera=gen, pbdb_species=species, pbdb_invalid=inv, gbif=gb, col=col, wiki=wiki, leads=leads)


# ---------------------------------------------------------------- 2. triage
def pbdb_reason(r):
    d = (r.get("difference") or r.get("status") or "invalid").strip()
    return f"{d} {r['accepted_name']}".strip() if r.get("accepted_name") and r["accepted_name"] != r["taxon_name"] else d


def triage(c, atlas, vol, extra=()):
    """-> dict(valid, doubtful, rejected, other_volume, leads). Valid = PBDB valid, a Wikipedia genus article, or a
    Catalogue of Life living genus (any one is enough); --extra names are valid by the owner's decision."""
    pbv = {r["taxon_name"]: r for r in c["pbdb_genera"]}
    pbi = {r["taxon_name"]: r for r in c["pbdb_invalid"] if r["taxon_name"] not in pbv}
    gb, col, wiki = c["gbif"], c["col"], c["wiki"]
    names = set(pbv) | set(pbi) | {g for g, r in gb.items()} | set(col) | {n for n, x in wiki.items() if x.get("genus")} | set(extra)
    valid, doubtful, rejected, other = {}, {}, {}, {}
    for n in sorted(names):
        p, pi, g, w = pbv.get(n), pbi.get(n), gb.get(n), wiki.get(n) or {}
        rec = p or pi or {}
        if C.is_form_taxon(rec) and n not in extra:  # an "extra" name overrides a wrong PBDB flag (Chaohusaurus, 2026-12-05)
            rejected[n] = "form taxon (ichnogenus or oogenus; PBDB flags " + rec.get("flags", "") + ")"
            continue
        if n in atlas["entries"] and atlas["entries"][n] != vol:
            other[n] = atlas["entries"][n]
            continue
        if n in atlas["excluded"]:
            rejected[n] = f"excluded.yaml: {atlas['excluded'][n] or 'excluded'}"
            continue
        nw = atlas.get("not_written", {}).get(n)
        if nw and nw.get("reason") != "no source":  # "no source" is not a reason to leave a valid genus out any more
            rejected[n] = f"not_written.yaml: {nw.get('reason')}"
            continue
        p_ok = bool(p) and not p.get("difference")
        w_ok = bool(w.get("genus"))
        c_ok = n in col
        g_ok = bool(g) and g.get("status") == "ACCEPTED"
        conflicts = []
        if p and p.get("difference"):
            conflicts.append(f"PBDB: {pbdb_reason(p)}")
        elif pi:
            conflicts.append(f"PBDB: {pbdb_reason(pi)}")
        if g and not g_ok:
            conflicts.append(f"GBIF: {g['status'].lower().replace('_', ' ')}" + (f" of {g['accepted']}" if g.get("accepted") else ""))
        if p_ok or w_ok or c_ok or n in extra:
            living = c_ok or (p or {}).get("is_extant") in EXTANT
            valid[n] = dict(sources=[s for s, ok in (("pbdb", p_ok), ("wikipedia", w_ok), ("col", c_ok), ("gbif", g_ok),
                                                       ("owner", n in extra)) if ok],
                            extant=bool(living), conflicts=conflicts, has_entry=atlas["entries"].get(n) == vol,
                            family=(p or {}).get("family") or (col.get(n) or {}).get("family") or (g or {}).get("family") or "",
                            order=(p or {}).get("order") or (col.get(n) or {}).get("order") or (g or {}).get("order") or "",
                            wikipedia=w.get("title"))
        elif conflicts:
            rejected[n] = "; ".join(conflicts) + (f"; Wikipedia redirects to {w['redirect']}" if w.get("redirect") else "")
        elif g_ok:
            doubtful[n] = dict(reason="only GBIF lists it as accepted (no PBDB record, Wikipedia genus article or COL "
                                      "living genus): check, then add it with \"extra\"",
                               family=g.get("family", ""), authority=g.get("authority", ""), gbif_key=g.get("key"))
    known = set(atlas["entries"]) | set(atlas["excluded"]) | set(valid) | set(rejected) | set(doubtful)
    leads = [x for x in c.get("leads", []) if x["name"] not in known]
    return dict(valid=valid, doubtful=doubtful, rejected=rejected, other_volume=other, leads=leads)


def report(c, t):
    v = t["valid"]
    nl = sum(1 for x in v.values() if x["extant"])
    by = lambda s: sum(1 for x in v.values() if x["sources"] == [s])
    L = [f"## Atlas census: {c['volume']} — {', '.join(c['clades'])}" + (f" minus {', '.join(c['exclude'])}" if c["exclude"] else "")
         + f" ({c['date']})", "",
         f"**{len(v)} valid genera** ({len(v) - nl} extinct, {nl} living; {sum(x['has_entry'] for x in v.values())} already have an entry), "
         f"{len(t['doubtful'])} doubtful, {len(t['rejected'])} rejected, {len(t['other_volume'])} left to other volumes.", "",
         f"- Sources: PBDB {len(c['pbdb_genera'])} valid + {len(c['pbdb_invalid'])} invalid names; GBIF {len(c['gbif'])} names "
         f"({sum(1 for r in c['gbif'].values() if r['status'] == 'ACCEPTED')} accepted); Catalogue of Life {len(c['col'])} living genera; "
         f"Wikipedia {sum(1 for x in c['wiki'].values() if x.get('genus'))} genus articles (categories: {c['wikipedia_config']['source']}).",
         f"- Valid through one source only: PBDB {by('pbdb')}, Wikipedia {by('wikipedia')}, COL {by('col')}.",
         f"- PBDB base: `{c['pbdb_base']}`; COL bases: {', '.join(c['col_bases']) or 'none'}."]
    if c["gbif_missing"]:
        L.append(f"- **GBIF has no backbone taxon named** {', '.join(c['gbif_missing'])} (give its families or orders as clades).")
    if c["wikipedia_missing_categories"]:
        L.append(f"- Wikipedia categories not found: {', '.join(c['wikipedia_missing_categories'][:30])}.")
    if c["wikipedia_truncated"]:
        L.append("- **The Wikipedia crawl hit its page cap**: give a sources.yaml entry with narrower categories.")
    L.append("")
    con = {n: x for n, x in v.items() if x["conflicts"]}
    if con:
        L += ["### Valid, but a source disagrees (written; the disagreement goes into the entry's notes)", ""]
        L += [f"- *{n}* ({', '.join(x['sources'])}): {'; '.join(x['conflicts'])}" for n, x in sorted(con.items())[:150]]
        L.append("")
    if t["doubtful"]:
        L += ["### Doubtful: only GBIF accepts them (not collected; add with `extra` after checking)", ""]
        L += [f"- *{n}* {x['authority']} ({x['family']})" for n, x in sorted(t["doubtful"].items())[:200]]
        L.append("")
    if t["rejected"]:
        L += ["### Rejected", "", "| Genus | Why |", "|---|---|"]
        L += [f"| *{n}* | {why} |" for n, why in sorted(t["rejected"].items())[:400]]
        L.append("")
    if t["other_volume"]:
        L += ["### Left to the volume that already has them", "", ", ".join(f"*{n}* ({vv})" for n, vv in sorted(t["other_volume"].items())), ""]
    if t["leads"]:
        L += ["### Literature leads (new names in titles; check each, then add with `extra`)", ""]
        L += [f"- *{x['name']}* — {x['title']} ({x.get('journal') or ''}, {x.get('year') or ''})"
              + (f" https://doi.org/{x['doi']}" if x.get("doi") else "") for x in t["leads"][:80]]
        L.append("")
    return "\n".join(L)


# ---------------------------------------------------------------- 3. collection
MERGE_LISTS_BY = {"records": "taxon_name"}


def merge(old, new):
    """New data into old data of the same file layout (for "merge": genera added to a volume already harvested, so its
    raw files keep the genera they had): dicts of genera, pages, files… are updated; record lists are joined by name;
    plain lists (occurrence rows, leads) are joined without duplicates; dates and other scalars take the new value."""
    if isinstance(old, dict) and isinstance(new, dict):
        out = dict(old)
        for k, v in new.items():
            out[k] = merge(old[k], v) if k in old and isinstance(old[k], (dict, list)) and type(old[k]) is type(v) else v
            if k in MERGE_LISTS_BY and isinstance(v, list) and isinstance(old.get(k), list):
                key = MERGE_LISTS_BY[k]
                have = {x.get(key): x for x in old[k] if isinstance(x, dict)}
                have.update({x.get(key): x for x in v if isinstance(x, dict)})
                out[k] = list(have.values())
        return out
    if isinstance(old, list) and isinstance(new, list):
        seen = {json.dumps(x, sort_keys=True) for x in old}
        return old + [x for x in new if json.dumps(x, sort_keys=True) not in seen]
    return new


def writer(raw, merging):
    def w(name, obj):
        f = raw / name
        if merging and f.exists():
            obj = merge(json.loads(f.read_text()), obj)
        f.write_text(json.dumps(obj, ensure_ascii=False, indent=0))
    return w
def gbif_distribution(names, hints):
    import gbif as G
    out = {}
    for i, g in enumerate(names):
        out[g] = G.genus_record(G.fetch_json, g, hints.get(g, {}))
        out[g]["hints"] = hints.get(g, {})
        if i % 50 == 0:
            print(f"  GBIF distribution {i}/{len(names)}", flush=True)
        time.sleep(0.1)
    return out


def merge_gbif(gen):
    """Add the volume's living genera to data/raw/gbif/distribution.json (read by scripts/distribution.py)."""
    import gbif as G
    f = ROOT / "data/raw/gbif/distribution.json"
    f.parent.mkdir(parents=True, exist_ok=True)
    old = json.loads(f.read_text()) if f.exists() else {}
    allg = old.get("genera", {})
    allg.update(gen)
    f.write_text(json.dumps(dict(downloaded=TODAY, source="GBIF.org occurrence search API", api=GBIF, basis_of_record=G.WILD,
                                 not_native=G.NOT_NATIVE, genera=dict(sorted(allg.items()))), ensure_ascii=False, indent=1) + "\n")


def collect(vol, c, t, sheet_dir=None, only=None, oa=True, merging=False):
    raw = ROOT / "data/raw" / vol
    raw.mkdir(parents=True, exist_ok=True)
    w = writer(raw, merging)
    v = t["valid"]
    names = sorted(n for n in v if not only or n in only)
    living = {n for n in names if v[n]["extant"]}
    col = {n: d for n, d in c["col"].items() if n in v}
    gen = c["pbdb_genera"]
    w("pbdb_genera.json", dict(downloaded=TODAY, base=c["pbdb_base"], records=gen))
    w("pbdb_species.json", dict(downloaded=TODAY, base=c["pbdb_base"], species=c["pbdb_species"]))
    w("pbdb_invalid.json", dict(downloaded=TODAY, base=c["pbdb_base"], records=c["pbdb_invalid"]))
    w("col_living.json", dict(downloaded=TODAY, source=H.COL_SOURCE, bases=c["col_bases"], genera=col))
    pbn = {r["taxon_name"] for r in gen}
    w("wiki_only.json", dict(downloaded=TODAY, group=vol, genera={n: dict(title=v[n]["wikipedia"], category="")
                                                                    for n in v if "wikipedia" in v[n]["sources"] and n not in pbn and n not in col}))
    print("PBDB occurrences and collections…", flush=True)
    rows, cols = H.occs(c["pbdb_base"])
    w("pbdb_occs.json", rows)
    w("pbdb_colls.json", cols)
    print(f"Wikipedia ({len(names)} genera)…", flush=True)
    titles = {n: v[n]["wikipedia"] for n in names if v[n].get("wikipedia") and v[n]["wikipedia"] != n}
    wk = H.wiki(names, titles)
    H.wiki_retry(wk)
    w("wiki.json", dict(downloaded=TODAY, pages=wk))
    nsp = {g: len(s) for g, s in c["pbdb_species"].items()}
    for g, d in col.items():
        nsp[g] = max(nsp.get(g, 0), len(d["species"]))
    print("Commons…", flush=True)
    files = H.commons(wk, names, nsp, living)
    w("commons.json", dict(downloaded=TODAY, files=files))
    if living:
        import living as L
        print(f"iNaturalist ({len(living)} living genera)…", flush=True)
        inat = L.inat_photos(H.fetch_json, sorted(living), c["col_bases"] or c["clades"], cap=lambda g: H.cap_for(nsp.get(g, 0)))
        w("inat.json", dict(downloaded=TODAY, source=H.INAT_SOURCE, files=inat))
        files = dict(files, **inat)
        print("GBIF present-day distribution…", flush=True)
        hints = {g: {k: x for k, x in (("class", c["gbif"].get(g, {}).get("cls")), ("family", v[g]["family"]),
                                        ("order", v[g]["order"])) if x} for g in living}
        dist = gbif_distribution(sorted(living), hints)
        w("gbif.json", dict(downloaded=TODAY, source="GBIF.org occurrence search API", genera=dist))
        merge_gbif(dist)
    print("PhyloPic…", flush=True)
    pb = {r["taxon_name"]: r for r in gen}
    lineage = {g: [x for x in ((pb.get(g) or {}).get("family"), (pb.get(g) or {}).get("parent_name"), v[g]["family"], v[g]["order"])
                   if x and x != "NO_FAMILY_SPECIFIED"] for g in names}
    lineage = {g: list(dict.fromkeys(x)) for g, x in lineage.items()}
    w("phylopic.json", dict(downloaded=TODAY, silhouettes=H.phylopic(names, lineage)))
    print("Scientific articles…", flush=True)
    pp = H.papers(names, living=living)
    w("papers.json", dict(downloaded=TODAY, sources=["OpenAlex", "Europe PMC"], papers=pp))
    if oa:
        print("Open-access figures…", flush=True)
        of = H.oa_figures(names)
        w("oa_figures.json", dict(downloaded=TODAY, figures=of))
        if sheet_dir:
            H.oa_sheets(of, sheet_dir / "oa")
    if sheet_dir:
        print("Contact sheets…", flush=True)
        H.sheets(files, names, sheet_dir)
    print(f"collected: {len(names)} genera ({len(living)} living), {len(rows)} occurrences, {len(files)} candidate pictures")


# ---------------------------------------------------------------- 4. the raw volume file
_TS = None


def timescale():
    global _TS
    if _TS is None:
        d = json.loads((ROOT / "data/raw/timescale/pbdb_ics_2024.json").read_text())
        i = {k: n for n, k in enumerate(d["fields"])}
        _TS = {r[i["name"]]: (float(r[i["base_ma"]]), float(r[i["top_ma"]])) for r in d["records"]}
    return _TS


def age_from_range(text):
    """Wikipedia taxobox `fossil_range` -> (first_ma, last_ma, early, late) or None: the numbers of {{fossil range|a|b}},
    else the ICS intervals named in it ("Early X", "Late X" fall back to X when the timescale lacks them)."""
    if not text:
        return None
    t = re.sub(r"<[^>]+>|'''?|\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", text)
    m = re.search(r"\{\{\s*fossil\s*range\s*\|\s*(\d+(?:\.\d+)?)\s*(?:\|\s*(\d+(?:\.\d+)?))?", t, re.I)
    ts = timescale()
    names = []
    for part in re.split(r"[|{}–—\-,;()~]| to ", re.sub(r"\{\{\s*fossil\s*range", "", t, flags=re.I)):
        p = part.strip()
        q = p if p in ts else re.sub(r"^(Early|Middle|Late|Lower|Upper)\s+", "", p)
        if q in ts:
            names.append(q)
    if m:
        a = float(m.group(1))
        b = float(m.group(2)) if m.group(2) else a
        if a >= b:
            at = lambda x: min((n for n, (bs, tp) in ts.items() if bs >= x >= tp), key=lambda n: ts[n][0] - ts[n][1], default="")
            e1, e2 = at(a), at(b)
            return a, b, e1, e2 if e2 != e1 else ""
    if names:
        a = max(ts[n][0] for n in names)
        b = min(ts[n][1] for n in names)
        old = max(names, key=lambda n: ts[n][0])
        young = min(names, key=lambda n: ts[n][1])
        return a, b, old, young if young != old else ""
    return None


FACT = re.compile(r"(\d(\.\d+)? ?(m|metres|meters|cm|mm|kg|g|ft)\b|length|long\b|weigh|wingspan|holotype|specimen|"
                  r"[A-Z]{2,}[ -]?[A-Z]*\s?\d{2,}|diet|feed|fed\b|prey|teeth|habitat|forest|nest|breed)", re.I)


def wiki_bits(w):
    t = re.sub(r"\n+", " ", w.get("text", ""))
    sents = re.split(r"(?<=[.!?])\s+", t)
    return " ".join(sents[:5])[:900], " ".join(x for x in sents[5:] if FACT.search(x))[:1400]


def build_volume(vol, census=None, merging=False):
    """data/raw/<vol>/volume.json from the collected files (offline)."""
    import draft_genera as D
    raw = ROOT / "data/raw" / vol
    cj = census or json.loads((raw / "census.json").read_text())
    R = D.raw(vol)
    gb = json.loads((raw / "gbif.json").read_text())["genera"] if (raw / "gbif.json").exists() else {}
    oa = json.loads((raw / "oa_figures.json").read_text())["figures"] if (raw / "oa_figures.json").exists() else {}
    sys.path.insert(0, str(ROOT / "scripts"))
    import distribution as DI
    out = {}
    for n, v in sorted(cj["valid"].items()):
        r, w, col = R["gen"].get(n, {}), R["wiki"].get(n, {}), R["col"].get(n)
        wok = bool(w) and not w.get("missing") and not w.get("disambiguation") and w.get("about_genus")
        tb = w.get("taxobox") or {} if wok else {}
        gaps = []
        # authority
        if r.get("taxon_attr"):
            auth = dict(value=r["taxon_attr"].strip("() "), source="PBDB")
        elif col and col.get("authority"):
            auth = dict(value=D.col_authority(col["authority"]).strip("()"), source="Catalogue of Life")
        elif tb.get("authority"):
            auth = dict(value=re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]|'", r"\1", tb["authority"]).replace(",", "").strip("() "),
                        source=f"Wikipedia taxobox, revision {w.get('revid')}")
        else:
            auth = None
            gaps.append("authority")
        sp = D.species(R, n)
        if not sp:
            gaps.append("species")
        ts_box = re.sub(r"\{\{[^}]*\}\}|'|\[|\]|†", "", tb.get("type_species", "")).strip()
        if r.get("type_taxon_name"):
            ts = dict(value=r["type_taxon_name"], source="PBDB type taxon")
        elif re.fullmatch(rf"{n} [a-z]+", ts_box):
            ts = dict(value=ts_box, source=f"Wikipedia taxobox, revision {w.get('revid')}")
        elif len(sp) == 1:
            ts = dict(value=sp[0]["name"], source="the only valid species")
        else:
            ts = None
            gaps.append("type_species")
        # ages
        if r.get("firstapp_max_ma") is not None:
            age = dict(first_ma=r["firstapp_max_ma"], last_ma=0.0 if v["extant"] else r.get("lastapp_min_ma"),
                       early=r.get("early_interval", ""), late="Holocene" if v["extant"] else r.get("late_interval", ""),
                       source="PBDB", occurrences=int(r.get("n_occs") or 0))
        elif v["extant"]:
            age = dict(first_ma=0.0117, last_ma=0.0, early="Holocene", late="", source="living genus without fossil record in PBDB",
                       occurrences=0)
        elif age_from_range(tb.get("fossil_range")):
            a, b, e1, e2 = age_from_range(tb["fossil_range"])
            age = dict(first_ma=a, last_ma=b, early=e1, late=e2, occurrences=0,
                       source=f"Wikipedia taxobox fossil range \"{re.sub(r'<[^>]+>', '', tb['fossil_range'])[:80]}\", revision {w.get('revid')}")
        else:
            age = None
            gaps.append("age")
        fm = D.formations(R, n)
        if not fm and not v["extant"]:
            gaps.append("formations")
        if not wok:
            gaps.append("wikipedia")
        lead, facts = wiki_bits(w) if wok else ("", "")
        cites = [dict(n=k, who=(c.get("last1") or c.get("last") or c.get("author1") or c.get("authors") or "")[:30],
                      year=(c.get("year") or c.get("date") or "")[:4], title=c.get("title", "")[:110], doi=c.get("doi", ""))
                 for k, c in enumerate(w.get("cites", []), 1)] if wok else []
        pp = R["papers"].get(n, [])
        papers = [dict(n=k, year=x.get("year"), authors=(x.get("authors") or "")[:60], title=x["title"][:140], doi=x.get("doi"),
                       oa=x.get("oa"), in_title=x.get("in_title"), **({"abstract": (x.get("abstract") or "")[:700]} if not wok and k <= 2 else {}))
                  for k, x in enumerate(pp[:8], 1)]
        if not cites and not papers:
            gaps.append("literature")
        imgs = D.auto_images(R, n)
        files = D.files_of(R, n)
        if not imgs:
            gaps.append("images")
        sil = R["sil"].get(n)
        if not sil:
            gaps.append("silhouette")
        dist = None
        if v["extant"]:
            g = gb.get(n)
            if g and g.get("matched"):
                keep, intro = DI.countries_of(g)
                dist = dict(gbif_key=g["key"], countries=keep, introduced=intro)
            else:
                gaps.append("distribution")
        out[n] = dict(
            name=n, extant=v["extant"], sources=v["sources"], conflicts=v["conflicts"], has_entry=v["has_entry"],
            authority=auth, type_species=ts, species=[dict(name=s["name"], authority=s["authority"], first_ma=s["first_ma"],
                                                           last_ma=s["last_ma"]) for s in sp],
            age=age, formations=[dict(formation=f["formation"], country=f["country"], interval=f["interval"], n=f["occurrences"]) for f in fm],
            placement=dict(pbdb_parent=r.get("parent_name", ""), family=v["family"], order=v["order"],
                           wikipedia_parent=re.sub(r"\[\[|\]\]", "", tb.get("parent", ""))[:60]),
            pbdb_reference=re.sub(r"<[^>]+>", "", r.get("primary_reference") or "")[:300],
            wikipedia=dict(title=w.get("title"), revid=w.get("revid"), lead=lead, facts=facts, original_guess=D.auto_original(R, n)) if wok else None,
            citations=cites[:14], papers=papers,
            images=dict(candidates=len(files), suggested=[[k, kd, files[k - 1][0][5:70]] for k, kd in imgs],
                        unsure=[[k, t[5:70]] for k, t in D.unsure_images(R, n)],
                        oa_figures=len(oa.get(n) or []), sheet=f"sheets/{vol}: {n}.jpg"),
            silhouette=dict(matched=sil["matched"], genus_level=sil["genus_level"]) if sil else None,
            distribution=dist, gaps=gaps)
    doc = dict(volume=vol, clades=cj["clades"], exclude=cj["exclude"], census_date=cj["date"], built=TODAY,
               counts=dict(valid=len(out), extinct=sum(not x["extant"] for x in out.values()), living=sum(x["extant"] for x in out.values()),
                           with_entry=sum(x["has_entry"] for x in out.values()),
                           gaps={k: sum(k in x["gaps"] for x in out.values()) for k in
                                 ("authority", "type_species", "species", "age", "formations", "wikipedia", "literature",
                                  "images", "silhouette", "distribution")}),
               rule="Every genus here is written, whatever its gaps: a gap becomes a pending item of the entry (owner, 2026-12-02).",
               genera=out)
    if merging and (raw / "volume.json").exists():  # keep the genera of earlier runs, recount
        old = json.loads((raw / "volume.json").read_text())
        doc["genera"] = dict(sorted(dict(old.get("genera", {}), **out).items()))
        allg = doc["genera"].values()
        doc["clades"] = list(dict.fromkeys(old.get("clades", []) + doc["clades"]))
        doc["counts"].update(valid=len(doc["genera"]), extinct=sum(not x["extant"] for x in allg), living=sum(x["extant"] for x in allg),
                             with_entry=sum(x["has_entry"] for x in allg),
                             gaps={k: sum(k in x["gaps"] for x in allg) for k in doc["counts"]["gaps"]})
    (raw / "volume.json").write_text(json.dumps(doc, ensure_ascii=False, indent=0))
    print(f"volume.json: {len(out)} genera; gaps: " + ", ".join(f"{k} {n}" for k, n in doc["counts"]["gaps"].items() if n))
    return doc


# ---------------------------------------------------------------- command line
def arg(a, k, default=None):
    return a[a.index(k) + 1] if k in a else default


def main():
    a = sys.argv[1:]
    vol = a[0]
    raw = ROOT / "data/raw" / vol
    if "--volume-only" in a:
        build_volume(vol)
        return
    clades, exclude = split(arg(a, "--clade")), split(arg(a, "--exclude"))
    if not clades:
        raise SystemExit("--clade is required")
    base = arg(a, "--pbdb") or pbdb_base(clades, exclude)
    since = int(arg(a, "--since") or C.DEFAULT_SINCE)
    extra = split(arg(a, "--extra"))
    only = split(arg(a, "--genera")) or None
    sheet_dir = pathlib.Path(arg(a, "--sheets")) if "--sheets" in a else None
    atlas = load_atlas()
    c = run_census(vol, clades, exclude, base, since, atlas, living_bases=split(arg(a, "--living")) or None, extra=extra)
    t = triage(c, atlas, vol, extra)
    raw.mkdir(parents=True, exist_ok=True)
    cj = dict({k: c[k] for k in ("volume", "clades", "exclude", "pbdb_base", "date", "since", "wikipedia_config",
                                 "wikipedia_missing_categories", "gbif_missing", "col_bases")}, **t)
    merging = "--merge" in a
    if merging and (raw / "census.json").exists():
        old = json.loads((raw / "census.json").read_text())
        cj = merge(old, cj)
        if only:  # a run for a few genera of a narrower clade knows less about the others: they keep their record (2026-12-25)
            cj["valid"].update({n: x for n, x in old.get("valid", {}).items() if n not in only})
    (raw / "census.json").write_text(json.dumps(cj, ensure_ascii=False, indent=1))
    md = report(c, t)
    (raw / "census.md").write_text(md + "\n")
    pathlib.Path("/tmp/atlas_report.md").write_text(md + "\n")
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as f:
            f.write(md + "\n")
    print(md.split("\n\n")[1], flush=True)
    if "--fame" in a:  # so that scripts/deferred.py review can name the well-known genera a selection leaves out
        import fame as FM
        print("Wikipedia fame…", flush=True)
        got = FM.fame_of({n: x.get("wikipedia") or n for n, x in t["valid"].items()})
        writer(raw, merging)("fame.json", dict(downloaded=TODAY, basis=FM.BASIS, genera=got))
    if arg(a, "--stop") == "census":
        return
    collect(vol, c, t, sheet_dir, only, oa="--no-oa" not in a, merging=merging)
    if arg(a, "--stop") == "collect":
        return
    build_volume(vol, dict(cj, valid={n: x for n, x in t["valid"].items() if not only or n in only}), merging=merging)


if __name__ == "__main__":
    main()

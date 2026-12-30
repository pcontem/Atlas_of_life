"""Is a clade complete in the atlas? A coverage check across volumes (owner, 2026-12-02).

    python3 scripts/fetch/coverage.py <Clade>[,<Clade>…] [--exclude X,Y] [--wiki] [--literature] [--cap 400] [--tag NAME]

A clade is usually larger than a volume (Aves, Theropoda, Archosauria…). The same census and triage as
scripts/fetch/atlas.py (PBDB, GBIF backbone, Catalogue of Life; English Wikipedia and literature leads on request, since
for very large clades they are slow and add few lineages) list its valid genera; each genus is then looked up in the
whole atlas (entries of every volume, excluded.yaml, not_written.yaml, backbone nodes). Genera are grouped by lineage
(order → family, or PBDB parent when PBDB gives no family) and each lineage gets a status:
    complete    every valid genus has an entry (or is excluded on purpose)
    partial     some genera have entries, others do not (new discoveries, genera a harvest missed)
    missing     no genus of the lineage has an entry: a missing lineage
    selected    only living genera deferred on purpose are left (scripts/deferred.py; owner, 2026-12-30): not a gap
The report proposes, for each gap, the request that fills it with .github/workflows/atlas.yml:
    missing lineages   a new volume: the order when the whole order is missing, else its missing families, cut into
                       volumes of at most --cap genera
    partial lineages   the missing genera added to the volume that already holds the lineage ("merge": true, "genera")
Writes data/raw/coverage/<tag>/coverage_<date>.json and .md (and the run summary). Nothing in entries/ is changed.
Runs in GitHub Actions (.github/workflows/coverage.yml, triggered by data/raw/coverage_request.json).
"""
import collections, datetime, json, os, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts/fetch"))
import atlas as A  # noqa: E402

TODAY = datetime.date.today().isoformat()
NOFAM = "NO_FAMILY_SPECIFIED"


def lineage(n, c):
    """(order, family) of a genus from PBDB, then the Catalogue of Life, then GBIF; PBDB's parent stands in for a missing family."""
    p = next((r for r in c["pbdb_genera"] if r["taxon_name"] == n), None) if "_pb" not in c else c["_pb"].get(n)
    col, gb = c["col"].get(n) or {}, c["gbif"].get(n) or {}
    fam = next((x for x in ((p or {}).get("family"), col.get("family"), gb.get("family")) if x and x != NOFAM), "")
    order = next((x for x in ((p or {}).get("order"), col.get("order"), gb.get("order")) if x and x != "NO_ORDER_SPECIFIED"), "")
    if not fam and (p or {}).get("parent_name"):
        fam = f"{p['parent_name']} (PBDB parent; no family)"
    return order or "(order not given)", fam or "(family not given)"


def coverage(c, atlas, cap=400):
    """-> dict(lineages, orders, requests, totals) from a census `c` (atlas.run_census) and the atlas (atlas.load_atlas)."""
    c = dict(c, _pb={r["taxon_name"]: r for r in c["pbdb_genera"]})
    t = A.triage(c, atlas, vol="\0coverage")  # no volume is "this" volume: every genus with an entry is `other_volume`
    covered = t["other_volume"]                 # genus -> volume
    later = {n: x for n, x in t["valid"].items() if n in atlas.get("deferred", {})}  # left for later by a selective volume
    missing = {n: x for n, x in t["valid"].items() if n not in later}  # valid genera without an entry anywhere
    backbone = atlas.get("backbone", set())
    rows = collections.defaultdict(lambda: dict(covered={}, missing={}, excluded=[], deferred=[]))
    for n, vol in covered.items():
        rows[lineage(n, c)]["covered"][n] = vol
    for n, x in missing.items():
        rows[lineage(n, c)]["missing"][n] = dict(extant=x["extant"], sources=x["sources"], in_backbone=n in backbone)
    for n in later:
        rows[lineage(n, c)]["deferred"].append(n)
    for n, why in t["rejected"].items():
        if why.startswith("excluded.yaml") or why.startswith("not_written.yaml"):
            rows[lineage(n, c)]["excluded"].append(n)
    lineages = []
    for (order, fam), r in sorted(rows.items()):
        nc, nm, nd = len(r["covered"]), len(r["missing"]), len(r["deferred"])
        if not nc and not nm and not nd:
            continue
        status = ("selected" if nd else "complete") if not nm else "missing" if not nc else "partial"
        vols = collections.Counter(r["covered"].values())
        lineages.append(dict(order=order, family=fam, status=status, valid=nc + nm + nd, covered=nc, missing=nm,
                             deferred=nd,
                             living_missing=sum(x["extant"] for x in r["missing"].values()),
                             volumes=dict(vols.most_common()), missing_genera=sorted(r["missing"]),
                             excluded=sorted(r["excluded"])))
    orders = collections.OrderedDict()
    for L in lineages:
        o = orders.setdefault(L["order"], dict(order=L["order"], valid=0, covered=0, missing=0, deferred=0, families=0, missing_families=0))
        o["valid"] += L["valid"]; o["covered"] += L["covered"]; o["missing"] += L["missing"]; o["families"] += 1
        o["missing_families"] += L["status"] == "missing"
        o["deferred"] += L["deferred"]
    for o in orders.values():
        o["status"] = ("selected" if o["deferred"] else "complete") if not o["missing"] else "missing" if not o["covered"] else "partial"
    return dict(lineages=lineages, orders=list(orders.values()), requests=requests(lineages, orders, cap),
                totals=dict(valid=len(covered) + len(missing) + len(later), covered=len(covered), missing=len(missing), deferred=len(later),
                            lineages=len(lineages), missing_lineages=sum(L["status"] == "missing" for L in lineages),
                            partial_lineages=sum(L["status"] == "partial" for L in lineages)),
                doubtful=t["doubtful"], rejected=len(t["rejected"]))


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:40]


def chunks(items, cap):
    """[(name, size)] -> lists whose sizes add up to at most cap (an item larger than cap stands alone)."""
    out, cur, n = [], [], 0
    for name, size in items:
        if cur and n + size > cap:
            out.append(cur)
            cur, n = [], 0
        cur.append(name)
        n += size
    return out + ([cur] if cur else [])


def requests(lineages, orders, cap):
    """Requests for atlas.yml that fill the gaps: new volumes for missing lineages, merges for partial ones."""
    real = lambda f: not f.startswith("(") and "PBDB parent" not in f
    out = []
    for o in orders.values():
        miss = [L for L in lineages if L["order"] == o["order"] and L["status"] == "missing"]
        if not miss:
            continue
        size = sum(L["missing"] for L in miss)
        if o["status"] == "missing" and size <= cap and not o["order"].startswith("("):
            out.append(dict(kind="new volume", genera=size, lineages=[L["family"] for L in miss],
                            request=dict(volume=slug(o["order"]), clade=o["order"], run=1)))
            continue
        named = [(L["family"], L["missing"]) for L in miss if real(L["family"])]
        loose = [L for L in miss if not real(L["family"])]
        for k, part in enumerate(chunks(named, cap), 1):
            n = sum(s for f, s in named if f in part)
            vol = slug(o["order"] if not o["order"].startswith("(") else part[0]) + (f"-{k}" if len(part) < len(named) else "")
            out.append(dict(kind="new volume", genera=n, lineages=part, request=dict(volume=vol, clade=",".join(part), run=1)))
        for L in loose:  # no family to harvest by: the genera themselves, as extra names of a volume of their order
            out.append(dict(kind="new volume (genera without a family)", genera=L["missing"], lineages=[L["family"]],
                            request=dict(volume=slug(o["order"]) + "-misc", clade=o["order"] if not o["order"].startswith("(") else "",
                                         extra=",".join(L["missing_genera"]), genera=",".join(L["missing_genera"]), run=1)))
    for L in lineages:
        if L["status"] != "partial":
            continue
        vol = next(iter(L["volumes"]))
        clade = L["family"] if real(L["family"]) else (L["order"] if not L["order"].startswith("(") else "")
        out.append(dict(kind="add to volume", genera=L["missing"], lineages=[L["family"]],
                        request=dict(volume=vol, clade=clade, genera=",".join(L["missing_genera"]),
                                     extra=",".join(L["missing_genera"]), merge=True, run=1)))
    return out


def report(tag, clades, exclude, cv, census_date):
    T = cv["totals"]
    pct = 100 * T["covered"] / T["valid"] if T["valid"] else 100
    L = [f"## Coverage: {', '.join(clades)}" + (f" minus {', '.join(exclude)}" if exclude else "") + f" ({census_date})", "",
         f"**{T['covered']} of {T['valid']} valid genera have an entry ({pct:.1f} %).** {T['lineages']} lineages: "
         f"**{T['missing_lineages']} missing**, {T['partial_lineages']} partial, "
         f"{T['lineages'] - T['missing_lineages'] - T['partial_lineages']} complete"
         + (f" or selected ({T['deferred']} living genera deferred on purpose, scripts/deferred.py). " if T["deferred"] else ". ") +
         f"{len(cv['doubtful'])} doubtful names (GBIF only) are not counted.", "",
         "### By order", "", "| Order | Status | Valid | In the atlas | Missing | Families missing entirely |", "|---|---|---|---|---|---|"]
    L += [f"| {o['order']} | {o['status']} | {o['valid']} | {o['covered']} | {o['missing']} | {o['missing_families']} of {o['families']} |"
          for o in sorted(cv["orders"], key=lambda o: (o["status"] in ("complete", "selected"), -o["missing"]))]
    miss = [x for x in cv["lineages"] if x["status"] == "missing"]
    if miss:
        L += ["", "### Missing lineages (no genus in the atlas)", "", "| Order | Family | Genera | Living | Examples |", "|---|---|---|---|---|"]
        L += [f"| {x['order']} | {x['family']} | {x['missing']} | {x['living_missing']} | {', '.join('*' + g + '*' for g in x['missing_genera'][:6])} |"
              for x in sorted(miss, key=lambda x: (x["order"], -x["missing"]))]
    part = [x for x in cv["lineages"] if x["status"] == "partial"]
    if part:
        L += ["", "### Partial lineages (genera missing from a lineage the atlas has)", "", "| Order | Family | Volume | Have | Missing | Genera |", "|---|---|---|---|---|---|"]
        L += [f"| {x['order']} | {x['family']} | {', '.join(x['volumes'])} | {x['covered']} | {x['missing']} | "
              f"{', '.join('*' + g + '*' for g in x['missing_genera'][:12])}{' …' if x['missing'] > 12 else ''} |"
              for x in sorted(part, key=lambda x: -x["missing"])]
    if cv["requests"]:
        L += ["", "### Harvests that fill the gaps (`data/raw/atlas_request.json`, one per run)", ""]
        for k, r in enumerate(cv["requests"], 1):
            L.append(f"{k}. **{r['kind']}**, {r['genera']} genera ({', '.join(r['lineages'][:8])}{' …' if len(r['lineages']) > 8 else ''}):")
            L.append(f"   `{json.dumps(r['request'], ensure_ascii=False)}`")
    if not miss and not part:
        L += ["", "**The clade is complete**: every valid genus the sources list has an entry or is excluded on purpose."]
    return "\n".join(L)


def main():
    a = sys.argv[1:]
    clades = A.split(a[0])
    exclude = A.split(A.arg(a, "--exclude"))
    cap = int(A.arg(a, "--cap") or 400)
    tag = A.arg(a, "--tag") or slug("-".join(clades) + ("-minus-" + "-".join(exclude) if exclude else ""))
    atlas = A.load_atlas()
    import yaml
    src = yaml.safe_load((ROOT / "data/census/sources.yaml").read_text()) or {}
    c = A.run_census(tag, clades, exclude, A.arg(a, "--pbdb") or A.pbdb_base(clades, exclude), A.C.DEFAULT_SINCE, atlas,
                     living_bases=A.split(A.arg(a, "--living")) or None,
                     wiki_on="--wiki" in a or tag in src, lit_on="--literature" in a)
    cv = coverage(c, atlas, cap)
    out = ROOT / "data/raw/coverage" / tag
    out.mkdir(parents=True, exist_ok=True)
    doc = dict(clades=clades, exclude=exclude, date=TODAY, pbdb_base=c["pbdb_base"], gbif_missing=c["gbif_missing"],
               col_bases=c["col_bases"], wikipedia=("--wiki" in a or tag in src), **cv)
    (out / f"coverage_{TODAY}.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1))
    md = report(tag, clades, exclude, cv, TODAY)
    if c["gbif_missing"]:
        md += f"\n\nGBIF has no backbone taxon named {', '.join(c['gbif_missing'])}: its genera come from PBDB and COL only."
    (out / f"coverage_{TODAY}.md").write_text(md + "\n")
    pathlib.Path("/tmp/coverage_report.md").write_text(md + "\n")
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as f:
            f.write(md + "\n")
    print(md.split("\n\n")[1])


if __name__ == "__main__":
    main()

"""Spotlight weights: how often each genus appears in the Genus spotlight of the Index (owner, 2026-12-09).

Called by build.py, which writes `sp` (weight 1–1000) and `sg` (index into `spot_groups`) into the index record
of every genus that can be shown (a photograph, or a life restoration that is not outdated). The site draws the
25 cards by weighted sampling with caps per parent clade and per group (site/js/index-search.js).

    python3 scripts/spotlight.py [N]      # list the N genera with the largest weight and the share of each group

Settings in data/spotlight.yaml. Inputs:
  fame         data/raw/fame/fame.json (English Wikipedia page views of the last 60 days and number of language
               editions, .github/workflows/fame.yml); a genus without data counts as unknown (0).
  distinct     phylogenetic distinctiveness: sum over the nearest ancestor clades of 1 / (genera below the clade);
               a genus alone in its family or order scores high.
  size_rank    0–3 from the entry's `spotlight` block (AI pass, scripts/spotlight_pass.py); before that, a genus
               whose size is in the top or bottom 2 % (5 %) of its group gets 3 (1.5).
  oddity       0–3 from the entry's `spotlight` block (AI pass).
  override     `boost` (interest 1) or `hide` (never shown) in the `spotlight` block.
"""
import json, math, pathlib, sys
import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
CFG = ROOT / "data/spotlight.yaml"
FAME = ROOT / "data/raw/fame/fame.json"


def shown(g):
    """Same test as spotImg in index-search.js: a photo, or a life restoration that is not outdated."""
    im = g.get("images") or []
    return any(i["kind"] == "photo" for i in im) or any(i["kind"] == "life" and i.get("review") != "outdated" for i in im)


def percentiles(values):
    """name -> mid-rank percentile in [0, 1] (ties share a rank); empty input -> {}."""
    items = sorted(values.items(), key=lambda kv: kv[1])
    n, out, i = len(items), {}, 0
    while i < n:
        j = i
        while j + 1 < n and items[j + 1][1] == items[i][1]:
            j += 1
        p = ((i + j) / 2) / (n - 1) if n > 1 else 0.5
        for k in range(i, j + 1):
            out[items[k][0]] = p
        i = j + 1
    return out


def size_of(g):
    for k in ("ws", "len"):
        v = g.get(k)
        if isinstance(v, list) and v and v[-1]:
            return v[-1]
    return None


def scores(genera, tree, cfg=None, fame=None):
    """genera: site records with name, vol, clade, images, ws/len and `_spot` (the entry's spotlight block).
    tree: life.json rows [id, name, parent, status, note, kind, entry]. Returns (records, groups):
    records name -> dict(sp, sg, F, U, I, D, R, O), groups = list of group names (sg indexes it)."""
    cfg = cfg or yaml.safe_load(CFG.read_text())
    if fame is None:
        fame = json.loads(FAME.read_text())["genera"] if FAME.exists() else {}
    pool = [g for g in genera if shown(g) and (g.get("_spot") or {}).get("override") != "hide"]
    grp = {g["name"]: cfg["groups"].get(g["vol"], g["vol"]) for g in pool}
    groups = sorted(set(grp.values()))
    gsize = {k: sum(1 for v in grp.values() if v == k) for k in groups}

    # phylogenetic distinctiveness over the atlas tree (backbone genera count too)
    up = {r[0]: r[2] for r in tree}
    below = {}
    for r in tree:
        if r[5] == "g":
            k, seen = r[2], 0
            while k and seen < 200:
                below[k] = below.get(k, 0) + 1
                k, seen = up.get(k), seen + 1

    def ed(name):
        s, k = 0.0, up.get(name)
        for _ in range(cfg["ed_levels"]):
            if not k:
                break
            s += 1 / below.get(k, 1)
            k = up.get(k)
        return s

    D = percentiles({g["name"]: ed(g["name"]) for g in pool})
    fv = percentiles({g["name"]: math.log1p((fame.get(g["name"]) or {}).get("views60") or 0) for g in pool})
    fl = percentiles({g["name"]: (fame.get(g["name"]) or {}).get("sitelinks") or 0 for g in pool})
    known = {g["name"] for g in pool if g["name"] in fame}

    # size extremes within the group, used until the AI pass has given a size_rank
    auto_r = {}
    for k in groups:
        sz = {g["name"]: math.log(size_of(g)) for g in pool if grp[g["name"]] == k and size_of(g)}
        if len(sz) >= 20:
            for n, p in percentiles(sz).items():
                auto_r[n] = 3 if (p >= 0.98 or p <= 0.02) else 1.5 if (p >= 0.95 or p <= 0.05) else 0

    wf, ws = cfg["fame"], cfg["singularity"]
    raw = {}
    for g in pool:
        n, sp = g["name"], g.get("_spot") or {}
        F = (wf["views"] * fv[n] + wf["sitelinks"] * fl[n]) / sum(wf.values()) if n in known else 0.0
        R = (sp["size_rank"] if sp.get("size_rank") is not None else auto_r.get(n, 0)) / 3
        O = (sp.get("oddity") or 0) / 3
        U = (ws["distinct"] * D[n] + ws["size"] * R + ws["oddity"] * O) / sum(ws.values())
        I = 1.0 if sp.get("override") == "boost" else 1 - (1 - F) * (1 - U)
        star = 1 + cfg.get("star", 0) * F ** cfg.get("star_power", 30)  # only the best-known few per cent
        w = (cfg["floor"] + I * I) * star * max(gsize[grp[n]], cfg.get("min_group", 1)) ** -cfg["damping"]
        raw[n] = dict(w=w, F=round(F, 3), U=round(U, 3), I=round(I, 3), D=round(D[n], 3), R=round(R, 3), O=round(O, 3))
    top = max((r["w"] for r in raw.values()), default=1)
    for n, r in raw.items():
        r["sp"] = max(1, round(1000 * r.pop("w") / top))
        r["sg"] = groups.index(grp[n])
    return raw, groups


def main():
    sys.path.insert(0, str(ROOT / "scripts"))
    data = json.loads((ROOT / "site/data.json").read_text())
    groups = data.get("spot_groups") or []
    recs = [g for g in data["genera"] if g.get("sp")]
    if not recs:
        sys.exit("site/data.json has no spotlight weights: run scripts/build.py first")
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    tot = sum(g["sp"] for g in recs)
    share = {}
    for g in recs:
        share[groups[g["sg"]]] = share.get(groups[g["sg"]], 0) + g["sp"]
    print(f"{len(recs)} genera can be shown; share of the draw per group (uniform share in brackets):")
    cnt = {}
    for g in recs:
        cnt[groups[g["sg"]]] = cnt.get(groups[g["sg"]], 0) + 1
    for k, v in sorted(share.items(), key=lambda kv: -kv[1]):
        print(f"  {k:28s}{100 * v / tot:5.1f} %   ({100 * cnt[k] / len(recs):4.1f} %)")
    print(f"\nlargest weights:")
    for g in sorted(recs, key=lambda g: -g["sp"])[:N]:
        print(f"  {g['sp']:5d}  {g['name']:24s}{groups[g['sg']]}")


if __name__ == "__main__":
    main()

"""AI pass for the Genus spotlight (owner, 2026-12-09): oddity, size record and missing sizes of the genus entries.

    python3 scripts/spotlight_pass.py todo [--vol V] [--limit N] [--out cards.jsonl]
        compact cards of the genera without a `spotlight` block: summary, biology, current size and the sentences of the
        cited Wikipedia revision (data/raw/<vol>/wiki.json, wiki_only.json) that talk about size or oddity
    python3 scripts/spotlight_pass.py apply results.json
        writes the judgements into the entries (then run fmt.py and build.py)
    python3 scripts/spotlight_pass.py check
        size_rank against the sizes in the entries: lists ranks that the numbers contradict (warnings, nothing blocks)
    python3 scripts/spotlight_pass.py stats
        how many entries have been scored, per volume

results.json: a list of
    {"name": "Deinocheirus", "oddity": 3, "oddity_why": "...", "size_rank": 2, "size_rank_why": "...",
     "size": {"length_m": [11, 11], "mass_kg": [6000, 6400], "note": "..."}}      # size optional
Scales (0–3):
  oddity     0 ordinary for its group · 1 one notable trait · 2 body plan unusual for its clade · 3 iconic strangeness
  size_rank  0 ordinary · 1 large or small for its family · 2 extreme in its order or group · 3 a recognised record
             ("largest / smallest known …" in the sources)
Size values follow CLAUDE.md M4 and the golden rules: only numbers printed in the cited sources (the card's Wikipedia
sentences), adult estimates, range [min, max]; `note` says where they come from. `apply` writes a size only when the
entry's measure is still null and the entry cites an English Wikipedia revision; otherwise the size is ignored.
"""
import json, math, pathlib, re, sys
import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from fmt import dumps  # noqa: E402

SIZE_WORDS = re.compile(r"\b(\d[\d.,]*\s?(m|cm|mm|km|kg|g|t|tonnes?|metres?|meters?|centimetres?|feet|ft|inches|in|lb|pounds)\b"
                        r"|length|long|wingspan|weigh|mass|largest|smallest|biggest|tallest|heaviest|giant|tiny)", re.I)
ODD_WORDS = re.compile(r"\b(unusual|unique|bizarre|peculiar|strange|odd|distinctive|unlike|only known|enigmatic|remarkable)\b", re.I)


def entries():
    for p in sorted(ROOT.glob("entries/*/genera/*.yaml")):
        yield p, yaml.safe_load(p.read_text())


def measure_of(vol):
    v = yaml.safe_load((ROOT / "entries" / vol / "_volume.yaml").read_text())
    return {"wingspan": "wingspan_m", "length": "length_m"}[v.get("size_measure", "wingspan")]


_wiki = {}


def wiki_text(vol, name):
    if vol not in _wiki:
        pages = {}
        for f in ("wiki.json", "wiki_only.json"):
            p = ROOT / "data/raw" / vol / f
            if p.exists():
                d = json.loads(p.read_text())
                pages.update(d.get("pages") or {k: v for k, v in d.items() if isinstance(v, dict)})
        _wiki[vol] = pages
    pg = _wiki[vol].get(name) or {}
    return pg.get("text") or ""


def sentences(text, rx, limit):
    out = []
    for s in re.split(r"(?<=[.!?])\s+", text):
        s = s.strip()
        if 20 < len(s) < 400 and rx.search(s) and s not in out:
            out.append(s)
            if sum(map(len, out)) > limit:
                break
    return out


def card(p, e):
    vol = p.parts[-3]
    key = measure_of(vol)
    t = wiki_text(vol, e["name"])
    sz = e.get("size") or {}
    return dict(name=e["name"], vol=vol, parent=e["parent"], extant=bool(e.get("extant")), summary=e["summary"],
                biology=(e.get("biology") or "")[:300], size={key: sz.get(key), "mass_kg": sz.get("mass_kg")},
                wiki_size=sentences(t, SIZE_WORDS, 700), wiki_odd=sentences(t, ODD_WORDS, 300))


def todo(args):
    vol = args[args.index("--vol") + 1] if "--vol" in args else None
    limit = int(args[args.index("--limit") + 1]) if "--limit" in args else 10 ** 9
    out = args[args.index("--out") + 1] if "--out" in args else None
    lines = []
    for p, e in entries():
        if vol and p.parts[-3] != vol:
            continue
        if e.get("spotlight") and e["spotlight"].get("oddity") is not None and e["spotlight"].get("size_rank") is not None:
            continue
        lines.append(json.dumps(card(p, e), ensure_ascii=False))
        if len(lines) >= limit:
            break
    text = "\n".join(lines) + ("\n" if lines else "")
    if out:
        pathlib.Path(out).write_text(text)
        print(f"{len(lines)} cards → {out}")
    else:
        sys.stdout.write(text)


def rng_ok(v, top):
    return isinstance(v, list) and len(v) == 2 and all(isinstance(x, (int, float)) for x in v) and 0 < v[0] <= v[1] < top


def apply(path):
    res = {r["name"]: r for r in json.loads(pathlib.Path(path).read_text())}
    done = sizes = 0
    for p, e in entries():
        r = res.get(e["name"])
        if not r:
            continue
        sp = dict(e.get("spotlight") or {})
        for k in ("oddity", "size_rank"):
            if r.get(k) in (0, 1, 2, 3):
                sp[k] = r[k]
                sp[k + "_why"] = (r.get(k + "_why") or "").strip()
        new = {}
        for k, v in e.items():
            if k != "spotlight":
                new[k] = v
            if k == "size":
                new["spotlight"] = sp
        s, key = r.get("size") or {}, measure_of(p.parts[-3])
        cites_wiki = any(x.get("kind") == "encyclopedia" and "wikipedia.org" in (x.get("url") or "") for x in e["sources"])
        if s and cites_wiki and new["size"].get(key) is None and rng_ok(s.get(key), 25 if key == "wingspan_m" else 60):
            new["size"][key] = s[key]
            if rng_ok(s.get("mass_kg"), 150000) and new["size"].get("mass_kg") is None:
                new["size"]["mass_kg"] = s["mass_kg"]
            note = (s.get("note") or "").strip() or "Adult estimates given in the cited English Wikipedia revision."
            new["size"]["note"] = note
            sizes += 1
        p.write_text(dumps(new))
        done += 1
    print(f"applied: {done} entries, {sizes} sizes filled ({len(res) - done} names not found)")


def check():
    sys.path.insert(0, str(ROOT / "scripts"))
    import spotlight
    cfg = yaml.safe_load(spotlight.CFG.read_text())
    rows = []
    for p, e in entries():
        vol = p.parts[-3]
        v = (e.get("size") or {}).get(measure_of(vol))
        if isinstance(v, list) and v[-1]:
            rows.append((e["name"], cfg["groups"].get(vol, vol), math.log(v[-1]), (e.get("spotlight") or {}).get("size_rank")))
    bad = 0
    for g in sorted({r[1] for r in rows}):
        rr = [r for r in rows if r[1] == g]
        if len(rr) < 20:
            continue
        pct = spotlight.percentiles({r[0]: r[2] for r in rr})
        for n, _, _, rank in rr:
            x = pct[n]
            if rank == 3 and 0.1 < x < 0.9:
                print(f"  {n} ({g}): size_rank 3 but size percentile {x:.2f}"); bad += 1
            elif rank == 0 and (x >= 0.98 or x <= 0.02):
                print(f"  {n} ({g}): size_rank 0 but size percentile {x:.2f}"); bad += 1
    print(f"{bad} warning(s)")


def stats():
    tot, by = 0, {}
    for p, e in entries():
        v = p.parts[-3]
        s = e.get("spotlight") or {}
        a = by.setdefault(v, [0, 0])
        a[0] += 1
        a[1] += s.get("oddity") is not None and s.get("size_rank") is not None
    for v, (n, d) in sorted(by.items()):
        print(f"  {v:22s}{d:5d} / {n}")
    print(f"total {sum(d for _, d in by.values())} / {sum(n for n, _ in by.values())}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    {"todo": lambda: todo(a[1:]), "apply": lambda: apply(a[1]), "check": check, "stats": stats}[a[0]]()

"""Genera left for later in volumes that write only a selection of them (owner, 2026-12-30/31; CLAUDE.md §4.11).

    python3 scripts/deferred.py                              # every selective volume: selected, deferred, families
    python3 scripts/deferred.py scope                        # the policy: which invertebrate groups are selective (data/census/scope.yaml)
    python3 scripts/deferred.py <vol> review                 # safety net: well-known genera and whole families still left out
    python3 scripts/deferred.py <vol> list [--family F]      # the deferred genera, by order and family
    python3 scripts/deferred.py <vol> pick                   # the atlas.yml request that collects what the volume writes
    python3 scripts/deferred.py <vol> complete [--family F[,G]] [--cap 400]   # the requests that fill the rest

A volume is selective when data/census/selected/<vol>.yaml exists:
    scope: {living: selected, extinct: all, complete: [Mantodea]}    # all | selected; orders or families written whole
    genera:
      Hymenopus: {why: appearance, note: Orchid mantis; petal-like legs.}
why = appearance | ecology | famous | representative (the genus that stands for its family) | passed (seen in `review` and left
out on purpose; the note says why; it stays deferred).
Every other valid genus is DEFERRED, not rejected. The deferred names are never copied to a list by hand: they are the valid
genera of data/raw/<vol>/census.json that the scope does not write whole, without an entry; writing one takes it off.
registry.py keeps them out of NEXT and counts them, coverage.py reports them apart from the gaps. To write a whole group
later: `complete`, then the usual drafting; to write everything, set the scope to `all` and they return to NEXT.
"""
import collections, json, pathlib, sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
WHY = ("appearance", "ecology", "famous", "representative", "passed")
NOFAM = ("", "NO_FAMILY_SPECIFIED")
FAMOUS = dict(sitelinks=8, views60=1500)  # `review` asks about a genus that reaches either (Wikipedia language editions, page views)


def read_yaml(p):
    return (yaml.safe_load(p.read_text()) or {}) if p.exists() else {}


def config(vol, root=None):
    return read_yaml((root or ROOT) / "data/census/selected" / f"{vol}.yaml")


def selective(root=None):
    return sorted(p.stem for p in ((root or ROOT) / "data/census/selected").glob("*.yaml"))


def census(vol, root=None):
    p = (root or ROOT) / "data/raw" / vol / "census.json"
    return json.loads(p.read_text()) if p.exists() else {}


def selected(vol, root=None):
    """The genera chosen (names marked `passed` are not)."""
    return {g for g, x in (config(vol, root).get("genera") or {}).items() if (x or {}).get("why") != "passed"}


def is_selective(x, scope):
    """Does the scope write only a selection of the group this census record belongs to?"""
    if {x.get("family"), x.get("order")} & set(scope.get("complete") or []):
        return False
    return scope.get("living" if x.get("extant") else "extinct", "all") == "selected"


def out_of_reach(root=None):
    """Names that are not deferred: with an entry anywhere, excluded, or left out on purpose."""
    root = root or ROOT
    have = {p.stem for p in (root / "entries").glob("*/genera/*.yaml")}
    for p in (root / "entries").glob("*/excluded.yaml"):
        have |= {x["name"] for x in yaml.safe_load(p.read_text()) or []}
    nw = root / "data/census/not_written.yaml"
    return have | ({x["name"] for x in yaml.safe_load(nw.read_text()) or []} if nw.exists() else set())


def deferred(vol, out=None, root=None):
    """{genus: census record} of the valid genera neither written whole by the scope, nor selected, nor with an entry."""
    out = out_of_reach(root) if out is None else out
    sel, scope = selected(vol, root), config(vol, root).get("scope") or {}
    return {n: x for n, x in census(vol, root).get("valid", {}).items() if is_selective(x, scope) and n not in out and n not in sel}


def all_deferred(root=None, out=None):
    """{genus: volume} over every selective volume."""
    vols = selective(root)
    if not vols:
        return {}
    out = out_of_reach(root) if out is None else out
    return {n: v for v in vols for n in deferred(v, out, root)}


def family(x):
    return "(family not given)" if x.get("family") in NOFAM or not x.get("family") else x["family"]


def review(vol, out=None, root=None):
    """The safety net -> (well-known genera left out without a decision, families with no genus at all in the atlas)."""
    root = root or ROOT
    out = out_of_reach(root) if out is None else out
    d = deferred(vol, out, root)
    seen = set(config(vol, root).get("genera") or {})
    p = root / "data/raw" / vol / "fame.json"
    fame = json.loads(p.read_text())["genera"] if p.exists() else {}
    known = {n: fame[n] for n in d if n in fame and n not in seen and any(fame[n].get(k, 0) >= v for k, v in FAMOUS.items())}
    written = {family(x) for n, x in census(vol, root).get("valid", {}).items() if n not in d}
    return known, sorted({family(x) for x in d.values()} - written - {"(family not given)"})


def problems(vol, entries, root=None):
    """-> (errors, to-dos) for validate.py. `entries` = genera of the volume that have an entry."""
    c, conf = census(vol, root), config(vol, root)
    scope, genera = conf.get("scope") or {}, conf.get("genera") or {}
    err = [] if c else [f"data/raw/{vol}/census.json is missing: the deferred genera cannot be listed"]
    if not {scope.get("living", "all"), scope.get("extinct", "all")} <= {"all", "selected"}:
        err.append("scope: living and extinct must be all or selected")
    err += [f"{g}: 'why' must be one of {', '.join(WHY)}" for g, x in genera.items() if (x or {}).get("why") not in WHY]
    err += [f"{g}: 'note' is empty (what makes it worth an entry, or why it was passed over)" for g, x in genera.items()
            if not (x or {}).get("note")]
    valid, sel = c.get("valid", {}), selected(vol, root)
    err += [f"{g}: has an entry but no reason in data/census/selected/{vol}.yaml" for g in sorted(entries)
            if g in valid and is_selective(valid[g], scope) and g not in sel]
    todo = []
    if c:
        if not ((root or ROOT) / "data/raw" / vol / "fame.json").exists():
            todo.append(f"data/raw/{vol}/fame.json is missing: run the census with \"fame\": true so that no famous genus is overlooked")
        known, fams = review(vol, root=root)
        todo += [f"{g}: well-known genus left out without a decision (select it, or mark it passed)" for g in sorted(known)]
        todo += [f"{f}: no genus stands for this family" for f in fams]
    return err, todo


def request(vol, names, root=None, merge=True):
    c = census(vol, root)
    r = dict(volume=vol, clade=",".join(c.get("clades", [])), exclude=",".join(c.get("exclude", [])), pbdb=c.get("pbdb_base", ""),
             living=",".join(c.get("col_bases", [])), genera=",".join(sorted(names)), run=1)
    if merge:
        r["merge"] = True
    return {k: v for k, v in r.items() if v != ""}


def complete(vol, families=(), cap=400, root=None):
    """Requests of at most `cap` genera for the deferred genera; a family is cut only when it is larger than `cap`."""
    fam = collections.defaultdict(list)
    for n, x in deferred(vol, root=root).items():
        if not families or family(x) in families:
            fam[(x.get("order") or "", family(x))].append(n)
    out, cur = [], []
    for _, names in sorted(fam.items()):
        names = sorted(names)
        if cur and len(cur) + len(names) > cap:
            out.append(cur)
            cur = []
        while len(names) > cap:
            out.append(names[:cap])
            names = names[cap:]
        cur = cur + names
    return [request(vol, x, root) for x in out + ([cur] if cur else [])]


def main(a):
    opt = lambda k, d="": a[a.index(k) + 1] if k in a else d
    fams = [x.strip() for x in opt("--family").split(",") if x.strip()]
    if not a:
        for v in selective():
            d = deferred(v)
            print(f"{v}: {len(selected(v))} genera selected, {len(d)} deferred in {len({family(x) for x in d.values()})} families")
        if not selective():
            print("no selective volume yet (data/census/selected/ is empty)")
        return
    if a[0] == "scope":
        for g in read_yaml(ROOT / "data/census/scope.yaml")["groups"]:
            print(f"{g['name']}: living {g['living']} ({g['living_genera']}), extinct {g['extinct']} ({g['extinct_genera']}+)"
                  + (f"; whole: {', '.join(g['complete'])}" if g.get("complete") else ""))
        return
    vol, cmd = a[0], a[1] if len(a) > 1 else "list"
    if not census(vol):
        raise SystemExit(f"data/raw/{vol}/census.json is missing: run atlas.yml with \"stop\": \"census\", \"fame\": true first")
    if cmd in ("pick", "complete", "review", "list") and not config(vol).get("scope"):
        raise SystemExit(f"data/census/selected/{vol}.yaml needs a scope (see data/census/scope.yaml)")
    if cmd == "review":
        known, none = review(vol)
        print(f"Well-known genera left out without a decision ({len(known)}), most language editions first:")
        for n, f in sorted(known.items(), key=lambda t: (-t[1].get("sitelinks", 0), -t[1].get("views60", 0))):
            print(f"  {n}: {f.get('sitelinks', 0)} editions, {f.get('views60', 0)} views ({f.get('title')})")
        print(f"Families with no genus in the atlas ({len(none)}): {', '.join(none)}")
    elif cmd == "list":
        by = collections.defaultdict(list)
        for n, x in deferred(vol).items():
            if not fams or family(x) in fams:
                by[(x.get("order") or "", family(x))].append(n)
        for (o, f), names in sorted(by.items()):
            print(f"{o} / {f} ({len(names)}): {', '.join(sorted(names))}")
    elif cmd == "pick":
        scope = config(vol)["scope"]
        names = [n for n, x in census(vol)["valid"].items() if not is_selective(x, scope) or n in selected(vol)]
        print(json.dumps(request(vol, names, merge=False), ensure_ascii=False, indent=1))
    elif cmd == "complete":
        for r in complete(vol, fams, int(opt("--cap", "400"))):
            print(json.dumps(r, ensure_ascii=False))
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])

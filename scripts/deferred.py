"""Living genera left for later in volumes that write only a selection of them (owner, 2026-12-30).

    python3 scripts/deferred.py                              # every such volume: written, deferred, families
    python3 scripts/deferred.py <vol> list [--family F]      # the deferred genera, by order and family
    python3 scripts/deferred.py <vol> pick                   # the atlas.yml request that collects the selection
    python3 scripts/deferred.py <vol> complete [--family F[,G]] [--cap 400]   # the requests that fill the rest

A volume with `living_genera: selected` in its _volume.yaml (hyperdiverse groups such as the insects) writes every valid
extinct genus, but of the living ones only those listed, with the reason, in data/census/selected/<vol>.yaml:
    Hymenopus: {why: appearance, note: Orchid mantis; petal-like legs.}
why = representative (the one genus that stands for its family) | appearance | ecology.
The other valid living genera are DEFERRED, not rejected. They are never copied to a list by hand: they are the valid living
genera of data/raw/<vol>/census.json without an entry, so writing one takes it off. registry.py keeps them out of NEXT and
counts them, coverage.py reports them apart from the gaps. To write a whole group later: `complete`, then the usual
drafting; to write everything, remove `living_genera` from _volume.yaml and all of them return to NEXT.
"""
import collections, json, pathlib, sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
WHY = ("representative", "appearance", "ecology")
NOFAM = ("", "NO_FAMILY_SPECIFIED")


def selective(root=None):
    """Names of the volumes with `living_genera: selected`."""
    out = []
    for p in sorted(((root or ROOT) / "entries").glob("*/_volume.yaml")):
        if (yaml.safe_load(p.read_text()) or {}).get("living_genera", "all") == "selected":
            out.append(p.parent.name)
    return out


def census(vol, root=None):
    p = (root or ROOT) / "data/raw" / vol / "census.json"
    return json.loads(p.read_text()) if p.exists() else {}


def selected(vol, root=None):
    p = (root or ROOT) / "data/census/selected" / f"{vol}.yaml"
    return (yaml.safe_load(p.read_text()) or {}) if p.exists() else {}


def problems(vol, living_entries, root=None):
    """Messages for validate.py (V2): the census is there and every living genus written has its reason."""
    out = [] if census(vol, root) else [f"data/raw/{vol}/census.json is missing: the deferred genera cannot be listed"]
    sel = selected(vol, root)
    out += [f"{g}: 'why' must be one of {', '.join(WHY)}" for g, x in sel.items() if (x or {}).get("why") not in WHY]
    return out + [f"{g}: living genus with an entry but no reason in data/census/selected/{vol}.yaml"
                  for g in sorted(living_entries) if g not in sel]


def out_of_reach(root=None):
    """Names that are not deferred: with an entry anywhere, excluded, or left out on purpose."""
    root = root or ROOT
    have = {p.stem for p in (root / "entries").glob("*/genera/*.yaml")}
    for p in (root / "entries").glob("*/excluded.yaml"):
        have |= {x["name"] for x in yaml.safe_load(p.read_text()) or []}
    nw = root / "data/census/not_written.yaml"
    return have | ({x["name"] for x in yaml.safe_load(nw.read_text()) or []} if nw.exists() else set())


def deferred(vol, out=None, root=None):
    """{genus: census record} of the valid living genera not selected and without an entry."""
    out = out_of_reach(root) if out is None else out
    sel = selected(vol, root)
    return {n: x for n, x in census(vol, root).get("valid", {}).items() if x.get("extant") and n not in out and n not in sel}


def all_deferred(root=None, out=None):
    """{genus: volume} over every selective volume."""
    vols = selective(root)
    if not vols:
        return {}
    out = out_of_reach(root) if out is None else out
    return {n: v for v in vols for n in deferred(v, out, root)}


def family(x):
    return "(family not given)" if x.get("family") in NOFAM or not x.get("family") else x["family"]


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
        vols = selective()
        for v in vols:
            d = deferred(v)
            print(f"{v}: {len(selected(v))} living genera selected, {len(d)} deferred in {len({family(x) for x in d.values()})} families")
        if not vols:
            print("no volume has `living_genera: selected`")
        return
    vol, cmd = a[0], a[1] if len(a) > 1 else "list"
    if not census(vol):
        raise SystemExit(f"data/raw/{vol}/census.json is missing: run atlas.yml with \"stop\": \"census\" first")
    if cmd == "list":
        by = collections.defaultdict(list)
        for n, x in deferred(vol).items():
            if not fams or family(x) in fams:
                by[(x.get("order") or "", family(x))].append(n)
        for (o, f), names in sorted(by.items()):
            print(f"{o} / {f} ({len(names)}): {', '.join(sorted(names))}")
    elif cmd == "pick":  # every valid extinct genus and the selected living ones
        names = [n for n, x in census(vol)["valid"].items() if not x.get("extant") or n in selected(vol)]
        print(json.dumps(request(vol, names, merge=False), ensure_ascii=False, indent=1))
    elif cmd == "complete":
        for r in complete(vol, fams, int(opt("--cap", "400"))):
            print(json.dumps(r, ensure_ascii=False))
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])

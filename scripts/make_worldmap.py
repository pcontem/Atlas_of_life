#!/usr/bin/env python3
"""Country outlines for the present-day distribution map (genus pages) -> site/world.json.

    npm pack world-atlas && tar xzf world-atlas-*.tgz        # Natural Earth 1:50m countries as TopoJSON (public domain;
    pip install pycountry                                     #   world-atlas is ISC-licensed, Mike Bostock)
    python3 scripts/make_worldmap.py package/countries-50m.json

Writes a GeoJSON FeatureCollection (coordinates rounded to 1 decimal) whose features carry the ISO 3166 alpha-2 code in
`properties.c`; the site draws it with d3.geoEqualEarth, like Biota. Run only when the outlines should change.
"""
import json, pathlib, sys
import pycountry

OUT = pathlib.Path(__file__).resolve().parents[1] / "site/world.json"
BY_NAME = {"Kosovo": "XK", "N. Cyprus": None, "Somaliland": None}  # no ISO numeric code in the source


def arcs_of(t):
    sx, sy = t["transform"]["scale"]; tx, ty = t["transform"]["translate"]
    out = []
    for a in t["arcs"]:
        x = y = 0; pts = []
        for dx, dy in a:
            x += dx; y += dy
            pts.append([round(x * sx + tx, 1), round(y * sy + ty, 1)])
        out.append(pts)
    return out


def ring(arcs, idx):
    pts = []
    for i in idx:
        seg = arcs[i] if i >= 0 else arcs[~i][::-1]
        pts.extend(seg if not pts else seg[1:])
    return pts


def clean(r):
    """Drop repeated points left by the rounding; a ring that collapses (fewer than 4 points or under 0.01 deg2) is dropped,
    because d3 reads a degenerate ring as the whole sphere."""
    q = [r[0]]
    for pt in r[1:]:
        if pt != q[-1]:
            q.append(pt)
    if len(q) < 4 or q[0] != q[-1]:
        return None
    area = abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(q, q[1:]))) / 2
    return q if area >= 0.01 else None


def main(src):
    t = json.load(open(src)); arcs = arcs_of(t)
    num = {c.numeric: c.alpha_2 for c in pycountry.countries}
    feats, miss = [], []
    for g in t["objects"]["countries"]["geometries"]:
        c = num.get(g.get("id")) or BY_NAME.get(g["properties"]["name"])
        if not c:
            miss.append(g["properties"]["name"]); continue
        polys = [g["arcs"]] if g["type"] == "Polygon" else g["arcs"]
        coords = []
        for p in polys:
            rs = [clean(ring(arcs, r)) for r in p]
            if rs[0]:  # a polygon whose outer ring collapsed is dropped with its holes
                coords.append([r for r in rs if r])
        if not coords:  # too small to draw as an outline: keep its position as a point (the site marks it with a ring)
            pts = [pt for p in polys for r in p for pt in ring(arcs, r)]
            feats.append(dict(type="Feature", properties=dict(c=c), geometry=dict(
                type="Point", coordinates=[round(sum(x[0] for x in pts) / len(pts), 1), round(sum(x[1] for x in pts) / len(pts), 1)])))
            continue
        feats.append(dict(type="Feature", properties=dict(c=c),
                          geometry=dict(type="MultiPolygon", coordinates=coords)))
    OUT.write_text(json.dumps(dict(type="FeatureCollection", features=feats), separators=(",", ":")))
    print(f"{len(feats)} countries, {OUT.stat().st_size // 1024} KB; without a code: {miss}")


if __name__ == "__main__":
    main(sys.argv[1])

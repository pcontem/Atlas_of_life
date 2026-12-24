"""Pictures of the group pages (entries/pages/<node>.yaml): fills and downloads what the pages reference but the
media store lacks.

For the hero and every group card whose image has no `local` file yet:
  1. no `file` given -> the lead picture of the English Wikipedia article named in `wiki` (the page's own `wiki` for
     the hero), as the PageImages API gives it (free images only);
  2. Wikimedia Commons imageinfo -> page, url, artist, license, license_url, width, height; a licence outside the
     atlas rules (CC0, public domain, CC BY, CC BY-SA) is refused and reported, the card keeps no picture;
  3. download -> site/img/pages/<node>/<slug>.webp (max 960 px), `local` written into the entry.
A missing caption is filled from the Commons description and gets a curation note to rewrite it after a visual check.
The start page's hero (entries/home.yaml) fills the whole width of the screen, so it is kept in high definition (owner,
2026-12-21): when its file is narrower than HERO_MIN px it is downloaded again from Commons at up to HERO_MAX px
(img/home/<name>-hd.webp) and `local` is pointed to it.
Needs web access: runs in GitHub Actions (media-fetch.yml), after `scripts/media.py pull`.
"""
import html
import io
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from blocklist import blocked  # noqa: E402
SITE = ROOT / "site"
WP = "https://en.wikipedia.org/w/api.php"
COMMONS = "https://commons.wikimedia.org/w/api.php"
UA = {"User-Agent": "AtlasOfLife/1.0 (https://github.com/pcontem/Atlas_of_life; group page pictures)"}
LICENSE_OK = re.compile(r"^(CC0|Public domain|CC BY(-SA)? \d\.\d( [A-Za-z]{2,3})?)$")


def get(url, raw=False):
    for k in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
                b = r.read()
                return b if raw else json.loads(b)
        except Exception as e:
            if k == 3:
                print(f"  ! {url[:160]}: {e}")
                return None
            time.sleep(5 * (k + 1))


def api(base, **p):
    p.update(format="json", formatversion=2)
    time.sleep(0.3)
    return get(base + "?" + urllib.parse.urlencode(p)) or {}


def strip(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s or ""))).strip()


def lead_image(title):
    q = api(WP, action="query", prop="pageimages", piprop="name", pilicense="free", redirects=1, titles=title).get("query", {})
    for p in q.get("pages", []):
        if p.get("pageimage"):
            return p["pageimage"].replace("_", " ")
    return None


def licence(md):
    s = strip(md.get("LicenseShortName", {}).get("value", ""))
    s = re.sub(r"^Public Domain$|^PD.*$|^Public domain.*$", "Public domain", s, flags=re.I)
    s = re.sub(r"^CC0.*$", "CC0", s)
    s = re.sub(r"^CC[- ]BY[- ]SA[- ]?(\d\.\d)", r"CC BY-SA \1", s)
    s = re.sub(r"^CC[- ]BY[- ]?(\d\.\d)", r"CC BY \1", s)
    return s


def info(file):
    q = api(COMMONS, action="query", prop="imageinfo", iiprop="url|size|extmetadata", iiurlwidth=960,
            titles="File:" + file).get("query", {})
    for p in q.get("pages", []):
        ii = (p.get("imageinfo") or [None])[0]
        if ii:
            md = ii.get("extmetadata", {})
            return dict(file=file, page=ii.get("descriptionurl"), url=ii.get("thumburl") or ii.get("url"), orig=ii.get("url"),
                        artist=strip(md.get("Artist", {}).get("value", ""))[:200] or "Unknown (Commons names no author)",
                        license=licence(md), license_url=strip(md.get("LicenseUrl", {}).get("value", "")),
                        width=ii.get("width"), height=ii.get("height"),
                        _desc=strip(md.get("ImageDescription", {}).get("value", ""))[:200])
    return None


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:50] or "img"


def fill(node, im, title, name, notes):
    from PIL import Image
    if im.get("local") and (SITE / im["local"]).exists():
        return im, False
    file = im.get("file") or (title and lead_image(title))
    if not file:
        notes.append(f"PICTURE: no free lead picture in the Wikipedia article '{title}'; choose one by hand")
        print(f"{node}/{name}: no picture for '{title}'")
        return im, False
    meta = info(file)
    if not meta:
        print(f"{node}/{name}: Commons has no '{file}'")
        return im, False
    if not LICENSE_OK.match(meta["license"]):
        notes.append(f"PICTURE: '{file}' refused, licence '{meta['license']}'; choose another")
        print(f"{node}/{name}: licence refused '{meta['license']}' ({file})")
        return im, False
    if blocked(meta):
        notes.append(f"PICTURE: '{file}' refused, by an artist not used in the atlas (I8); choose another")
        print(f"{node}/{name}: refused, work by {blocked(meta)} ({file})")
        return im, False
    b = get(meta["url"], raw=True)
    if not b:
        return im, False
    try:
        pic = Image.open(io.BytesIO(b))
        pic = pic.convert("RGBA" if pic.mode in ("RGBA", "LA", "P") else "RGB")
    except Exception as ex:
        print(f"{node}/{name}: not a readable image ({ex.__class__.__name__})")
        return im, False
    pic.thumbnail((960, 960))
    rel = f"img/pages/{node}/{slug(name)}.webp"
    (SITE / rel).parent.mkdir(parents=True, exist_ok=True)
    pic.save(SITE / rel, "WEBP", quality=82)
    desc = meta.pop("_desc")
    meta.pop("orig", None)
    out = {**meta, "caption": im.get("caption") or desc or file.rsplit(".", 1)[0], "local": rel}
    if not im.get("caption"):
        notes.append(f"CAPTION: rewrite the caption of '{name}' after looking at the picture ({file})")
    return out, True


HERO_MAX, HERO_MIN = 2560, 1800


def home_hero():
    """The start page's hero in high definition (see the module notes)."""
    from PIL import Image
    p = ROOT / "entries/home.yaml"
    e = yaml.safe_load(p.read_text())
    h = e.get("hero") or {}
    loc = h.get("local")
    if not h.get("file"):
        return
    if loc and (SITE / loc).exists():
        with Image.open(SITE / loc) as cur:
            if max(cur.size) >= HERO_MIN:
                return
    meta = info(h["file"])
    if not meta or blocked(meta) or not LICENSE_OK.match(meta["license"]):
        print(f"home hero: no usable Commons record for '{h['file']}'")
        return
    url = meta.get("orig") or meta["url"]
    b = get(url, raw=True)
    if not b:
        print("home hero: download failed")
        return
    pic = Image.open(io.BytesIO(b)).convert("RGB")
    pic.thumbnail((HERO_MAX, HERO_MAX), Image.LANCZOS)
    stem = Path(loc).stem if loc else slug(h["file"].rsplit(".", 1)[0])
    rel = f"img/home/{stem.removesuffix('-hd')}-hd.webp"
    (SITE / rel).parent.mkdir(parents=True, exist_ok=True)
    pic.save(SITE / rel, "WEBP", quality=86, method=6)
    if loc and loc != rel and (SITE / loc).exists():
        (SITE / loc).unlink()
        t = SITE / ("img/thumb/" + loc[4:])
        if t.exists():
            t.unlink()
    h["local"] = rel
    p.write_text(yaml.safe_dump(e, allow_unicode=True, sort_keys=False, width=120))
    print(f"home hero: {rel} ({pic.size[0]}x{pic.size[1]})")


def main(only=None):
    if not only:
        home_hero()
    done = 0
    for p in sorted((ROOT / "entries/pages").glob("*.yaml")):
        e = yaml.safe_load(p.read_text())
        if only and e["node"] not in only:
            continue
        notes = (e.setdefault("curation", {}).setdefault("notes", []))
        changed = False
        e["hero"], c = fill(e["node"], e.get("hero") or {}, (e.get("hero") or {}).get("wiki") or e.get("wiki"), "hero", notes)
        changed |= c
        for g in e.get("groups") or []:
            g["image"], c = fill(e["node"], g.get("image") or {}, g.get("wiki"), g["label"], notes)
            changed |= c
        e["curation"]["notes"] = list(dict.fromkeys(notes))
        if changed or notes:
            p.write_text(yaml.safe_dump(e, allow_unicode=True, sort_keys=False, width=120))
        done += changed
    print(f"page_media: {done} pages updated")


if __name__ == "__main__":
    main(set(sys.argv[1:]) or None)

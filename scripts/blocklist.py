"""Artists who are not used in the atlas (data/blocked_artists.yaml, rule I8).

    from blocklist import blocked
    blocked(record)      -> name of the blocked artist a picture record belongs to, or ""
    purged()             -> {path under site/: sha256} of the copies to drop from the media branch
"""
import functools, pathlib, re, unicodedata

import yaml

FILE = pathlib.Path(__file__).resolve().parents[1] / "data/blocked_artists.yaml"
# keys of an entry's image, external link or silhouette, of a harvested Commons / iNaturalist record and of a triage candidate
KEYS = ("artist", "Artist", "attribution", "Credit", "file", "title", "key", "page", "url", "caption", "ImageDescription", "_desc")


def norm(s):
    s = unicodedata.normalize("NFKD", re.sub(r"<[^>]+>|%[0-9A-Fa-f]{2}", " ", str(s or "")))
    return re.sub(r"[^a-z0-9]", "", "".join(c for c in s if not unicodedata.combining(c)).lower())


@functools.lru_cache
def _load():
    return yaml.safe_load(FILE.read_text()) or []


@functools.lru_cache
def _words():
    return [(norm(m), a["name"]) for a in _load() for m in a["match"]]


def blocked(record, *texts):
    """`record`: a picture's dict (may be None); `texts`: more strings to check, such as its file name."""
    for s in [str((record or {}).get(k) or "") for k in KEYS] + list(texts):
        n = norm(s) if s else ""
        for w, name in _words() if n else ():
            if w in n:
                return name
    return ""


def purged():
    return {p: h for a in _load() for p, h in (a.get("purge") or {}).items()}

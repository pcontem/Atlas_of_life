"""Offline test of scripts/blocklist.py: artists who asked to be left out are recognised, others are not (I8, 2026-12-25)."""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from blocklist import blocked, purged  # noqa: E402

YES = [dict(artist="Mario Lanzas"), dict(Artist='<a href="//x">MARIO  LANZAS</a>'), dict(artist="Mariolanzas"), dict(attribution="Mário Lanzas"),
       dict(artist="Unknown", file="OSTROMIA mario lanzas recomstruction.jpg"),
       dict(page="https://commons.wikimedia.org/wiki/File:Siamraptor_reconstruction_2019_(Mario_Lanzas).jpg"),
       dict(url="https://x.org/Siamraptor_%28Mario_Lanzas%29.jpg"), dict(ImageDescription="life restoration by Mario Lanzas")]
NO = [None, {}, dict(artist="Mariomassone"), dict(artist="Nobu Tamura"), dict(artist="Mario", file="Lanza.jpg")]
for r in YES:
    assert blocked(r) == "Mario Lanzas", r
for r in NO:
    assert blocked(r) == "", r
assert blocked({}, "File:X by Mario Lanzas.jpg") == "Mario Lanzas"
man = json.loads((ROOT / "media/manifest.json").read_text())
assert not [p for p, h in purged().items() if (man.get(p) or {}).get("sha256") == h], "a purged picture is back in the media manifest"
print("ok")

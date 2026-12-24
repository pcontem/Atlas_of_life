"""Offline test of scripts/blocklist.py: blocked artists are recognised, others are not (I8, 2026-12-25)."""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import blocklist  # noqa: E402
from blocklist import blocked, purged  # noqa: E402

blocklist._words = lambda: [("janedoe", "Jane Doe")]  # an invented name: the real list is not repeated here

YES = [dict(artist="Jane Doe"), dict(Artist='<a href="//x">JANE  DOE</a>'), dict(artist="Janedoe"), dict(attribution="Jáne Doe"),
       dict(artist="Unknown", file="OSTROMIA jane doe recomstruction.jpg"),
       dict(page="https://commons.wikimedia.org/wiki/File:Siamraptor_reconstruction_2019_(Jane_Doe).jpg"),
       dict(url="https://x.org/Siamraptor_%28Jane_Doe%29.jpg"), dict(ImageDescription="life restoration by Jane Doe")]
NO = [None, {}, dict(artist="Janet Doering"), dict(artist="Nobu Tamura"), dict(artist="Jane", file="Do.jpg")]
for r in YES:
    assert blocked(r) == "Jane Doe", r
for r in NO:
    assert blocked(r) == "", r
assert blocked({}, "File:X by Jane Doe.jpg") == "Jane Doe"
man = json.loads((ROOT / "media/manifest.json").read_text())
assert not [p for p, h in purged().items() if (man.get(p) or {}).get("sha256") == h], "a purged picture is back in the media manifest"
print("ok")

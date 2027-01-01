"""Offline tests: a Wikipedia article is cited only when it is about the genus. Run: python3 tests/test_wiki_fits.py"""
import pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
from draft_genera import wiki_fits as F  # noqa: E402

W = lambda **k: dict(dict(title="X", text="", taxobox={}, about_genus=False, disambiguation=False), **k)
assert not F({}) and not F(dict(missing=True)) and not F(W(disambiguation=True, about_genus=True))
assert not F(W(title="Diwali"))                                                         # no taxobox, not about a genus
assert F(W(title="Dodo", taxobox=dict(taxon="Raphus cucullatus", authority="(Linnaeus, 1758)")), "Brisson 1760")  # common name
assert F(W(about_genus=True, taxobox=dict(authority="[[Richard Owen|Owen]], 1842")), "Owen 1842")
assert F(W(about_genus=True, taxobox=dict(authority="Owen, 1841")), "Owen 1842") and F(W(about_genus=True), "Owen 1842")
assert not F(W(title="Lycaena", about_genus=True, taxobox=dict(authority="[[Johan Christian Fabricius|Fabricius]], 1807"), text="Lycaena phlaeas"), "Hensel 1863", ["chaeretis"])
assert F(W(about_genus=True, taxobox=dict(authority="(Marsh, 1880)"), text="only species B. natans"), "Seeley 1874", ["natans"])
print("test_wiki_fits: ok")

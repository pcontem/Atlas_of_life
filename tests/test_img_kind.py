"""Offline test of draft_genera.img_kind: figures and drawings of fossils are not life restorations (owner, 2026-12-23)."""
import pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
from draft_genera import BAD_DESC, BAD_IMG, img_kind  # noqa: E402

CASES = [  # file name, Commons description, expected kind (real files of the atlas)
    ("Chubutisaurus insignis.jpg", "Illustration of a fossil of Chubutisaurus", "fossil"),
    ("Diplobune Quercyi Illustration Forelimb Hindlimb.png", "Illustrations of front foot (A) and hind foot (B)", "fossil"),
    ("Tsagandelta.png", "Holotype dentary and interpretive drawing. Scale bar 2 mm.", "fossil"),
    ("Nothronychus mckinleyi Restoration.png", "Life restoration of the therizinosaurid Nothronychus mckinleyi.", "life"),
    ("Volia vitiensis.JPG", "Reconstruction of the Late Pliocene mekosuchine crocodile, Volia vitiensis", "life"),
    ("Mamenchisaurus LM.png", "Restoration of Mamenchisaurus, based on a skeletal by a palaeontologist", "life"),
    ("Kritosaurus BW.jpg", "Life restoration of Kritosaurus, based on the skull", "life"),
    ("Bolong yixianensis skeletal.jpg", "Skeletal reconstruction of Bolong", "skeletal"),
    ("Lurdusaurus NT.jpg", "Lurdusaurus", "life"),  # the artist's initials in the file name
    ("Reconstrucción de Laplatasaurus.png", "Reconstrucción de Laplatasaurus", "life"),
    ("Sphenacodon ferox 1.jpg", "Skull of Sphenacodon ferox in the Field Museum of Natural History.", "fossil"),
    ("Clanga.jpg", "Aquila clanga from Tal Chapar Wildlife Sanctuary.", None),  # "wildlife" is not "life"
]

for name, desc, want in CASES:
    got = img_kind("File:" + name, {"ImageDescription": desc})
    assert got == want, f"{name}: {got}, expected {want}"
for title, desc, bad in [("Albinykus LM.png", "Life restoration of Albinykus based on the skeletal diagram", False),
                        ("Turiasaurus.png", "Turiasaurus, one of the sauropods of the clade Turiasauria", False),
                        ("Polacanthus.png", "Polacanthus size comparison, each square = 1 metre", True),
                        ("Moropus range.png", "Range map of Moropus", True)]:
    assert bool(BAD_IMG.search(title) or BAD_DESC.search(desc)) == bad, title
print(f"img_kind: {len(CASES)} cases OK")

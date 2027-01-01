"""Check every entry against the rules in CLAUDE.md ("Entry rules").

    python3 scripts/validate.py            # errors only: must pass before every commit
    python3 scripts/validate.py --strict   # also the consolidation rules (goal: pass for Pterosauria)
    python3 scripts/validate.py --report   # write docs/CONSOLIDATION.md (to-do list per entry)

Each problem is printed with its rule code (e.g. G5) so it can be looked up in CLAUDE.md.
ERROR  = breaks the atlas; fix before committing.
STRICT = allowed while an entry is a draft; must be fixed before the volume is "consolidated".
"""
import json, pathlib, re, sys, collections

import attach
import deferred
from blocklist import blocked
from entries_io import load

ROOT = pathlib.Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
MEDIA = json.loads((ROOT / "media/manifest.json").read_text()) if (ROOT / "media/manifest.json").exists() else {}

COMPLETENESS = {"complete", "near-complete", "partial", "fragmentary", "multiple"}
IMAGE_KINDS = {"photo", "life", "fossil", "skeletal"}
IMAGE_REVIEW = {"unreviewed", "accepted", "outdated"}
MAX_PER_KIND = 15  # images per kind; genera with more species may have one per species (owner, 2026-11-28)


def max_per_kind(e):
    """I1 limit for a genus: 15 images per kind, or the number of its species when that is larger."""
    return max(MAX_PER_KIND, len(e.get("species") or []))
SOURCE_KINDS = {"original", "literature", "database", "encyclopedia"}
LICENSE_OK = re.compile(r"^(CC0|Public domain|CC BY(-SA)? \d\.\d( [A-Za-z]{2,3})?)$")  # national ports allowed (owner, 2026-11-25)
SIL_LICENSE_OK = re.compile(r"creativecommons\.org/(publicdomain|licenses/by(-sa)?/)")
CURATION = {"draft", "checked"}
ORIGINS = {"ai-draft", "human"}
VERDICTS = {"accepted", "changes", "rejected"}
SCOPES = {"all", "identity", "classification", "age", "formations", "size", "fossil_material", "biology", "images",
          "sources", "text"}
TAXON_RANKS = {"domain", "kingdom", "subkingdom", "superphylum", "phylum", "subphylum", "superclass", "class",
               "subclass", "infraclass", "superorder", "order", "suborder", "infraorder", "parvorder", "superfamily",
               "family", "subfamily", "tribe", "unranked clade"}
EXCLUDED_STATUS = {"nomen dubium", "nomen nudum", "nomen inquirendum", "junior synonym"}
YEAR = re.compile(r"\b(1[7-9]\d\d|20\d\d)\b")

problems = []  # (level, rule, where, message)


def err(rule, where, msg):
    problems.append(("ERROR", rule, where, msg))


def strict(rule, where, msg):
    problems.append(("STRICT", rule, where, msg))


def img_key(name, kind):
    return SITE / "img" / (re.sub(r"[^A-Za-z]", "", name) + "_" + kind + ".webp")


def check_sources(where, sources, need_original):
    if not sources:
        err("S1", where, "no sources")
        return
    for s in sources:
        if s.get("kind") not in SOURCE_KINDS:
            err("S1", where, f"source kind '{s.get('kind')}' not in {sorted(SOURCE_KINDS)}")
        if not (s.get("text") or "").strip():
            err("S1", where, "source without text")
        if s.get("kind") == "encyclopedia" and "oldid=" not in (s.get("url") or ""):
            err("S3", where, "Wikipedia source must link a fixed revision (url with oldid=)")
    kinds = {s.get("kind") for s in sources}
    if need_original and "original" not in kinds:
        strict("S2", where, "no 'original' source (the publication that named the taxon)")
    if not kinds & {"original", "literature"}:
        strict("S2", where, "only secondary sources (database/encyclopedia); add primary literature")


_cf = pathlib.Path(__file__).resolve().parents[1] / "data/raw/gbif/countries.json"
COUNTRIES = set(json.loads(_cf.read_text())["countries"]) if _cf.exists() else set()


def check_genus(e, path, clade_ids, excluded_names, measure="wingspan", attach_ids=()):
    n = e.get("name", "?")
    w = f"genus {n}"
    if path.stem != n:
        err("G1", w, f"file name {path.name} must be {n}.yaml")
    if n in excluded_names:
        err("G1", w, "also listed in excluded.yaml")
    if e.get("rank") != "genus":
        err("G1", w, "rank must be 'genus'")
    # a genus whose place inside the volume's real clade is unknown sits directly in it (attach_to), never in a
    # working group (owner, 2026-12-04; T1)
    if e.get("parent") not in clade_ids and e.get("parent") not in attach_ids:
        err("G2", w, f"parent '{e.get('parent')}' is not a clade of this volume nor its attach_to clade")
    if e.get("incertae_sedis") not in (True, False):
        err("G3", w, "incertae_sedis must be true or false")
    if e.get("incertae_sedis") and not (e.get("placement_note") or "").strip():
        err("G3", w, "incertae sedis needs a placement_note explaining the conflicting placements")
    if not (e.get("authority") or "").strip():  # owner, 2026-12-02: missing information is a pending item, not an error
        strict("G4", w, "authority not yet established (pending)")
    elif not YEAR.search(e.get("authority") or ""):
        err("G4", w, "authority must be 'Author(s) year'")
    ts = e.get("type_species") or ""
    sp = e.get("species") or []
    if not ts:  # owner, 2026-12-02: a missing type species is a pending item, not an error
        strict("G5", w, "type species not yet established (pending)")
    elif not ts.startswith(n + " "):
        err("G5", w, f"type species '{ts}' does not belong to {n}")
    if ts and sp and ts not in [s["name"] for s in sp]:
        strict("G5", w, f"type species '{ts}' is not in the species list")
    if (e.get("type_species_note") or "").startswith("Filled from general knowledge"):
        strict("G5", w, "type species not verified against a source")
    if not sp:
        strict("G6", w, "no species listed (every valid genus has at least its type species)")
    for s in sp:
        if not s["name"].startswith(n + " "):
            err("G6", w, f"species '{s['name']}' does not start with the genus name")
        if not (s.get("authority") or "").strip():
            strict("G6", w, f"species '{s['name']}' has no authority yet (pending)")
        elif not YEAR.search(s.get("authority") or ""):
            err("G6", w, f"species '{s['name']}' has no authority year")
    sm = (e.get("summary") or "").strip()
    if not sm:
        err("G7", w, "summary is empty")
    elif len(sm) > 170 or not sm.endswith("."):
        strict("G7", w, f"summary must be one sentence ending in '.', ≤170 characters (now {len(sm)})")
    size = e.get("size") or {}
    key = {"wingspan": "wingspan_m", "length": "length_m"}[measure]
    for other in {"wingspan_m", "length_m"} - {key}:
        if other in size:
            err("G8", w, f"this volume measures size as {key}, not {other}")
    rng = lambda v, top: isinstance(v, list) and len(v) == 2 and all(isinstance(x, (int, float)) for x in v) and 0 < v[0] <= v[1] < top
    sz = size.get(key)
    if sz is not None:
        if not rng(sz, 25 if measure == "wingspan" else 60):
            err("G8", w, f"{key} must be [min, max] in metres, got {sz}")
    elif not (size.get("note") or "").strip():
        strict("G8", w, f"no {measure}: give one, or say in size.note why it is unknown")
    if size.get("mass_kg") is not None and not rng(size["mass_kg"], 150000):
        err("G8", w, f"mass_kg must be [min, max] in kilograms, got {size['mass_kg']}")
    sp = e.get("spotlight")  # P1: Genus spotlight block (owner, 2026-12-09; scripts/spotlight.py)
    if sp is not None:
        if not isinstance(sp, dict) or set(sp) - {"oddity", "oddity_why", "size_rank", "size_rank_why", "override"}:
            err("P1", w, "spotlight may only hold oddity, oddity_why, size_rank, size_rank_why, override")
        else:
            for k in ("oddity", "size_rank"):
                if sp.get(k) is not None and sp[k] not in (0, 1, 2, 3):
                    err("P1", w, f"spotlight.{k} must be 0, 1, 2 or 3")
                if (sp.get(k) or 0) >= 2 and not (sp.get(k + "_why") or "").strip():
                    err("P1", w, f"spotlight.{k} of 2 or 3 needs {k}_why")
            if sp.get("override") not in (None, "", "boost", "hide"):
                err("P1", w, "spotlight.override must be boost or hide")
    if e.get("extant") not in (None, True, False):
        err("G1", w, "extant must be true or false")
    a = e.get("age") or {}
    fa, la = a.get("first_ma"), a.get("last_ma")
    living = e.get("extant") is True or "Holocene" in (a.get("late_interval"), a.get("early_interval"))  # living, or extinct within the Holocene
    if fa is None and la is None:  # owner, 2026-12-02: no source gave an age yet; written anyway, pending
        if not (a.get("note") or "").strip():
            err("G9", w, "age not established: age.note must say so (pending)")
        strict("G9", w, "age not yet established (pending)")
    else:
        if not (isinstance(fa, (int, float)) and isinstance(la, (int, float)) and fa >= la and (la > 0 or (living and la == 0))):
            err("G9", w, f"age first_ma ≥ last_ma > 0 required (last_ma = 0 only for living or Holocene genera), got {fa}, {la}")
        if not a.get("early_interval"):
            err("G9", w, "age.early_interval is empty")
    if not a.get("pbdb_occurrences") and not (a.get("note") or "").strip():
        err("G9", w, "age not from PBDB occurrences: age.note must say where it comes from")
    no_fossils = e.get("extant") is True and not a.get("pbdb_occurrences")  # owner, 2026-11-29: normal, not an issue
    if not e.get("formations") and not no_fossils:  # relaxed 2026-11-21 (owner): allowed while drafting, if a curation note says why
        if not (e.get("curation") or {}).get("notes"):
            err("G10", w, "no geological formation: add a curation note saying why (and what is known about the locality)")
        else:
            strict("G10", w, "no geological formation recorded yet (needs one for consolidation)")
    for f in e.get("formations") or []:
        if not f.get("formation") or not f.get("country"):
            err("G10", w, "formation without name or country")
    # D1/D2 present-day distribution of living genera (owner, 2026-11-29; GBIF, scripts/distribution.py)
    dist = e.get("distribution")
    if dist is not None:
        if not isinstance(dist, dict) or not isinstance(dist.get("countries"), list):
            err("D1", w, "distribution needs a countries list")
        else:
            bad = [c for c in dist["countries"] + (dist.get("introduced") or [])
                   if not (isinstance(c, str) and len(c) == 2 and c.isupper() and (not COUNTRIES or c in COUNTRIES))]
            if bad:
                err("D1", w, f"distribution: unknown ISO 3166 country codes {bad}")
            if not set(dist.get("introduced") or []) <= set(dist["countries"]):
                err("D1", w, "distribution: every introduced country must also be listed in countries")
            if not (dist.get("basis") or "").strip():
                err("D1", w, "distribution needs a basis (where the list comes from)")
            if not dist["countries"] and not (dist.get("note") or "").strip():
                err("D1", w, "distribution: an empty country list needs a note saying why")
            if dist.get("gbif_key") and not any("gbif.org" in (x.get("url") or "") for x in e.get("sources") or []):
                err("D1", w, "distribution from GBIF: list the GBIF database source")
        if e.get("extant") is not True:
            err("D1", w, "distribution is for living genera (extant: true)")
    elif e.get("extant") is True:
        strict("D2", w, "living genus without a present-day distribution (run .github/workflows/gbif.yml)")
    fm = e.get("fossil_material") or {}
    if not (fm.get("holotype") or "").strip() or not (fm.get("material") or "").strip():  # pending (owner, 2026-12-02)
        strict("G11", w, "holotype or material not yet described (pending)")
    if fm.get("completeness") == "unknown":
        strict("G11", w, "completeness not yet established (pending)")
    elif fm.get("completeness") not in COMPLETENESS:
        err("G11", w, f"completeness must be one of {sorted(COMPLETENESS | {'unknown'})}")
    if not (e.get("biology") or "").strip():
        strict("G12", w, "biology not yet written (pending)")
    imgs = e.get("images") or []
    for i in imgs:
        iw = f"{w} image {i.get('file')}"
        if i.get("kind") not in IMAGE_KINDS:
            err("I1", iw, f"kind must be one of {sorted(IMAGE_KINDS)}")
        for k in ("url", "page", "artist", "license", "caption"):
            if not i.get(k):
                err("I2", iw, f"missing {k}")
        pg = i.get("page") or ""
        if "commons.wikimedia.org" not in pg and not pg.startswith("https://doi.org/") \
                and not re.match(r"https://www\.inaturalist\.org/photos/\d+$", pg):
            err("I2", iw, "page must be the Wikimedia Commons file page, the open-access article's DOI link or the iNaturalist photo page")
        if not LICENSE_OK.match(i.get("license") or ""):
            err("I3", iw, f"licence '{i.get('license')}' not allowed (CC0, public domain, CC BY, CC BY-SA)")
        if blocked(i):
            err("I8", iw, f"work by {blocked(i)}, who is not used in the atlas (data/blocked_artists.yaml)")
        if i.get("review") not in IMAGE_REVIEW:
            err("I4", iw, f"review must be one of {sorted(IMAGE_REVIEW)}")
        elif i.get("kind") == "life" and i["review"] != "accepted":
            strict("I4", iw, f"life restoration is '{i['review']}': review it for accuracy")
        loc = SITE / i["local"] if i.get("local") else img_key(n, i.get("kind", ""))
        if loc.relative_to(SITE).as_posix() not in MEDIA:
            err("I5", iw, f"image not in media/manifest.json: {loc.relative_to(ROOT)} (add it to site/ and run scripts/media.py push)")
    per_kind = collections.Counter(i.get("kind") for i in imgs)
    lim = max_per_kind(e)
    for k, c in per_kind.items():
        if c > lim:
            err("I1", w, f"{c} images of kind '{k}' (max {lim}: 15, or one per species)")
    if len({i.get("file") for i in imgs}) < len(imgs):
        err("I1", w, "the same image file is listed twice")
    if not imgs:
        strict("I6", w, "no image")
    for x in e.get("external") or []:
        xw = f"{w} external link {x.get('title')}"
        for k in ("kind", "title", "artist", "site", "url", "accessed", "review"):
            if not x.get(k):
                err("I7", xw, f"missing {k}")
        if blocked(x):
            err("I8", xw, f"work by {blocked(x)}, who is not used in the atlas (data/blocked_artists.yaml)")
        if x.get("kind") not in IMAGE_KINDS:
            err("I7", xw, f"kind must be one of {sorted(IMAGE_KINDS)}")
        if not str(x.get("url", "")).startswith("https://"):
            err("I7", xw, "url must be https")
        if x.get("review") not in IMAGE_REVIEW:
            err("I7", xw, f"review must be one of {sorted(IMAGE_REVIEW)}")
        if x.get("local") or x.get("file"):
            err("I7", xw, "external art is only linked: no local copy")
    if len(e.get("external") or []) > 6:
        err("I7", w, "at most 6 external links")
    sil = e.get("silhouette")
    if sil:
        lic = sil.get("license") or ""
        if "/by-nc" in lic and "-nd" not in lic:
            strict("I3", w, f"silhouette is non-commercial only ({lic}); replace with a CC0/BY/BY-SA one if available")
        elif not SIL_LICENSE_OK.search(lic):
            err("I3", w, f"silhouette licence not allowed: {lic}")
        if blocked(sil):
            err("I8", w, f"silhouette by {blocked(sil)}, who is not used in the atlas (data/blocked_artists.yaml)")
        if not sil.get("attribution"):
            err("I2", w, "silhouette without attribution")
        uid = (sil.get("page") or "").split("/images/")[-1]
        if f"sil/{uid}.webp" not in MEDIA:
            err("I5", w, f"local silhouette missing: site/sil/{uid}.webp")
    check_sources(w, e.get("sources"), need_original=True)
    check_curation(w, e.get("curation"))


def check_curation(w, c):
    """Q rules: curation status, origin and the review record (CONTRIBUTING.md, CLAUDE.md §4.6)."""
    c = c or {}
    if c.get("status") not in CURATION:
        err("Q1", w, f"curation.status must be one of {sorted(CURATION)}")
        return
    if c.get("origin") not in ORIGINS:
        err("Q2", w, f"curation.origin must be one of {sorted(ORIGINS)}")
    reviews = c.get("reviews") or []
    for r in reviews:
        rw = f"{w} review by {r.get('by')}"
        if not r.get("by") or not re.match(r"^\d{4}-\d{2}-\d{2}$", str(r.get("on") or "")):
            err("Q3", rw, "a review needs `by` (GitHub user) and `on` (YYYY-MM-DD)")
        if r.get("verdict") not in VERDICTS:
            err("Q3", rw, f"verdict must be one of {sorted(VERDICTS)}")
        sc = r.get("scope") or []
        if not sc or set(sc) - SCOPES:
            err("Q3", rw, f"scope must be a non-empty list from {sorted(SCOPES)}")
        if r.get("confirmed_by") and r["confirmed_by"] == r.get("by"):
            err("Q3", rw, "a review cannot be confirmed by its own author")
        if r.get("confirmed_by") and not re.match(r"^\d{4}-\d{2}-\d{2}$", str(r.get("confirmed_on") or "")):
            err("Q3", rw, "confirmed reviews need confirmed_on (YYYY-MM-DD)")
    if c["status"] == "checked":
        full = [r for r in reviews if r.get("verdict") == "accepted" and "all" in (r.get("scope") or [])
                and r.get("confirmed_by") and r["confirmed_by"] != r.get("by")]
        if not full:
            err("Q1", w, "checked entries need an accepted review of scope 'all', confirmed by a second reviewer")
        elif c.get("checked_by") != full[-1]["by"] or not c.get("checked_on"):
            err("Q1", w, "checked_by / checked_on must name the accepted, confirmed review")
        if c.get("notes"):
            err("Q1", w, "checked entries cannot have open curation notes")
    else:
        strict("Q1", w, "draft: " + ("; ".join(c.get("notes") or []) or "not yet checked"))


# informal groupings are not taxa (T1, owner 2026-12-04): no "X of uncertain position", "Basal X", "Other X", "X and Y"
INFORMAL = re.compile(r"uncertain|incertae|unplaced|unidentified|\bbasal\b|\bearly\b|\bother\b|relatives|\band\b|"
                      r"working group|informal", re.I)
PORTUGUESE = re.compile(r"[ãõç]|ção\b|\b(da|das|do|dos|de|com|linhagem|animais|répteis|basais|afins|afinidade|posição|incerta|"
                        r"planilha|parentes|não)\b", re.I)


def check_clade(e, path, clade_ids, root):
    w = f"clade {e.get('id')}"
    for f in ("id", "name"):
        s = str(e.get(f) or "").replace("-", " ")
        if INFORMAL.search(s):
            err("T1", w, f"{f} '{e.get(f)}' is an informal grouping, not a taxon: put its genera directly in the real clade "
                         "with incertae_sedis: true")
        if PORTUGUESE.search(s):
            err("L1", w, f"{f} '{e.get(f)}' is not in English")
    if path.stem != e.get("id"):
        err("C1", w, f"file name {path.name} must be {e.get('id')}.yaml")
    if e.get("id") != (e.get("id") or "").lower():
        err("C1", w, "id must be lowercase")
    if e.get("rank") != "clade":
        err("C1", w, "rank must be 'clade'")
    if e.get("id") in root:
        if e.get("parent") is not None:
            err("C1", w, "the volume root has parent: null (attach_to in _volume.yaml places it)")
    elif e.get("parent") not in clade_ids:
        err("C1", w, f"parent '{e.get('parent')}' is not a clade of this volume")
    if e.get("taxon_rank") not in TAXON_RANKS:
        err("C4", w, f"taxon_rank must be one of {sorted(TAXON_RANKS)} (from PBDB or the literature, with taxon_rank_source)")
    elif not e.get("taxon_rank_source"):
        err("C4", w, "taxon_rank_source is empty")
    if not (e.get("summary") or "").strip():
        err("C2", w, "summary is empty")
    if len(e.get("diagnosis") or []) < 2:
        err("C2", w, "diagnosis needs at least two features")
    check_sources(w, e.get("sources"), need_original=False)
    check_curation(w, e.get("curation"))


def check_tree_clades(backbone):
    """Clade entries for groups of the tree backbone (entries/tree/clades/<id>.yaml). The tree structure stays
    in data/tree/backbone.json: the entry's id must be a clade node there and its parent that node's parent."""
    for p in sorted((ROOT / "entries/tree/clades").glob("*.yaml")):
        e = load(p) or {}
        w = f"clade {e.get('id')}"
        node = backbone.get(e.get("id"))
        if p.stem != e.get("id"):
            err("C1", w, f"file name {p.name} must be {e.get('id')}.yaml")
        if not node or node[5] != "c":
            err("C1", w, "id is not a clade node of data/tree/backbone.json")
            continue
        if node[4].startswith(("Informal grouping", "Provisional grouping")):
            err("C1", w, "informal groupings of the backbone do not get entries")
        if e.get("rank") != "clade":
            err("C1", w, "rank must be 'clade'")
        if (e.get("parent") or "") != (node[2] or ""):
            err("C1", w, f"parent must be the backbone parent '{node[2]}'")
        if e.get("taxon_rank") not in TAXON_RANKS:
            err("C4", w, f"taxon_rank must be one of {sorted(TAXON_RANKS)} (from PBDB or the literature, with taxon_rank_source)")
        elif not e.get("taxon_rank_source"):
            err("C4", w, "taxon_rank_source is empty")
        if not (e.get("summary") or "").strip():
            err("C2", w, "summary is empty")
        if len(e.get("diagnosis") or []) < 2:
            err("C2", w, "diagnosis needs at least two features")
        check_sources(w, e.get("sources"), need_original=False)
        check_curation(w, e.get("curation"))


def check_backbone(backbone):
    """L1, T1, T2: the names, notes and parents of the tree backbone (once per run, not once per volume)."""
    # English names everywhere in the tree backbone (names and notes)
    pt = re.compile(r"[ãõç]|ção\b|\b(da|das|do|dos|com|linhagem|animais|répteis|basais|afins|posição|incerta|planilha|parentes|não)\b", re.I)
    for node in backbone.values():
        for text in (node[1], node[4] if len(node) > 4 else ""):
            if text and pt.search(text):
                strict("L1", f"tree node {node[0]}", f"text is not in English: '{text}'")
    # T1: the tree holds only real taxa — no informal groupings ("Basal X", "Uncertain position") and no
    # nodes that pool several families ("X and Y", "X and relatives"); their members sit in the real clade
    grouping = re.compile(r"\b(basal|uncertain|unidentified|various|other|relatives)\b| and ", re.I)
    for node in backbone.values():
        if node[5] == "c" and (node[4].startswith(("Informal grouping", "Provisional grouping"))
                               or grouping.search(re.sub(r"\s*\(.*?\)", "", node[1]))):
            err("T1", f"tree node {node[0]}", f"'{node[1]}' is a grouping, not a taxon: place its members in the real clade")
    # T2: every backbone node's parent exists (in the backbone, or as a clade entry that replaced a node)
    known = set(backbone) | {f.stem for f in (ROOT / "entries").glob("*/clades/*.yaml")}
    for node in backbone.values():
        if node[2] and node[2] not in known:
            err("T2", f"tree node {node[0]}", f"parent '{node[2]}' is not a node of the tree (renamed or removed?)")


def check_volume(vdir, backbone, all_names, clade_vols):
    """`clade_vols`: clade id -> the volumes that hold it (collected once in main; a volume may attach to another's clade)."""
    v = load(vdir / "_volume.yaml")
    clades = {p: load(p) for p in sorted((vdir / "clades").glob("*.yaml"))}
    genera = {p: load(p) for p in sorted((vdir / "genera").glob("*.yaml"))}
    excluded = load(vdir / "excluded.yaml") or []
    clade_ids = {c["id"] for c in clades.values()}
    roots = v["root"] if isinstance(v["root"], list) else [v["root"]]  # several top clades when no single clade unites them
    for r in roots:
        if r not in clade_ids:
            err("V1", vdir.name, f"root '{r}' has no clade file")
    at = attach.nodes(v)
    for node in at:  # a volume may attach to a clade of another volume
        if node not in backbone and not clade_vols.get(node, set()) - {vdir.name}:
            err("V1", vdir.name, f"attach_to '{node}' is not in data/tree/backbone.json")
    if isinstance(v["attach_to"], dict):
        for k in set(v["attach_to"]) - {"default", "genera"} - set(roots):
            err("V1", vdir.name, f"attach_to names '{k}', which is not a root clade of the volume")
    ex_names = set()
    for x in excluded:
        if x.get("status") not in EXCLUDED_STATUS:
            err("X1", f"excluded {x.get('name')}", f"status must be one of {sorted(EXCLUDED_STATUS)}")
        if not (x.get("ref") or x.get("source")):
            err("X1", f"excluded {x.get('name')}", "needs ref or source")
        if x.get("parent") not in clade_ids | set(at) and x.get("parent") not in {g["name"] for g in genera.values()}:
            err("X2", f"excluded {x.get('name')}", f"parent '{x.get('parent')}' must be a clade or genus of this volume")
        ex_names.add(x.get("name"))
    for p, c in clades.items():
        check_clade(c, p, clade_ids, roots)
    for p, g in genera.items():
        check_genus(g, p, clade_ids, ex_names, v.get("size_measure", "wingspan"), at)
        all_names[g["name"]].append(vdir.name)
    # every clade reaches the root and holds at least one genus
    parent = {c["id"]: c["parent"] for c in clades.values()}
    for cid in clade_ids:
        seen, k = set(), cid
        while k is not None and k not in seen:
            seen.add(k)
            k = parent.get(k)
        if k is not None:
            err("C3", f"clade {cid}", "parent chain loops")
    if v.get("size_measure", "wingspan") not in ("wingspan", "length"):
        err("V1", vdir.name, "size_measure must be wingspan or length")
    if vdir.name in deferred.selective():  # only a selection of the genera is written (owner, 2026-12-31)
        wrong, todo = deferred.problems(vdir.name, [g["name"] for g in genera.values()])
        for m in wrong:
            err("V2", vdir.name, m)
        for m in todo:
            strict("V2", vdir.name, m)
    used = collections.Counter()
    # genera of the tree outline still waiting for their entry (backbone genus nodes inside the volume) count too
    waiting = [n[2] for n in backbone.values() if n[5] == "g" and n[2] in clade_ids]
    for k in [g["parent"] for g in genera.values()] + waiting:
        while k:
            used[k] += 1
            k = parent.get(k)
    for cid in clade_ids:
        if not used[cid]:
            err("C3", f"clade {cid}", "contains no genus")
    # T2 (owner, 2026-12-04): a family-group clade holds its type genus when both are in the volume; matched by the stem of
    # the name, so look-alikes (Picidae / Pica) show up too: consolidation warning, not an error
    gpar = {g["name"]: g["parent"] for g in genera.values()}
    def _anc(k):
        seen = set()
        while k and k not in seen:
            seen.add(k)
            k = parent.get(k)
        return seen
    for c in clades.values():
        nm = c.get("name") or ""
        for suf in ("idae", "inae", "oidea"):
            if nm.endswith(suf) and not nm.startswith("Pan"):
                st = nm[:-len(suf)]
                cand = {st + e for e in ("us", "a", "es", "is", "on", "um", "ys", "x", "s", "ia", "ops", "o", "e", "as", "ax", "ix", "en")}
                if st.endswith(("d", "t")):
                    cand.add(st[:-1] + "s")
                if st.endswith("ch"):
                    cand.add(st[:-2] + "x")
                for g in sorted(cand & set(gpar)):
                    if c["id"] not in _anc(gpar[g]):
                        strict("T2", f"clade {c['id']}", f"type genus {g} sits in '{gpar[g]}', outside the family-group clade it names")
                break
    return clades, genera


def check_formations(genus_forms):
    """F rules: formation entries (entries/formations) and the links from genus entries to them."""
    fdir = ROOT / "entries/formations"
    forms = {p: load(p) for p in sorted(fdir.glob("*.yaml"))} if fdir.is_dir() else {}
    ids = {e.get("id") for e in forms.values()}
    pts_file = ROOT / "data/raw/paleomaps/formation_points.json"
    pts = json.loads(pts_file.read_text())["points"] if pts_file.exists() else {}
    placed = collections.defaultdict(set)
    for rows in pts.values():
        for fid, lng, lat, plng, plat in rows:
            placed[fid].add((round(lng, 3), round(lat, 3)))
    used = collections.Counter()
    for genus, items in genus_forms:
        for f in items:
            fids = f.get("id") if isinstance(f.get("id"), list) else [f.get("id")]
            for fid in fids:
                if fid not in ids:
                    err("F3", f"genus {genus}", f"formation '{f.get('formation')}' has no formation entry (id '{fid}'; run scripts/make_formations.py)")
                used[fid] += 1
    for p, e in forms.items():
        w = f"formation {e.get('id')}"
        if e.get("id") != p.stem or e.get("rank") != "formation" or not e.get("name") or not e.get("country"):
            err("F1", w, "needs id = file name, rank: formation, name and country")
        loc = e.get("location") or {}
        lat, lng = loc.get("lat"), loc.get("lng")
        if lat is None or lng is None:
            err("F2", w, "location has no coordinates")
        elif not (-90 <= lat <= 90 and -180 <= lng <= 180) or not loc.get("basis"):
            err("F2", w, "location must be lat/lng in degrees with a basis")
        elif (round(lng, 3), round(lat, 3)) not in placed[e["id"]]:
            err("F4", w, "no palaeo-positions for this location in data/raw/paleomaps/formation_points.json (refresh them)")
        a = e.get("age") or {}
        if not (isinstance(a.get("first_ma"), (int, float)) and isinstance(a.get("last_ma"), (int, float)) and a["first_ma"] >= a["last_ma"] >= 0):
            err("F2", w, "age first_ma ≥ last_ma ≥ 0 required")
        if not used[e.get("id")]:
            err("F3", w, "no genus entry lists this formation")
        sm = (e.get("summary") or "").strip()
        if not sm:
            strict("F5", w, "summary is empty (one sentence on what the formation is)")
        elif len(sm) > 170 or not sm.endswith("."):
            strict("F5", w, "summary must be one sentence ending in '.', ≤170 characters")
        if not (e.get("paleoenvironment") or "").strip():
            strict("F5", w, "paleoenvironment is empty")
        check_sources(w, e.get("sources"), need_original=False)
        check_curation(w, e.get("curation"))


def check_home():
    """H rules: the start page (entries/home.yaml) — text, sourced, images in the media store with allowed licences."""
    p = ROOT / "entries/home.yaml"
    if not p.exists():
        return
    h = load(p)
    if not h.get("title") or not h.get("intro"):
        err("H1", "home", "needs title and intro")
    check_sources("home", h.get("sources"), need_original=False)
    backbone = {n[0] for n in json.loads((ROOT / "data/tree/backbone.json").read_text())}
    for i in [h.get("hero")] + [g.get("image") for g in h.get("groups") or []]:
        w = f"home image {(i or {}).get('file')}"
        for k in ("page", "artist", "license", "caption", "local"):
            if not (i or {}).get(k):
                err("H2", w, f"missing {k}")
        if i and not LICENSE_OK.match(i.get("license") or ""):
            err("H2", w, f"licence '{i.get('license')}' not allowed")
        if blocked(i):
            err("I8", w, f"work by {blocked(i)}, who is not used in the atlas (data/blocked_artists.yaml)")
        if i and i.get("local") not in MEDIA:
            err("H2", w, f"image not in media/manifest.json: {i.get('local')}")
    for g in h.get("groups") or []:
        if g.get("node") not in backbone and not (ROOT / "entries" / g.get("node", "") / "_volume.yaml").exists() \
                and not list((ROOT / "entries").glob(f"*/clades/{g.get('node', '')}.yaml")):
            err("H3", f"home group {g.get('label')}", f"node '{g.get('node')}' is not in the tree")


def check_pages():
    """H rules for the group pages (entries/pages/<node>.yaml), the start page's layout applied to one group: same text,
    picture and source rules as entries/home.yaml; `node` and every card's `node` (optional) are tree nodes."""
    known = {n[0] for n in json.loads((ROOT / "data/tree/backbone.json").read_text())}
    known |= {p.stem for p in (ROOT / "entries").glob("*/clades/*.yaml")} | {p.stem for p in (ROOT / "entries").glob("*/genera/*.yaml")}
    for p in sorted((ROOT / "entries/pages").glob("*.yaml")):
        h = load(p)
        w = f"page {p.stem}"
        if h.get("node") != p.stem:
            err("H1", w, "node must equal the file name")
        if h.get("node") not in known:
            err("H3", w, f"node '{h.get('node')}' is not in the tree")
        if not h.get("title") or not h.get("lead") or not h.get("intro"):
            err("H1", w, "needs title, lead and intro")
        check_sources(w, h.get("sources"), need_original=False)
        check_curation(w, h.get("curation"))
        for i in [h.get("hero")] + [g.get("image") for g in h.get("groups") or []]:
            if not (i or {}).get("local"):
                continue  # picture still to fetch (scripts/fetch/page_media.py) or refused: the card shows no picture
            wi = f"{w} image {i.get('file')}"
            for k in ("page", "artist", "license", "caption"):
                if not i.get(k):
                    err("H2", wi, f"missing {k}")
            if not LICENSE_OK.match(i.get("license") or ""):
                err("H2", wi, f"licence '{i.get('license')}' not allowed")
            if blocked(i):
                err("I8", wi, f"work by {blocked(i)}, who is not used in the atlas (data/blocked_artists.yaml)")
            if i.get("local") not in MEDIA:
                err("H2", wi, f"image not in media/manifest.json: {i.get('local')}")
        for g in h.get("groups") or []:
            if not g.get("label"):
                err("H1", w, "every group card needs a label")
            if g.get("node") and g["node"] not in known:
                err("H3", f"{w} card {g.get('label')}", f"node '{g['node']}' is not in the tree")


def main():
    args = set(sys.argv[1:])
    backbone = {n[0]: n for n in json.loads((ROOT / "data/tree/backbone.json").read_text())}
    all_names = collections.defaultdict(list)
    vols = sorted(p.parent for p in (ROOT / "entries").glob("*/_volume.yaml"))
    genus_forms = []
    check_tree_clades(backbone)
    check_backbone(backbone)
    clade_vols = collections.defaultdict(set)
    for p in (ROOT / "entries").glob("*/clades/*.yaml"):
        if p.parts[-3] != "tree":
            clade_vols[load(p)["id"]].add(p.parts[-3])
    for vd in vols:
        _, genera = check_volume(vd, backbone, all_names, clade_vols)
        genus_forms += [(g["name"], g.get("formations") or []) for g in genera.values()]
    check_formations(genus_forms)
    check_home()
    check_pages()
    for n, vs in all_names.items():
        if len(vs) > 1 or n in backbone:
            err("G1", f"genus {n}", "name appears more than once in the atlas")
    errors = [p for p in problems if p[0] == "ERROR"]
    stricts = [p for p in problems if p[0] == "STRICT"]
    if "--report" in args:
        write_report(stricts + errors)
    shown = problems if ("--strict" in args) else errors
    for lvl, rule, where, msg in shown:
        print(f"{lvl:6} {rule:3} {where}: {msg}")
    print(f"\n{len(errors)} error(s), {len(stricts)} consolidation issue(s) "
          f"({len({p[2] for p in stricts})} entries) — see CLAUDE.md for rule codes")
    fail = errors or ("--strict" in args and stricts)
    sys.exit(1 if fail else 0)


def write_report(items):
    by_rule = collections.Counter(p[1] for p in items)
    by_entry = collections.defaultdict(list)
    for lvl, rule, where, msg in items:
        by_entry[where.split(" image ")[0]].append(f"{rule} {msg}")
    lines = ["# Consolidation report", "",
             "Generated by `python3 scripts/validate.py --report`. Do not edit by hand.",
             "A volume is consolidated when `python3 scripts/validate.py --strict` passes.", "",
             "## Open issues by rule", "", "| Rule | Open |", "|---|---|"]
    lines += [f"| {r} | {c} |" for r, c in sorted(by_rule.items())]
    lines += ["", "## Open issues by entry", ""]
    for where in sorted(by_entry):
        lines.append(f"- **{where}**")
        lines += [f"  - {m}" for m in by_entry[where]]
    (ROOT / "docs/CONSOLIDATION.md").write_text("\n".join(lines) + "\n")
    print("wrote docs/CONSOLIDATION.md")


if __name__ == "__main__":
    main()

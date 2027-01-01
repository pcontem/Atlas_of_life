"""Help draft the genus entries of a new volume from its harvested raw data (data/raw/<volume>/, harvest.py).

    python3 scripts/draft_genera.py <volume> dossier Genus [Genus ...]   # print everything known about each genus
    python3 scripts/draft_genera.py <volume> write <batch.yaml>          # write entries from a batch file
    python3 scripts/draft_genera.py <volume> card Genus [Genus ...]      # the genus record of volume.json, compact
    python3 scripts/draft_genera.py <volume> todo                        # valid genera of volume.json without an entry
    python3 scripts/draft_genera.py <volume> fill [Genus ...]            # write every remaining valid genus from data alone

Owner, 2026-12-02: no valid genus is left without an entry for lack of a piece of information. `write` fills whatever
a batch leaves out from data/raw/<volume>/volume.json (scripts/fetch/atlas.py) and records the rest as pending
items (curation notes; the validator reports them as consolidation issues, not errors). `fill` writes the genera
that the AI batches did not reach, from the data alone, so the volume always ends with an entry for every valid genus.

The dossier is for reading: PBDB record, species, occurrences by formation, the fixed Wikipedia revision (text,
taxobox, citations), Commons candidates (numbered as on the contact sheet) and the PhyloPic silhouette.

A batch file holds the hand-written part of each entry — what has to be read and judged:
    Genus:
      parent: <clade id>          incertae_sedis / placement_note (optional)
      summary, length_m, mass_kg, size_note, holotype, material, completeness, exceptional, biology
      (every field is optional: what is missing becomes a pending item)
      type_species (only if PBDB/taxobox lack it, with type_species_note)
      images: [[<n on the contact sheet>, kind, caption], ...]
      literature: [<n of the Wikipedia citation>, ...]   original: <n of the citation that named it> (if PBDB lacks it)
      notes: [curation to-dos]
The mechanical part comes from the raw data: authority, ages, species, formations, the PBDB and Wikipedia
sources, the silhouette and the extant flag. Existing entries are overwritten only with --force.
Afterwards: fmt.py, make_formations.py, paleo_points.py, build.py, validate.py (CLAUDE.md §5).
"""
import collections, json, pathlib, re, sys
import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from blocklist import blocked  # noqa: E402
from make_formations import COUNTRY, occ_fields  # noqa: E402

TODAY_RAW = None


def raw(vol):
    d = ROOT / "data/raw" / vol
    j = lambda n: json.loads((d / n).read_text())
    gen = {r["taxon_name"]: r for r in j("pbdb_genera.json")["records"]}
    occ = collections.defaultdict(list)
    for row in j("pbdb_occs.json"):
        p = occ_fields(row)
        occ[p[0]].append(p)
    return dict(gen=gen, sp=j("pbdb_species.json")["species"], occ=occ, cols=j("pbdb_colls.json")["cols"],
                wiki=j("wiki.json")["pages"], wiki_date=j("wiki.json")["downloaded"],
                commons=dict(j("commons.json")["files"], **(j("inat.json")["files"] if (d / "inat.json").exists() else {})),
                col=j("col_living.json")["genera"] if (d / "col_living.json").exists() else {},
                col_date=j("col_living.json")["downloaded"] if (d / "col_living.json").exists() else "",
                sil=j("phylopic.json")["silhouettes"],
                pbdb_date=j("pbdb_genera.json")["downloaded"],
                papers=j("papers.json")["papers"] if (d / "papers.json").exists() else {})


def vraw(vol):
    """data/raw/<vol>/volume.json genera ({} for volumes harvested before atlas.py)."""
    f = ROOT / "data/raw" / vol / "volume.json"
    return json.loads(f.read_text())["genera"] if f.exists() else {}


def volume_clades(vol):
    """{lower-case clade name or id: id} of the volume's clade entries, and the volume's root ids."""
    names = {}
    for p in (ROOT / "entries" / vol / "clades").glob("*.yaml"):
        c = yaml.safe_load(p.read_text()) or {}
        names[(c.get("name") or "").lower()] = c.get("id")
        names[(c.get("id") or "").lower()] = c.get("id")
    root = (yaml.safe_load((ROOT / "entries" / vol / "_volume.yaml").read_text()) or {}).get("root")
    return names, root if isinstance(root, list) else [root]


def place(vol, V, r=None):
    """(parent, incertae_sedis, placement_note): the nearest volume clade named after the genus's PBDB parent, family or
    order (in that order), else the volume root, incertae sedis, with the placement left pending."""
    names, roots = volume_clades(vol)
    pl = (V or {}).get("placement") or {}
    for k in (pl.get("family"), pl.get("pbdb_parent"), (r or {}).get("parent_name"), (r or {}).get("family"), pl.get("order"),
              (r or {}).get("order"), pl.get("wikipedia_parent")):
        if k and k.lower() in names:
            return names[k.lower()], False, ""
    where = ", ".join(f"{a} {b}" for a, b in (("family", pl.get("family")), ("order", pl.get("order"))) if b)
    return roots[0], True, ("Placement within the volume not yet established (pending)" + (f"; the sources place it in {where}." if where else "."))


def auto_summary(g, V, extant, early, late, fm):
    """One sentence from the data alone, for genera that no batch reached."""
    pl = (V or {}).get("placement") or {}
    fam = pl.get("family") or pl.get("order") or ""
    what = f"{'a living' if extant else 'an extinct'} genus" + (f" of {fam}" if fam and fam != "NO_FAMILY_SPECIFIED" else "")
    when = "" if extant or not early else f" from the {early}{'–' + late if late and late != early else ''}"
    where = sorted({f["country"] for f in fm if f.get("country")})[:3]
    sp = (V or {}).get("species") or []
    n = f" with {len(sp)} {'living ' if extant else ''}species in the sources" if len(sp) > 1 else (
        f" known from the species {sp[0]['name']}" if len(sp) == 1 and extant is not None else "")
    s = f"{g} is {what}{when}" + (f" of {', '.join(where)}" if where and not extant else "") + n + "."
    return s if len(s) <= 170 else (f"{g} is {what}{n}." if len(f"{g} is {what}{n}.") <= 170 else f"{g} is {what}.")


def files_of(R, g):
    """Commons candidates of a genus, numbered in the order of its contact sheet."""
    return [(t, f) for t, f in sorted(R["commons"].items()) if g in f["genera"] and f.get("thumb")]


def interval(a, b):
    return a if not b or b == a else f"{a}–{b}"


def occs_of(R, g, keep=None, genus_level=True):
    """Occurrences of a genus; with `keep` (species epithets) only those species, plus — if genus_level — the
    occurrences identified to the genus alone."""
    rows = R["occ"].get(g, [])
    if keep is None:
        return rows
    ok = lambda p: (p[1].split()[-1] in keep if len(p[1].split()) > 1 else genus_level)
    return [p for p in rows if ok(p)]


def formations(R, g, keep=None, genus_level=True):
    by = collections.OrderedDict()
    for p in occs_of(R, g, keep, genus_level):
        key = (p[3].strip() or "Unnamed unit", p[6])
        by.setdefault(key, []).append(p)
    out = []
    for (form, cc), rows in sorted(by.items(), key=lambda kv: -len(kv[1])):
        num = lambda v: float(v) if v not in ("", None) else None
        mxs = [num(r[10]) for r in rows if num(r[10]) is not None]
        mns = [num(r[11]) for r in rows if num(r[11]) is not None]
        mx, mn = (max(mxs) if mxs else None), (min(mns) if mns else None)
        if mn is None and mx is not None and any("Holocene" in (r[9] or r[8] or "") for r in rows):
            mn = 0.0  # PBDB leaves the minimum age empty for beds that reach the present
        older = max(rows, key=lambda r: float(r[10] or 0))
        younger = min(rows, key=lambda r: float(r[11] or 999))
        out.append(dict(formation=form, group=next((r[5] for r in rows if r[5]), ""),
                        members=sorted({r[4] for r in rows if r[4]}), country=COUNTRY.get(cc, cc),
                        regions=sorted({r[7] for r in rows if r[7]}),
                        interval=interval(older[8], younger[9] or younger[8]), occurrences=len(rows), ma=[mn, mx]))
    return out


def col_authority(a):
    """'Linnaeus, 1758' (Catalogue of Life) -> 'Linnaeus 1758', the atlas form (G4, G6)."""
    return re.sub(r",\s*(\d{4})", r" \1", (a or "").strip())


def authority(attr):
    return (attr or "").strip()


def species(R, g, keep=None):
    if not R["sp"].get(g) and R.get("col", {}).get(g):  # living genus without PBDB species: accepted living species of COL
        return [dict(name=x["name"], authority=col_authority(x.get("authority")), first_ma=None, last_ma=None, interval="",
                     reference="") for x in R["col"][g]["species"] if keep is None or x["name"].split()[-1] in keep]
    out = []
    for s in sorted(R["sp"].get(g, []), key=lambda s: s["taxon_name"]):
        if keep is not None and s["taxon_name"].split()[-1] not in keep:
            continue
        fa, la = s.get("firstapp_max_ma"), s.get("lastapp_min_ma")
        out.append(dict(name=s["taxon_name"], authority=authority(s.get("taxon_attr")), first_ma=fa, last_ma=la,
                        interval=interval(s.get("early_interval", ""), s.get("late_interval", "")) if fa else "",
                        reference=""))
    have = {x["name"].split()[-1] for x in out}  # PBDB knows only the species with a fossil record: add the other living ones
    for x in (R.get("col", {}).get(g) or {}).get("species", []):
        ep = x["name"].split()[-1]
        if ep not in have and (keep is None or ep in keep):
            au = col_authority(x.get("authority"))
            out.append(dict(name=x["name"], authority=au if re.search(r"\b(1[7-9]\d\d|20\d\d)\b", au) else "", first_ma=None,
                            last_ma=None, interval="", reference=""))
    return sorted(out, key=lambda s: s["name"])


def dossier(R, g):
    r, w, s = R["gen"].get(g, {}), R["wiki"].get(g, {}), R["sil"].get(g)
    print(f"===== {g} =====")
    print("PBDB:", json.dumps(r, ensure_ascii=False))
    for sp in species(R, g):
        print("  sp:", sp["name"], sp["authority"], sp["first_ma"], sp["last_ma"])
    for f in formations(R, g):
        print("  fm:", f["formation"], "|", f["group"], f["members"], f["country"], f["regions"], f["interval"], f["occurrences"], f["ma"])
    if w.get("missing"):
        print("WIKI: no article")
    else:
        flag = "" if w.get("about_genus") else "  (!) article may not be about this genus"
        print(f"WIKI: {w.get('title')} rev {w.get('revid')}{flag}")
        print("  taxobox:", json.dumps(w.get("taxobox"), ensure_ascii=False))
        print(re.sub(r"\n{2,}", "\n", w.get("text", ""))[:7000])
        for k, c in enumerate(w.get("cites", []), 1):
            who = c.get("last1") or c.get("last") or c.get("author1") or c.get("authors") or c.get("vauthors") or ""
            print(f"  [{k}] {who} {c.get('year') or c.get('date', '')} — {c.get('title')} — {c.get('journal', '')} {c.get('doi', '')}")
    for k, (t, f) in enumerate(files_of(R, g), 1):
        print(f"  img {k}: {t[5:]} | {f.get('LicenseShortName')} | {f.get('Artist', '')[:60]} | {f.get('ImageDescription', '')[:140]} | {f.get('found')}")
    if s:
        print("  silhouette:", s["matched"], s.get("depicts"), s["attribution"], s["license"], "genus level" if s["genus_level"] else "relative")


# pictures never suggested: charts, maps, trees, stamps, theme-park statues. The description counts only when it says that the
# picture IS one ("size comparison of ..."), not when it mentions one ("based on the skeletal diagram", "of the clade ...")
BAD_IMG = re.compile(r"(\bmaps?\b|\brange\b|\bsizes?\b|scale diagram|comparison|phylogen|cladogram|diagram|\bchart|\bstamps?\b|statue|\.svg$|tama[nñ]o)", re.I)
BAD_DESC = re.compile(r"^\W*(\w+\W+){0,4}?(size (comparison|chart|diagram)|(range |distribution )?map\b|cladogram|phylogen|scale diagram|stamp|statue|diagram)|"
                      r"compared? (to|with) an? (average )?(human|man|person)|not? for use in cladograms", re.I)
LIFE_SURE = re.compile(r"\b(life|live|flesh|living|in.vivo) (restoration|reconstruction|appearance|rendition|image)|restoration in life|paleoart|palaeoart|"
                       r"pal[ae]+oart|recreaci[oó]n|artist.?s (impression|restoration|reconstruction)|speculative|in vivo|\bvivo\b|reconstituci[oó]n|restauraci[oó]n", re.I)
# palaeoartists who publish on Commons: a picture by one of them that names no bones is a life restoration (their file names and
# descriptions often give only the genus). The second pattern is the initials they add to the file name ("Lurdusaurus NT.jpg").
ARTISTS = re.compile(r"nobu ?tamura|bogdanov|dibgd|дибгд|богданов|abelov|totaldino|paleoneolitic|conty|joerim|mojcaj|funkmonk|paleocolour|"
                     r"arthurweasley|smokeybjb|seismicshrimp|tylwyth|levi (b\. )?mart|durbed|steveoc|debivort|cicchetti|fred ?wierum|"
                     r"sauroarchive|gast[oó]n cuello|jenskunstfreund|smithsonian.*matternes|roger witter|mauricio ant[oó]n|"
                     r"audrey\.?m\.?horn|petr menshikov|петр меньшиков|apokryltaros|stanton f|armin reindl|benwrops|bloopityboop", re.I)
INITIALS = re.compile(r"(\b|_|(?<=[a-z]))(NT|BW|DB|TD|LM|LMR|JWArtwork|SW)\d*\b")
BONES = re.compile(r"skull|fossil|holotype|paratype|syntype|specimen|\bjaw|mandib|maxilla|dentary|dentition|teeth|tooth|molar|scute|osteoderm|"
                   r"vertebra|\bbones?\b|\bmount|\bcasts?\b|skeleton|crani(um|al)|humer(us|i)\b|femur|femora|tibia|metatars|phalan|forelimb|"
                   r"hindlimb|pelvi|carapace|plastron|scale bars?|interpretive|line drawing|\bview\b|\bviews\b|\bCT\b", re.I)
ART = re.compile(r"\b(restoration|restored|reconstruction|reconstructed|reconstitu\w*|illustration|illustrated|drawing|drawn|pencil|painting|"
                 r"lithograph|engraving|watercolou?r|sketch|portrait|depict\w*|lineart|artwork|models?|sculpture|hunting|"
                 r"\w*recon?s?truc?t?tion|recreation|recreat\w*|dibujo|dessin|ilustra\w*|reconstru[cç]\w*|zeichnung|реконструкци\w*|рисунок)\b", re.I)


FIGURE = re.compile(r"scale bars?|\bviews?\b|interpretive|line drawings? of|\bdrawings? of the (holotype|skull|specimen)|\(cropped from fig", re.I)
BASED_ON = re.compile(r"\b(based|after|modelled|modeled|using|inferred|known|according to|found)\b.*?(?=[.;]|$)|\bfossil (site|elephant|mammal|reptile|bird|animal)\w*", re.I)


def img_kind(t, f):
    """Kind guessed from the file name and description; None when the text does not say (a living genus then gets `photo`).
    A drawing or reconstruction of BONES is a fossil figure, not a life restoration (owner, 2026-12-23), and "life" counts
    only in phrases such as "life restoration", never inside "wildlife". It is a guess: look at every picture before use."""
    name = re.sub(r"^File:|\.\w+$", "", t).replace("_", " ")
    desc = re.sub(r"<[^>]+>", "", f.get("ImageDescription") or "")
    if LIFE_SURE.search(name):
        return "life"
    if re.search(r"\bskeletal\b", name, re.I):
        return "skeletal"
    if BONES.search(name) and not re.search(r"\bheads?\b", name, re.I):
        return "fossil"  # the file name itself names bones
    artist = re.sub(r"<[^>]+>", "", f.get("Artist") or "").strip()
    if LIFE_SURE.search(desc):
        return "life"
    if (ARTISTS.search(artist) or INITIALS.search(name)) and not FIGURE.search(desc) and not re.search(
            r"\bskeletal\b|\bcasts?\b|\bmuseum|(drawing|reconstruction|restoration) of (the|a) (skull|skeleton|holotype)", desc, re.I) and not (
            BONES.search(desc[:60]) and not ART.search(desc[:60])):
        return "life"
    core = BASED_ON.sub(" ", desc)  # what the picture shows, without what it was drawn from
    art, bones = ART.search(name) or ART.search(core), BONES.search(core)
    if re.search(r"\bskeletal\b", core, re.I):
        return "skeletal"
    if bones and (FIGURE.search(core) or not art or bones.start() < 90):
        return "fossil"
    if re.search(r"photograph|exhibit|museum|on display|took the picture", desc, re.I) and not art:
        return None
    return "life" if art else None


def living(R, g):
    """True for living genera: listed by the Catalogue of Life harvest, or living in PBDB."""
    return g in R.get("col", {}) or (R["gen"].get(g) or {}).get("is_extant") == "extant"


def auto_images(R, g, maxn=None):
    """Suggested gallery: candidates named after the genus, not charts/maps/models, kind guessed from the text.
    At most max(15, number of species) images (owner, 2026-11-28: room for one picture per species)."""
    if maxn is None:
        maxn = max(15, len(species(R, g)))
    out = []
    for k, (t, f) in enumerate(files_of(R, g), 1):
        lic = f.get("LicenseShortName", "")
        if not re.match(r"(CC0|Public domain|CC BY(-SA)? \d|CC BY-SA \d|CC BY \d|PD)", lic, re.I) or "NC" in lic or "ND" in lic:
            continue
        if blocked(f, t):
            continue  # artists not used in the atlas (I8)
        if re.search(r"\.(mp3|ogg|oga|wav|flac|webm|ogv|midi?|opus|m4a|pdf|djvu)$", t, re.I):
            continue  # sound and video files of the Commons category are not images
        if BAD_IMG.search(t) or BAD_DESC.search(f.get("ImageDescription", "")) or (g.lower() not in (t + f.get("ImageDescription", "")).lower()
                                                                                      and f.get("source") != "iNaturalist"):
            continue
        kd = img_kind(t, f)
        if f.get("source") == "iNaturalist" or (not kd and living(R, g)):
            kd = "photo" if f.get("source") == "iNaturalist" or not kd else kd
        if kd:
            out.append((k, kd))
    # photographs before life restorations (owner, 2026-11-28); within each group Commons first,
    # iNaturalist photographs only fill what Commons lacks (owner, 2026-11-28)
    inat = {k for k, (t, f) in enumerate(files_of(R, g), 1) if f.get("source") == "iNaturalist"}
    order = sorted(out, key=lambda x: (x[1] != "photo", x[1] != "life", x[0] in inat))
    # up to 8 life restorations are kept whatever the number of fossil pictures (owner, 2026-12-23)
    first = [x for x in order if x[1] == "life"][:8] if not living(R, g) else []
    keep = set(first + [x for x in order if x not in first][:max(0, maxn - len(first))])
    return [x for x in order if x in keep]


def unsure_images(R, g):
    """Candidates that name the genus but whose text does not say what they show (kind None). Extinct genera only: they were
    dropped without a word before 2026-12-23, and one in six life restorations with them. Look at them on the contact sheet."""
    if living(R, g):
        return []
    return [(k, t) for k, (t, f) in enumerate(files_of(R, g), 1)
            if f.get("source") != "iNaturalist" and not blocked(f, t) and re.match(r"(CC0|Public domain|CC BY(-SA)? \d|PD)", f.get("LicenseShortName", ""), re.I)
            and not re.search(r"\.(mp3|ogg|oga|wav|flac|webm|ogv|midi?|opus|m4a|pdf|djvu|stl)$", t, re.I)
            and not BAD_IMG.search(t) and not BAD_DESC.search(f.get("ImageDescription", ""))
            and g.lower() in (t + f.get("ImageDescription", "")).lower() and not img_kind(t, f)]


def auto_original(R, g):
    """Index of the Wikipedia citation that looks like the naming paper (same first author and year as the authority)."""
    r, w = R["gen"].get(g, {}), R["wiki"].get(g, {})
    m = re.match(r"\(?([^\d]+?)\s(?:et al\.?\s|and .*?\s)?(\d{4})", r.get("taxon_attr") or "")
    if not m:
        return None
    who, yr = m.group(1).split()[0].lower(), m.group(2)
    for k, c in enumerate(w.get("cites", []), 1):
        a = (c.get("last1") or c.get("last") or c.get("author1") or c.get("authors") or c.get("vauthors") or "").lower()
        if yr in (c.get("year") or c.get("date") or "") and who[:5] in a:
            return k
    return None


def brief(R, g):
    """A short dossier: the facts an entry needs, for batch drafting."""
    r, w, s = R["gen"].get(g, {}), R["wiki"].get(g, {}), R["sil"].get(g)
    print(f"##### {g} | {r.get('taxon_attr')} | PBDB parent {r.get('parent_name')} / {r.get('family')} | "
          f"{r.get('early_interval')}–{r.get('late_interval', '')} {r.get('firstapp_max_ma')}–{r.get('lastapp_min_ma')} Ma | occ {r.get('n_occs')}")
    print("  ref:", (r.get("primary_reference") or "")[:220])
    print("  sp:", "; ".join(f"{x['name'].split()[-1]} {x['authority']}" for x in species(R, g)))
    print("  fm:", "; ".join(f"{f['formation']} ({f['country']}, {f['interval']}, {f['occurrences']})" for f in formations(R, g)[:4]))
    if w.get("missing"):
        print("  WIKI: none")
    else:
        t = w.get("text", "")
        tb = w.get("taxobox", {})
        print(f"  WIKI {w['title']} rev {w['revid']}{'' if w.get('about_genus') else ' (!not about genus)'} | type: {tb.get('type_species', '')[:80]}")
        sents = re.split(r"(?<=[.!?])\s+", re.sub(r"\n+", " ", t))
        lead = " ".join(sents[:6])
        print("  LEAD:", lead[:700])
        keys = re.compile(r"(\d(\.\d+)? ?(m|metres|meters|cm|kg|ft)\b|length|long\b|weigh|holotype|specimen|[A-Z]{2,}[ -]?[A-Z]*\s?\d{2,}|diet|ate|fed|prey|teeth)", re.I)
        extra = [x for x in sents[6:] if keys.search(x)][:10]
        print("  MORE:", " ".join(extra)[:1600])
        cs = [(k, c) for k, c in enumerate(w.get("cites", []), 1) if c.get("doi") or c.get("journal")]
        print(f"  ORIG? {auto_original(R, g)} | CITES:", " | ".join(f"[{k}] {(c.get('last1') or c.get('last') or c.get('author1') or c.get('authors') or '')[:14]} {(c.get('year') or c.get('date') or '')[:4]} {c.get('title', '')[:45]}"
                                     for k, c in cs[:9]))
    pp = R["papers"].get(g, [])
    if pp:
        print("  PAPERS:", " | ".join(f"[p{k}] {x.get('year')} {(x.get('authors') or '')[:16]} {x['title'][:60]}" for k, x in enumerate(pp[:5], 1)))
        if w.get("missing") or not w.get("about_genus"):
            print("  ABS p1:", (pp[0].get("abstract") or "")[:700])
    fl = files_of(R, g)
    print("  IMG auto:", " | ".join(f"{k}:{kd}:{fl[k - 1][0][5:40]}" for k, kd in auto_images(R, g)))
    if unsure_images(R, g):
        print("  IMG look (kind unknown, see the contact sheet):", " | ".join(f"{k}:{t[5:45]}" for k, t in unsure_images(R, g)))
    if s:
        print(f"  SIL: {s['matched']}{'' if s['genus_level'] else ' (relative)'} {s['license'].split('/')[-3:-1]}")


def cite_text(c):
    names = []
    for k in range(1, 30):
        last, first = c.get(f"last{k}") or (c.get("last") if k == 1 else None), c.get(f"first{k}") or (c.get("first") if k == 1 else None)
        if not last:
            break
        names.append(f"{last}, {first}" if first else last)
    who = "; ".join(names) or c.get("authors") or c.get("vauthors") or c.get("author1") or c.get("author") or ""
    year = c.get("year") or (re.search(r"\b(1[6-9]|20)\d\d\b", c.get("date") or "") or [""])[0]  # "November 1, 2002" -> 2002
    bits = [f"{who} {year}.".strip(), c.get("title", "").rstrip(".") + "."]
    if c.get("journal"):
        bits.append(c["journal"] + (f" {c['volume']}" if c.get("volume") else "") + (f"({c['issue']})" if c.get("issue") else "")
                    + (f": {c['pages']}" if c.get("pages") else "") + ".")
    elif c.get("publisher"):
        bits.append(c["publisher"] + ".")
    if c.get("doi"):
        bits.append(f"doi:{c['doi']}")
    return " ".join(b for b in bits if b and b != ".")


def license_url(f):
    u = f.get("LicenseUrl") or ""
    return u.replace("http://", "https://")


def image(files, n, kind, cap, artist=None):
    t, f = files[n - 1]
    return dict(kind=kind, file=t[5:], url=f["url"] if f.get("width", 0) <= 1600 else f["thumb"].replace("330px-", "960px-"),
                page=f["page"], artist=artist or f.get("Artist") or "Unknown (no author on the Commons page)",
                license=f.get("LicenseShortName", ""), license_url=license_url(f),
                date=(f.get("DateTimeOriginal") or "")[:10], caption=cap, width=f.get("width"), height=f.get("height"),
                review="unreviewed")


def addimg(R, vol, specs):
    """Add Commons candidates to existing entries: specs = ["Genus:n:kind:caption", ...]."""
    for spec in specs:
        g, n, kind, cap = spec.split(":", 3)
        p = ROOT / "entries" / vol / "genera" / f"{g}.yaml"
        e = yaml.safe_load(p.read_text())
        im = image(files_of(R, g), int(n), kind, cap)
        if blocked(im):
            print(f"refused {g} {n}: work by {blocked(im)} (data/blocked_artists.yaml)")
            continue
        if any(x["page"] == im["page"] for x in e.get("images") or []):
            continue
        e.setdefault("images", []).append(im)
        p.write_text(yaml.safe_dump(e, allow_unicode=True, sort_keys=False, width=120))
        print("added", g, n)


def addoa(vol, specs):
    """Add open-access article figures (data/raw/<vol>/oa_figures.json) to entries: specs = ["Genus:n:kind:caption"],
    n = number on the oa_<Genus> contact sheet. Follows CLAUDE.md I2 for article figures and lists the article
    as a literature source."""
    oa = json.loads((ROOT / "data/raw" / vol / "oa_figures.json").read_text())["figures"]
    for spec in specs:
        g, n, kind, cap = spec.split(":", 3)
        f = oa[g][int(n) - 1]
        p = ROOT / "entries" / vol / "genera" / f"{g}.yaml"
        e = yaml.safe_load(p.read_text())
        page = f"https://doi.org/{f['doi']}" if f.get("doi") else f"https://europepmc.org/article/PMC/{f['pmcid']}"
        if any(x.get("file") == f"{f['pmcid']} {f['label']}" for x in e.get("images") or []):
            continue
        lic = {"cc by": "CC BY 4.0", "cc0": "CC0"}.get((f.get("license") or "").lower(), f.get("license", ""))
        m = re.match(r"^(.*?)\.?\s(\d{4})\.\s", f.get("cite") or "")
        authors, year = (m.group(1), m.group(2)) if m else (f.get("cite", ""), "")
        journal = (f.get("cite") or "").rstrip(". ").split(". ")[-1]
        first = authors.split(",")[0].split()[0] if authors else ""
        short = f"{first}{' et al.' if authors.count(',') > 1 else ''} {year}".strip()
        e.setdefault("images", []).append(dict(
            kind=kind, file=f"{f['pmcid']} {f['label']}".strip(), url=f["img"], page=page,
            artist=f"{authors} ({journal}, {year})",
            license=lic, license_url="https://creativecommons.org/licenses/by/4.0/" if lic.startswith("CC BY") else "https://creativecommons.org/publicdomain/zero/1.0/",
            date=year, caption=f"{f['label']}, {short}: {cap}".strip(), width=None, height=None, review="unreviewed"))
        e["curation"].setdefault("notes", [])
        note = "Licence version of open-access figures recorded as CC BY 4.0 from Europe PMC's 'cc by'; check on the article page."
        if lic.startswith("CC BY") and note not in e["curation"]["notes"]:
            e["curation"]["notes"].append(note)
        if not any(f["pmcid"] in (x.get("text", "") + x.get("url", "")) for x in e["sources"]):
            e["sources"].insert(1, dict(kind="literature", text=f"{f['cite']} {f['pmcid']}.", url=page))
        p.write_text(yaml.safe_dump(e, allow_unicode=True, sort_keys=False, width=120))
        print("added", g, n)


def wiki_fits(w, attr="", epithets=()):
    """May the harvested article be cited for the genus? Not a disambiguation page or an article about something else
    (Diwali for Dipavali, a star for the dolphin Albireo), and not another genus of the same name (the butterfly
    Lycaena for the hyaena): then authors and year both differ from PBDB's (`attr`) and the article names none of the
    genus's species (`epithets`). Authors alone do not tell: the taxobox often gives those of the only species."""
    if not w or w.get("missing") or w.get("disambiguation") or not (w.get("taxobox") or w.get("about_genus")):
        return False
    a, text = (w.get("taxobox") or {}).get("authority", ""), w.get("text") or ""
    year, word = (lambda s: set(re.findall(r"\b1[789]\d\d\b|\b20\d\d\b", s))), (lambda s: {x.lower() for x in re.findall(r"[^\W\d_]{3,}", s)})
    other = year(a) and year(attr) and not year(a) & year(attr) and not word(a) & word(attr)
    return not (other and epithets and not any(re.search(rf"\b{re.escape(x)}\b", text) for x in epithets))


def write(R, vol, batch, force=False, raw_vol=None):
    """raw_vol: the harvest the data come from when it differs from the volume written to (a gap harvest such as
    aves9 writes genera into the volumes that hold their clades, rule G2)."""
    B = yaml.safe_load(pathlib.Path(batch).read_text()) if isinstance(batch, (str, pathlib.Path)) else batch
    out = ROOT / "entries" / vol / "genera"
    out.mkdir(parents=True, exist_ok=True)
    VV = vraw(raw_vol or vol)
    for g, h in B.items():
        h = dict(h or {})
        V = VV.get(g) or {}
        pending = []
        p = out / f"{g}.yaml"
        if p.exists() and not force:
            print(f"skip {g}: entry exists (use --force)")
            continue
        r, w = R["gen"].get(g, {}), R["wiki"].get(g, {})  # r is {} for genera PBDB does not list as valid
        cites = w.get("cites", [])
        sources = []
        if not r and V.get("authority") and not h.get("authority"):  # genus without PBDB record: authority of volume.json
            h["authority"] = V["authority"]["value"]
        if not r and not R.get("col", {}).get(g) and V.get("age") and h.get("first_ma") is None:  # age from the taxobox
            a = V["age"]
            h.update(first_ma=a["first_ma"], last_ma=a["last_ma"], early_interval=a["early"])
            h.setdefault("late_interval", a["late"])
            h.setdefault("age_note", f"Age from {a['source']}.")
        if h.get("first_ma") is None and V.get("age") and V["age"].get("first_ma") is not None and r.get("firstapp_max_ma") is None:
            a = V["age"]  # PBDB lists the genus without an age (a living genus without fossils): the volume.json age
            h.update(first_ma=a["first_ma"], last_ma=a["last_ma"], early_interval=a["early"])
            h.setdefault("late_interval", a["late"])
            h.setdefault("age_note", f"Age from {a['source']}.")
        if h.get("original"):
            sources.append(dict(kind="original", text=cite_text(cites[h["original"] - 1])))
        elif r.get("primary_reference") and not h.get("pbdb_ref_is_literature"):
            ref = re.sub(r"<[^>]+>", "", r["primary_reference"])
            # PBDB's reference is often a later faunal list: it is the naming work only when its year is the authority's
            named, refyears = re.findall(r"\d{4}", h.get("authority") or r.get("taxon_attr") or ""), re.findall(r"\b(?:1[789]|20)\d\d\b", ref)
            late = named and refyears and named[0] not in refyears[:2]
            sources.append(dict(kind="literature" if late else "original", text=ref))
        for k in h.get("literature", []):
            sources.append(dict(kind="literature", text=cite_text(cites[k - 1])))
        pp = R["papers"].get(g, [])
        for k in ([h["original_paper"]] if h.get("original_paper") else []) + h.get("papers", []):
            x = pp[k - 1]
            src = dict(kind="original" if k == h.get("original_paper") else "literature",
                       text=f"{x.get('authors', '').rstrip('.')} {x.get('year')}. {x['title'].rstrip('.')}. {x.get('journal', '')}."
                            + (f" doi:{x['doi']}" if x.get("doi") else ""))
            if x.get("doi"):
                src["url"] = f"https://doi.org/{x['doi']}"
            sources.insert(0, src) if src["kind"] == "original" else sources.append(src)
        if r:
          sources.append(dict(kind="database", text=f"Paleobiology Database — taxon and occurrence records for {g} (downloaded {R['pbdb_date']}).",
                              url=f"https://paleobiodb.org/classic/basicTaxonInfo?taxon_name={g}"))
        c = R.get("col", {}).get(g)
        if c:  # living genus listed by the Catalogue of Life (authority, species)
            sources.append(dict(kind="database", text=f"Catalogue of Life, latest release — {g} {c.get('authority', '')}".strip()
                                + f" and its accepted living species (downloaded {R['col_date']}).", url=c["url"]))
            h.setdefault("extant", True)
            if not r:
                h.setdefault("authority", col_authority(c.get("authority")).strip("()"))
                h.setdefault("first_ma", 0.0117); h.setdefault("last_ma", 0.0); h.setdefault("early_interval", "Holocene")
                h.setdefault("age_note", "Living genus without fossil occurrences in PBDB; shown from the Holocene to the present.")
                # no fossil record is normal for a living genus (owner, 2026-11-29): no curation note, no formation needed
        fits = wiki_fits(w, r.get("taxon_attr") or "", [x["name"].split()[-1] for x in species(R, g, None)] if r else ())
        if w and not w.get("missing") and not fits and "use_wiki" not in h:
            h.setdefault("notes", []).append(f"Wikipedia has no article on this genus that the harvest could find (“{w['title']}” is about something else).")
        if w and not w.get("missing") and h.get("use_wiki", fits):
            sources.append(dict(kind="encyclopedia", text=f"Wikipedia contributors. “{w['title']}”. English Wikipedia, revision {w['revid']}.",
                                url=f"https://en.wikipedia.org/w/index.php?title={w['title'].replace(' ', '_')}&oldid={w['revid']}"))
        keep = h.get("species")
        sp = h["species_manual"] if h.get("species_manual") else species(R, g, keep)  # species_manual: dicts, for genera without PBDB data
        ts = h.get("type_species") or ""
        if not sp and V.get("type_species"):  # no species list anywhere: at least the type species the source names
            sp = [dict(name=V["type_species"]["value"], authority="", first_ma=None, last_ma=None, interval="", reference="")]
        if not ts and V.get("type_species") and any(x["name"] == V["type_species"]["value"] for x in sp):
            ts = V["type_species"]["value"]
            h.setdefault("type_species_note", f"{V['type_species']['source'][0].upper()}{V['type_species']['source'][1:]}.")
        if not ts:  # from the taxobox of the fixed Wikipedia revision, else the only valid PBDB species
            tb = re.sub(r"\{\{[^}]*\}\}|'|\[|\]", "", (w.get("taxobox") or {}).get("type_species", "")).strip()
            if w.get("about_genus") and re.fullmatch(rf"{g} [a-z]+", tb) and any(x["name"] == tb for x in sp):
                ts = tb; h.setdefault("type_species_note", f"Taxobox of Wikipedia revision {w['revid']}.")
            elif len(sp) == 1:
                ts = sp[0]["name"]
                h.setdefault("type_species_note", "The only valid species listed by PBDB.")
        for s in sp:
            if s["name"] == ts or (not ts and len(sp) == 1):
                s["reference"] = "original description"
        fa, la = r.get("firstapp_max_ma"), r.get("lastapp_min_ma")
        early, late, nocc = r.get("early_interval"), r.get("late_interval", ""), int(r.get("n_occs") or 0)
        if keep is not None:  # ages and counts from the occurrences of the accepted species only
            rows = occs_of(R, g, keep, h.get("genus_level_occs", True))
            nocc = len(rows)
            if rows:
                old = max(rows, key=lambda p: float(p[10] or 0))
                fa, early = float(old[10]), old[8]
            if h.get("extant"):
                la, late = 0, "Holocene"
        if h.get("extant"):
            la = 0
        files = files_of(R, g)
        images = [image(files, n, kind, ", ".join(str(c) for c in cap), h.get("artists", {}).get(n))
                  for n, kind, *cap in h.get("images", [])]
        images = [i for i in images if not blocked(i)]  # artists not used in the atlas (I8)
        if not h.get("parent"):
            h["parent"], isd, pn = place(vol, V, r)
            h.setdefault("incertae_sedis", isd)
            h.setdefault("placement_note", pn)
            if isd:
                pending.append("placement")
        fms = h.get("formations") or [f for f in formations(R, g, keep, h.get("genus_level_occs", True))
                                       if not h.get("named_formations_only") or f["formation"] != "Unnamed unit"]
        auth = h.get("authority") or authority(r.get("taxon_attr")).strip("()")
        if auth and not re.search(r"\b(1[7-9]\d\d|20\d\d)\b", auth):  # a name without the year does not meet G4
            pending.append(f"authority year (the sources give only '{auth}')")
            auth = ""
        if not auth:
            pending.append("authority")
        if not ts:
            pending.append("type species")
        if not sp:
            pending.append("species list")
        if (fa if fa is not None else h.get("first_ma")) is None:
            pending.append("age")
            h.setdefault("age_note", "Age not yet established: no harvested source (PBDB, Catalogue of Life, Wikipedia) gives one (pending).")
        if not fms and not h.get("extant"):
            pending.append("geological formation")
        if not h.get("summary"):
            h["summary"] = auto_summary(g, V, h.get("extant"), early or h.get("early_interval", ""), late or h.get("late_interval", ""), fms)
            pending.append("summary written from the data alone; to be rewritten from the sources")
        for k in ("holotype", "material", "biology"):
            if not (h.get(k) or "").strip():
                pending.append(k)
        if not h.get("completeness"):
            pending.append("completeness")
        e = dict(name=g, rank="genus", parent=h["parent"], incertae_sedis=bool(h.get("incertae_sedis")),
                 placement_note=h.get("placement_note", ""), authority=auth,
                 type_species=ts, type_species_note=h.get("type_species_note", ""), summary=h["summary"])
        if h.get("extant"):  # set by hand: PBDB's flag is wrong for some fossil and ichno genera
            e["extant"] = True
        size = {"length_m": h.get("length_m")}
        if h.get("mass_kg"):
            size["mass_kg"] = h["mass_kg"]
        size["note"] = h.get("size_note", "")
        e.update(size=size,
                 age=dict(first_ma=fa if fa is not None else h.get("first_ma"), last_ma=la if la is not None else h.get("last_ma"),
                          early_interval=early or h.get("early_interval", ""),
                          late_interval=late if late != early else "",
                          pbdb_occurrences=nocc, note=h.get("age_note", "")),
                 species=sp, formations=fms,
                 fossil_material=dict(holotype=h.get("holotype") or "", material=h.get("material") or "",
                                      completeness=h.get("completeness") or "unknown", exceptional=h.get("exceptional", "")),
                 biology=h.get("biology") or "", images=images)
        s = R["sil"].get(g)
        if s and s.get("png") and not h.get("no_silhouette"):  # PhyloPic offers no raster for some images: nothing to download
            e["silhouette"] = dict(src=s["vector"] or s["png"], png=s["png"], page=s["page"], attribution=s["attribution"],
                                   license=s["license"], depicts=s.get("depicts") or s["matched"], matched=s["matched"],
                                   genus_level=s["genus_level"])
        if not sources and V.get("papers"):  # no database or encyclopedia record: the articles that name it
            for x in V["papers"][:3]:
                sources.append(dict(kind="literature", text=f"{(x.get('authors') or '').rstrip('.')} {x.get('year')}. {x['title'].rstrip('.')}."
                                    + (f" doi:{x['doi']}" if x.get("doi") else ""), **({"url": f"https://doi.org/{x['doi']}"} if x.get("doi") else {})))
        e["sources"] = sources
        notes = list(h.get("notes", []))
        for c in V.get("conflicts", []):
            notes.append(f"Sources disagree on validity: {c}.")
        if pending:
            notes.append("PENDING (not given by the harvested sources): " + "; ".join(pending) + ".")
        e["curation"] = dict(status="draft", origin="ai-draft", checked_by="", checked_on="", notes=notes, reviews=[])
        p.write_text(yaml.safe_dump(e, allow_unicode=True, sort_keys=False, width=120))
        print("wrote", p.relative_to(ROOT))


def card(vol, names):
    """Compact genus records of volume.json, for drafting with few tokens."""
    VV = vraw(vol)
    for g in names:
        V = VV.get(g)
        if not V:
            print(f"##### {g}: not in volume.json")
            continue
        a, au, ts = V.get("age") or {}, V.get("authority") or {}, V.get("type_species") or {}
        print(f"##### {g} | {'living' if V['extant'] else 'extinct'} | {au.get('value', '?')} | type {ts.get('value', '?')} | "
              f"{a.get('early', '')}–{a.get('late', '')} {a.get('first_ma')}–{a.get('last_ma')} Ma ({a.get('source', 'no age')}) | "
              f"sources {','.join(V['sources'])} | GAPS {','.join(V['gaps']) or 'none'}")
        print("  placement:", json.dumps(V["placement"], ensure_ascii=False), "| conflicts:", "; ".join(V["conflicts"]) or "none")
        print("  sp:", "; ".join(f"{x['name'].split()[-1]} {x['authority']}" for x in V["species"][:30]))
        print("  fm:", "; ".join(f"{f['formation']} ({f['country']}, {f['interval']}, {f['n']})" for f in V["formations"][:5]))
        if V.get("distribution"):
            print("  dist:", ",".join(V["distribution"]["countries"][:40]))
        wk = V.get("wikipedia")
        if wk:
            print(f"  WIKI {wk['title']} rev {wk['revid']} | ORIG? {wk['original_guess']}")
            print("  LEAD:", wk["lead"][:700])
            print("  MORE:", wk["facts"][:1200])
            print("  CITES:", " | ".join(f"[{c['n']}] {c['who'][:14]} {c['year']} {c['title'][:45]}" for c in V["citations"][:9]))
        elif V.get("pbdb_reference"):
            print("  PBDB ref:", V["pbdb_reference"][:220])
        if V["papers"]:
            print("  PAPERS:", " | ".join(f"[p{x['n']}] {x['year']} {x['authors'][:16]} {x['title'][:60]}" for x in V["papers"][:5]))
            for x in V["papers"][:2]:
                if x.get("abstract"):
                    print(f"  ABS p{x['n']}:", x["abstract"][:600])
        im = V["images"]
        print(f"  IMG {im['candidates']} candidates; auto:", " | ".join(f"{k}:{kd}:{t[:30]}" for k, kd, t in im["suggested"]))
        if im.get("unsure"):
            print("  IMG look (kind unknown, see the contact sheet):", " | ".join(f"{k}:{t[:40]}" for k, t in im["unsure"]))
        if V.get("silhouette"):
            print(f"  SIL: {V['silhouette']['matched']}{'' if V['silhouette']['genus_level'] else ' (relative)'}")


def todo(vol):
    """Valid genera of volume.json that have no entry in any volume yet."""
    have = {p.stem for p in (ROOT / "entries").glob("*/genera/*.yaml")}
    return sorted(g for g in vraw(vol) if g not in have)


def fill(R, vol, names=None):
    """Write every remaining valid genus from the data alone (owner, 2026-12-02): authority, ages, species, formations,
    sources, suggested images and silhouette come from the raw data; the prose fields stay pending."""
    VV = vraw(vol)
    batch = {}
    for g in names or todo(vol):
        V = VV.get(g) or {}
        orig = (V.get("wikipedia") or {}).get("original_guess")
        h = dict(images=[[k, kd, g] for k, kd, _ in (V.get("images") or {}).get("suggested", [])[:6]],
                 literature=[c["n"] for c in V.get("citations", []) if c.get("doi") and c["n"] != orig][:4],
                 size_note="No size given in the harvested sources (pending).")
        if orig and not R["gen"].get(g, {}).get("primary_reference"):
            h["original"] = orig
        if V.get("extant"):
            h["extant"] = True
        batch[g] = h
    write(R, vol, batch)
    print(f"fill: {len(batch)} entries written from the data alone")


def synonyms(R, vol, extra=None):
    """Add to excluded.yaml the genus names PBDB treats as junior synonyms (or that the batch lists in `extra`:
    {name: [senior genus, source text]}) whose senior genus already has an entry in this volume."""
    exp = ROOT / "entries" / vol / "excluded.yaml"
    ex = yaml.safe_load(exp.read_text()) or []
    have = {x["name"] for x in ex}
    entries = {p.stem for p in (ROOT / "entries" / vol / "genera").glob("*.yaml")}
    added = []
    for g, r in sorted(R["gen"].items()):
        if g in have or g in entries or r.get("flags"):
            continue
        if r.get("difference") in ("subjective synonym of", "objective synonym of") and r.get("accepted_name") in entries:
            ex.append(dict(name=g, author=r.get("taxon_attr", ""), status="junior synonym",
                           ref=f"{r['difference'].capitalize()} {r['accepted_name']} (Paleobiology Database taxonomy, downloaded {R['pbdb_date']})",
                           source="Paleobiology Database", parent=r["accepted_name"],
                           placement="the senior synonym named by PBDB"))
            added.append(g)
    for g, (senior, src) in (extra or {}).items():
        if g not in have and g not in added and senior in entries:
            r = R["gen"].get(g, {})
            ex.append(dict(name=g, author=r.get("taxon_attr", ""), status="junior synonym", ref=src,
                           source="English Wikipedia", parent=senior, placement="the senior synonym named in the source"))
            added.append(g)
    exp.write_text(yaml.safe_dump(ex, allow_unicode=True, sort_keys=False, width=120))
    print("excluded:", ", ".join(added) or "none")


if __name__ == "__main__":
    vol, cmd, *rest = sys.argv[1:]
    R = raw(vol)
    if cmd == "brief":
        for g in rest:
            brief(R, g)
    elif cmd == "dossier":
        for g in rest:
            dossier(R, g)
    elif cmd == "addoa":
        addoa(vol, rest)
    elif cmd == "addimg":
        addimg(R, vol, rest)
    elif cmd == "synonyms":
        synonyms(R, vol, yaml.safe_load(pathlib.Path(rest[0]).read_text()) if rest else None)
    elif cmd == "write":
        write(R, vol, rest[0], force="--force" in rest)
    elif cmd == "card":
        card(vol, rest)
    elif cmd == "todo":
        print(" ".join(todo(vol)))
    elif cmd == "fill":
        fill(R, vol, rest or None)

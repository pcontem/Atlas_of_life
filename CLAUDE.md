# Atlas of Life — instructions for Claude

Read this file in full before any change. It is the project's contract: if a request conflicts
with it, say so and ask before going ahead.

## 1. What this project is

A visual, fully sourced encyclopedia of **life on Earth** (no fictional or built worlds), organised
as a tree of life. It is built volume by volume. **Pterosauria is the pilot volume.**

**Pterosauria is consolidated first** (`python3 scripts/validate.py --strict`), but the phase rule that
blocked new groups until then was removed on 2026-11-16 (owner): clade entries for the whole tree may be
drafted now (§4.2b). New genus volumes are still planned one at a time.

The website language is **English**. Conversation with the owner may be in Portuguese.
The word for a page about a taxon is **entry** (never "ficha").

## 2. Repository map

| Path | What it is | Edit by hand? |
|---|---|---|
| `entries/<volume>/genera/<Genus>.yaml` | one genus entry | **yes — source of truth** |
| `entries/<volume>/clades/<id>.yaml` | one clade entry | **yes — source of truth** |
| `entries/tree/clades/<id>.yaml` | clade entry for a group of the tree backbone (outside the volumes) | **yes** |
| `entries/<volume>/excluded.yaml` | names left out (nomina dubia etc.) and why | yes |
| `entries/formations/<id>.yaml` | one geological formation (a place in Biota mode), shared by all volumes | **yes** (prose); PBDB fields via script |
| `entries/home.yaml` | the start page ("Life on Earth"): intro text, sources, group pictures with credits | yes |
| `entries/pages/<node>.yaml` | **group page** in the start page's layout for one tree node (lead, intro, hero, subgroup cards, sources), drawn on top of that node's entry; pictures filled by `scripts/fetch/page_media.py` (media-fetch.yml) | yes |
| `entries/<volume>/_volume.yaml` | volume root clade and where it attaches to the tree | rarely |
| `data/tree/backbone.json` | tree-of-life nodes that are not entries yet | rarely |
| `data/raw/` | downloads from PBDB, Wikipedia, Commons, PhyloPic (provenance); `timescale/` = ICS chart v2024/12 via PBDB | **never** |
| `scripts/build.py` | entries → `site/data.json` + `site/life.json` | code |
| `scripts/validate.py` | checks the rules in §4 | code |
| `scripts/fmt.py` | canonical YAML layout | code |
| `scripts/entries_io.py`, `tests/test_entries_io.py` | fast reader of the entry files, with a cache keyed by content (`.cache/`, not in git; safe to delete): **every script that reads all the entries uses its `load`**, never `yaml.safe_load` | code |
| `scripts/paleo_points.py` | keeps the reconstructed formation positions in step with the entries | code |
| `scripts/make_formations.py` | creates/refreshes formation entries from genus entries + PBDB collections; links genera to them | code |
| `data/raw/paleomaps/` | Merdith et al. 2021 coastlines per time step + reconstructed formation positions (GPlates Web Service) | **never** |
| `scripts/legacy/` | prototype code, kept for history | never |
| `site/` | the static website (`index.html`, `css/`, `js/`, `vendor/`) | code |
| `site/data.json`, `site/life.json`, `site/g/*.json`, `site/paleo/*.json` | **generated** by build.py: the index every view loads, the tree, one full genus entry per file (loaded on demand), the maps | **never** |
| `site/img/`, `site/sil/` | images and silhouettes — **not in main**: they live on the branch `media` (one commit, replaced on each update) | via `scripts/media.py` |
| `media/manifest.json` | path, size, sha256 and volume of every media file (the validator checks against it) | via `scripts/media.py` |
| `media/config.json` | `base_url`: public address of the Cloudflare R2 bucket that serves the images (empty = published with the site) | yes, rarely |
| `data/blocked_artists.yaml`, `scripts/blocklist.py`, `tests/test_blocklist.py` | artists whose work is never used (I8), read by the validator, the drafting, triage and harvest scripts | yaml yes; rest code |
| `scripts/media.py` | `pull` the images into site/, `push` new ones (makes 240-px thumbnails, updates the manifest), `sync` them to R2 | code |
| `scripts/fetch/` | `pbdb.py`, `gplates.py`: download fresh PBDB and GPlates data (run by the data-refresh workflow); `harvest.py`: raw material for a new genus volume (run by `harvest.yml`) | code |
| `scripts/fetch/census.py`, `data/census/sources.yaml` | **census** of a group's genera against PBDB, English Wikipedia and recent literature (run by `census.yml`); the yaml says which PBDB taxon, Wikipedia categories and search words each group uses | code; yaml yes |
| `data/raw/census/<group>/census_<date>.{json,md}` | result of a census: genera missing from the atlas, entries no source confirms, literature leads | **never** |
| `tests/test_census.py` | offline tests of the census (fake network answers); run by `check.yml` | code |
| `scripts/fetch/gbif.py`, `scripts/distribution.py`, `tests/test_gbif.py` | present-day distribution of the living genera: GBIF occurrence counts per country (`gbif.yml`, on demand and monthly) → `data/raw/gbif/`; `distribution.py` writes the entries' `distribution` block; offline tests | code |
| `scripts/make_worldmap.py`, `site/world.json` | country outlines (Natural Earth 1:50m via the npm package `world-atlas`, public domain; ISO alpha-2 in `properties.c`) for the present-day distribution map on genus pages; regenerate only to change the outlines | code; json never |
| `scripts/fetch/atlas.py`, `tests/test_atlas.py`, `data/raw/atlas_request.json` | **one command for a new volume**: census (PBDB, GBIF, COL, Wikipedia) → triage → collection → `data/raw/<vol>/volume.json` (run by `atlas.yml`); offline tests | code; request yes |
| `scripts/fetch/coverage.py`, `tests/test_coverage.py`, `data/raw/coverage_request.json`, `data/raw/coverage/<tag>/` | **coverage check** of a clade larger than a volume: lineages complete / partial / missing across all volumes and the atlas.yml requests that fill them (run by `coverage.yml`) | code; request yes; reports **never** |
| `scripts/fetch/living.py`, `tests/test_living.py` | living genera for the harvest (Catalogue of Life names, iNaturalist photos) and its offline tests | code |
| `tools/triage/atlas-image-picker.html` | image triage page ("Atlas image picker"; `data/triage/*.json` is regenerated by `build.py`): the owner classifies candidate images with buttons and sends the choices to GitHub ([README](tools/triage/README.md)) | code |
| `data/triage/<volume>.json`, `data/triage/<volume>_decisions/*.json` | candidates for the triage page (generated by `scripts/triage_data.py`); the choices sent from it, one file per send | candidates never; decisions only via the page |
| `scripts/apply_triage.py` | applies the triage decisions to the genus entries (run by `.github/workflows/triage-apply.yml`, which also fetches the images and opens a PR) | code |
| `tests/screenshots.py` | visual smoke test of every view | code |
| `docs/CONSOLIDATION.md` | generated to-do list (`validate.py --report`) | never |
| `docs/DECISIONS.md` | log of project decisions and why | yes, append only |
| `docs/QUEUE.md` | ordered work list of the GENERAL clades of the tree still to write (entry only; the rest is in QUEUE_GENERA.md); **start here when the owner says “continue the queue” of the tree clades** (generated by `scripts/queue.py`, order set in `docs/queue_priority.txt`) | never (edit `queue_priority.txt`) |
| `docs/QUEUE_GENERA.md` | production units of the tree outline: a less inclusive clade written together with all its genera (same generator, `UNIT_MAX` = 30); use it for groups that have no volume yet (inside a volume, use REGISTRY.md) | never |
| `docs/REGISTRY.md`, `data/registry.json` | **central entry registry**: every genus and clade entry with its content level (full / partial / thin) and review status, per-volume summary, and the ordered **NEXT** work units (genera to write, thin drafts to rewrite, partial entries to complete, images, scope checks); **start here when the owner says “continue” or “next” for work inside a volume** (generated by `scripts/registry.py`, which `build.py` runs) | never |
| `data/census/not_written.yaml` | harvested names that get neither an entry nor an `excluded.yaml` item (misspelling, ichnotaxon, other volume, no source), with the reason; `registry.py` keeps them out of NEXT | yes |
| `data/census/scope.yaml` | the owner's list of invertebrate groups written whole (`all`) or as a selection (`selected`), living and extinct apart, with their sizes (§4.11) | yes, owner's decision |
| `scripts/deferred.py`, `data/census/selected/<volume>.yaml`, `tests/test_deferred.py` | **selective volumes** (§4.11): scope of the volume and the genera chosen, each with its reason; the script reviews what was left out, lists the deferred genera and writes the atlas.yml requests that collect the selection (`pick`) or all the rest (`complete`) | yaml yes; rest code |
| `docs/NEXT.md` | hand-written notes per volume: why genera were left out, open questions for the owner | yes |
| `docs/TREE_REVIEW.md` | every change made to the tree backbone in a taxonomy review, and the cases kept against PBDB | yes |

Site code, one file per view: `js/core.js` (state, routing), `sidebar.js`, `entry-genus.js`
(incl. size diagram), `entry-clade.js`, `index-search.js`, `explore.js` (Explore mode), `pages.js`
(excluded, about), `tree-of-life.js`, `biota.js` (Biota mode), `entry-formation.js` (formation entries), `home.js` (start page), `main.js` (start-up, must load last). Plain scripts sharing
global scope, no bundler.

## 3. Golden rules

1. **Every fact has a source** listed in the entry's `sources`. If you cannot source it, leave it out.
2. **Never invent.** Not a date, a measurement, a specimen number, an author or a type species.
   If a value is uncertain, write that in the matching `note` field and add a curation note.
3. **No AI-generated images**, ever. Only photographs and published, credited paleoart (§4.4).
4. **Own words.** Paraphrase sources; never copy sentences. Quote at most a short phrase, in quotes.
5. **The genus is the unit.** One entry per valid genus; species are listed inside it. Only exception: hyperdiverse
   invertebrate groups whose genera look alike, written as a selection (§4.11).
6. **Only valid taxa.** Nomina dubia, nuda and inquirenda go to
   `excluded.yaml`, never into the tree.
7. **Generated files are not edited.** Change the entry, then run `build.py`.
8. **Small steps.** One request = one focused change = one commit.

## 4. Entry rules

Rule codes match the messages of `scripts/validate.py`.
**E** = error (must pass on every commit). **S** = consolidation rule (may fail while an entry is a
`draft`; must pass for the volume to be consolidated). **M** = manual rule (not checkable by the
script; check it yourself when you touch the entry).

### 4.1 Genus entry — fields and rules

```yaml
name: Pteranodon                  # G1 E  = file name; unique in the atlas; not in excluded.yaml
rank: genus                       # G1 E
parent: pteranodontia             # G2 E  id of the most exclusive clade with consensus support
incertae_sedis: false             # G3 E  true when placement below `parent` is disputed
placement_note: ''                # G3 E  required if incertae_sedis: which analyses disagree
authority: Marsh 1876             # G4 E  "Author(s) year", as in PBDB / original description · S: '' while pending (2026-12-02)
pbdb_name: Fordonia               #       optional: only when the name was replaced (junior homonym) and PBDB still files the genus under the old one
type_species: Pteranodon longiceps  # G5 E belongs to the genus · S: present (may be '' while pending, owner 2026-12-02), in species list and verified
type_species_note: ''             # G5    how it was established if not from PBDB; empty = PBDB
summary: One sentence.            # G7 E  non-empty · S: one sentence, ends with ".", ≤170 chars
extant: false                     #       true for living genera (PBDB is_extant); makes its clades "living"
size:
  wingspan_m: [3.8, 7.6]          # G8 E  [min, max] in metres (same value twice if one estimate); the measure
                                  #       is the volume's size_measure: wingspan_m (Pterosauria) or length_m
  mass_kg: null                   # G8 E  optional [min, max] in kg, only when published
  note: Females about 3.8 m; ...  # G8 S  required when the measure is null (say why unknown)
spotlight:                        # P1 E optional; Genus spotlight (owner, 2026-12-09), filled by the AI pass
  oddity: 1                       #       0 ordinary · 1 one notable trait · 2 body plan unusual for its clade · 3 iconic strangeness
  oddity_why: Crest of ...        #       one line; required for 2 and 3
  size_rank: 2                    #       0 ordinary · 1 large/small for its family · 2 extreme in its group · 3 recognised record
  size_rank_why: Largest ...      #       one line; required for 2 and 3
  override: ''                    #       boost (always interesting) | hide (never in the spotlight) — owner only
age:
  first_ma: 89.8                  # G9 E  first_ma ≥ last_ma > 0 (0 for living or Holocene genera) · S: both null while pending, with age.note
  last_ma: 72.2
  early_interval: Coniacian       # G9 E  ICS stage/age names
  late_interval: Campanian
  pbdb_occurrences: 43            # G9 E  if 0, age.note must say where the age comes from
  note: ''
species:                          # G6 S  at least the type species
- name: Pteranodon longiceps      # G6 E  starts with the genus name
  authority: (Marsh 1876)         # G6 E  has a year; parentheses = original genus differed
  first_ma: 85.7                  #       may be null
  last_ma: 72.2
  interval: Santonian–Campanian
  reference: original description
formations:                       # G10 E each item with formation and country; S: at least one. May be empty while drafting if curation.notes says why (owner, 2026-11-21); a living genus with no PBDB occurrence needs none (no fossil record is normal, owner 2026-11-29)
- formation: Niobrara
  group: Colorado
  members: [Smoky Hill Chalk]
  country: United States
  regions: [Kansas]
  interval: Coniacian–Santonian
  occurrences: 25                 #       PBDB occurrence count, null if not from PBDB
  ma: [83.6, 89.8]
distribution:                     # D1 E living genera only (extant: true); D2 S every living genus has one (owner, 2026-11-29)
  summary: ''                     #       own words, sourced (Wikipedia "Distribution" section, literature); may be empty
  countries: [CA, MX, US]         # D1 E  ISO 3166 codes; from GBIF by scripts/distribution.py (see §7)
  introduced: []                  # D1 E  subset of countries where most records are flagged introduced/naturalised
  records: 123456                 #       GBIF records counted (human and machine observations)
  gbif_key: 2498                  #       GBIF backbone key; the GBIF database source is required with it
  basis: GBIF occurrence records per country, wild records only ... # D1 E
  note: ''                        # D1 E  required when countries is empty (why: no GBIF match, ...)
fossil_material:                  # G11 S holotype and material non-empty ('' while pending, 2026-12-02)
  holotype: YPM 1117 skull (P. longiceps) — Smoky Hill Chalk, Niobrara Formation, Kansas.
  material: About 1,200 specimens, ...
  completeness: multiple          # G11 E complete | near-complete | partial | fragmentary | multiple · S: unknown (pending)
  exceptional: ''                 #       soft tissue, gut contents, eggs... ('' if none)
biology: Diet, locomotion, ...    # G12 S non-empty ('' while pending); only what the sources support
images: [...]                     # §4.4
silhouette: {...}                 # §4.4
sources: [...]                    # §4.5
curation:                         # §4.6
  status: draft
  origin: ai-draft
  checked_by: ''
  checked_on: ''
  notes: []
  reviews: []
```

Completeness scale (G11): **complete** = whole skeleton incl. skull; **near-complete** = most of
skeleton incl. skull; **partial** = substantial part of one individual; **fragmentary** = isolated
bones or a few pieces; **multiple** = many individuals that together cover the skeleton.

Manual rules for genera:
- **M1 Validity.** A genus is valid if PBDB or the most recent revision treats it as valid. If recent
  literature sinks it, move it to `excluded.yaml` (status `junior synonym` or `nomen dubium`) with
  the reference.
- **M2 Placement.** `parent` is the most exclusive clade on which recent analyses agree. If they
  disagree, place the genus in the deepest clade they share, set `incertae_sedis: true` and explain
  in `placement_note` (name the conflicting analyses).
- **M3 Species list.** Only valid species of the genus. Species moved to another genus are not
  listed here (the other genus lists them).
- **M4 Size.** Each volume names its measure in `_volume.yaml` (`size_measure`): pterosaurs use
  wingspan (`wingspan_m`), other groups total body length (`length_m`), plus `mass_kg` when a published
  estimate exists. Give the range of adult estimates from the sources; `size.note` says which
  specimens/sexes/methods. Juveniles are not used for the range.
- **M5 Ages.** From PBDB occurrences when possible. Otherwise use the ICS boundaries of the stage
  named in the description and say so in `age.note`.

### 4.2 Clade entry

```yaml
id: tapejaridae          # C1 E  lowercase = file name
name: Tapejaridae
rank: clade              # C1 E
taxon_rank: family       # C4 E  Linnaean rank from PBDB/literature, or "unranked clade"
taxon_rank_source: ...   # C4 E
parent: azhdarchoidea    # C1 E  clade of the same volume; null only for the volume root
wikipedia: Tapejaridae   # article title used as a source (may differ from the clade name)
summary: One sentence.   # C2 E
diagnosis:               # C2 E  at least two features that define the group
- ...
notes: Classification debates, size range, notable members.
sources: [...]           # S1 E, S2 S (needs primary literature)
curation: {...}          # Q1
```
- **C3 E** Parent chains reach the root without loops; every clade contains at least one genus (genus
  entries, or genus nodes of `backbone.json` still waiting for their entry while a volume is being written).
- A volume clade is shown as living when any genus below it is living (`extant: true`, or a living genus node of
  the backbone), otherwise as extinct. While a volume still has backbone genera without entries, its clade pages
  use the tree-outline layout (§4.2b); when a genus entry is written, its backbone node is removed (G1).
- **C4 E** `taxon_rank` (family, superfamily, suborder, order… or `unranked clade`) with
  `taxon_rank_source` (PBDB taxonomy or a publication). (The Timeline resolution menu that used it was removed on 2026-12-20.)
- **M6** Clades are only created when needed to place genera with consensus; no empty ranks.
- **T1 E (volumes too, owner 2026-12-04)** No informal groupings as clade entries ("X of uncertain position",
  "Basal X", "Early X", "Other X", "X and relatives", working groups): a genus whose place inside the volume's real clade is
  unknown takes that clade as `parent` (a volume clade, or the volume's `attach_to` clade) with `incertae_sedis: true` and a
  `placement_note`; an excluded name may take the `attach_to` clade as `parent` too. Clade names are in English (L1 E).
  `validate.py` rejects both.
- **T2 S (owner 2026-12-04)** A family-group clade (-idae, -inae, -oidea) holds its type genus whenever both are in the atlas:
  the name is founded on that genus (ICZN). `validate.py` warns when it finds a genus named like the stem outside the clade
  (look-alikes such as Picidae / *Pica* are warned too: ignore them). A volume may attach to a clade of another volume
  (Testudinata hangs from Pantestudines of the Archosauromorpha volume). A volume whose groups belong to different branches gives
  `attach_to` as a map: a node per root clade, a `default`, and the nodes in which `genera` sit directly (`scripts/attach.py`, 2027-01-01).

### 4.2b Clade entries for the tree backbone (`entries/tree/clades/<id>.yaml`)

Groups of the tree of life outside the volumes (from Life to Avemetatarsalia, mammals, plants…) get the same
full clade entry as §4.2. The tree structure stays in `data/tree/backbone.json`: `id` must be a clade node
there and `parent` that node's parent (C1); the site keeps the backbone's display name (with its English
gloss, e.g. "Metazoa (animals)") and shows the entry's content. Informal groupings of the backbone ("Basal
X", "Uncertain position", "X and Y" pairs of families) get **no** entry.
- Sources: a fixed English Wikipedia revision (S3) and, for S2, the publication that named the group or a
  key phylogenetic study, taken from the PBDB record (`primary_reference`, kind `original` when it is the
  naming work of the authority, otherwise `literature`) or from the citations of that Wikipedia revision
  (author, year, title, journal, DOI copied from the citation, never from memory).
- `taxon_rank` from PBDB when its record is the same taxon (check rank and parent: PBDB homonyms exist, e.g.
  the spider genus *Archaea*); otherwise `unranked clade` with the source that treats it as a clade.
- PBDB first-appearance ages of high-level groups include doubtful records; do not quote them as facts.
- Raw material: `data/raw/tree/clade_sources_<date>.json` (backbone clades, Wikipedia titles and revisions,
  PBDB records, article texts) and `clade_refs_<date>.json` (citations per revision).

### 4.3 Excluded names (`excluded.yaml`)

`name`, `author`, `status` (X1 E: `nomen dubium | nomen nudum | nomen inquirendum |
junior synonym`), `ref` (the publication that established the status) and/or `source`,
`parent` (X2 E: the clade id or genus of the volume where the name belongs — the genus for a
species of a valid genus, otherwise the deepest atlas group among its PBDB parent taxa) and
`placement` (how the parent was chosen).
Only real, published names whose validity is rejected go here. Misspellings, duplicates and
vernacular forms are simply corrected in the entries and **not** listed.

### 4.4 Images

Each genus has a **gallery**: any number of images per kind up to 15, or up to the number of its species when that is larger, so every species can have a picture (I1 E, owner 2026-11-28), never the same
Commons file twice. Kinds: `photo` (photograph of a living animal — living genera only), `life` (life restoration), `fossil` (photo of the actual fossil, a
cast or a mount, or a scientific figure of the specimen), `skeletal` (skeletal reconstruction).
A drawing, engraving or labelled figure of bones is `fossil` (`skeletal` when it reconstructs the skeleton or skull), never
`life`: `life` shows the animal with its body covering (owner, 2026-12-23; `img_kind` only guesses, check the picture).
A picture whose text does not say what it shows is not dropped: `draft_genera.py` lists it under "IMG look", to be judged on the
contact sheet (an extinct genus often has only a restoration named after it, such as "Lurdusaurus NT.jpg").
The site shows one tab per kind with thumbnails. Museum models and sculptures are kept (owner, 2026-12-23): `life` when they show
the living animal, `skeletal` when they are a sculpted, replica or reconstructed skeleton (a specimen, its cast or its mount stays
`fossil`). Not accepted at all: theme-park statues, stamps, posters, pre-1950 restorations, maps, faunal or size
comparison charts, AI-generated images, and photos of other taxa.

- **I2 E** Every image has `url`, `page`, `artist`, `license`, `caption`. `page` is the Wikimedia
  Commons file page, the iNaturalist photo page `https://www.inaturalist.org/photos/<id>` (photographs of living
  genera, owner 2026-11-28; only photos whose own licence is CC0, CC BY or CC BY-SA, version 4.0 on iNaturalist),
  or `https://doi.org/<doi>` for a figure from an open-access article (then
  `file` = `<PMCID> <figure label>`, `artist` = the article's authors with journal and year, the
  caption starts with the figure label and short citation, and the article is also listed in the
  genus `sources` as `literature`). If Commons names no author, write `Unknown (...)` and why.
- **I3 E** Allowed licences: CC0, public domain, CC BY, CC BY-SA (any version, including national ports such as CC BY 2.5 AR).
  Non-commercial (CC BY-NC*) is tolerated only for PhyloPic silhouettes and is an **S** issue to
  replace. No-derivatives (ND) and "all rights reserved" are never allowed.
- **I4** `review`: `unreviewed | accepted | outdated`. **S:** every `life` image must be `accepted`.
  A life restoration is `accepted` only when it matches current knowledge. General criteria (every
  group): anatomy and proportions consistent with the known material; body covering agrees with the
  evidence for the group; soft structures (crests, sails, membranes…) supported or clearly
  speculative; posture agrees with current understanding; no features contradicted by the sources.
  Group-specific points live in each volume's `_volume.yaml` under `restoration_checks` (Pterosauria:
  pycnofibres; wing membrane reaching the ankle; crest, teeth and skull matching the genus); a new
  volume adds its own list. Claude may propose a verdict with reasons;
  the owner decides. Mark replaced or contradicted art `outdated` and look for a better one.
- **I5 E** The image is in the media store: its `local` path under `site/` is listed in
  `media/manifest.json` (gallery images:
  `img/gallery/<Genus>_<nnn>.webp`, max 800 px, or `<Genus>_oa_<n>.webp`, max 1000 px for
  article figures with small labels; WebP) or, for the original main images,
  `site/img/<Genus>_<kind>.webp`; silhouettes in `site/sil/<phylopic-uuid>.webp`; every image also
  gets a 240-px copy in `site/img/thumb/…` for lists, cards and maps). The site never loads remote
  images. **Adding images:** `python3 scripts/media.py pull` (so site/ has all current images), put
  the new files in site/img, reference them in the entry, `python3 scripts/media.py push` (thumbnails,
  manifest, media branch), then commit the entry and `media/manifest.json` as usual.
- **Image triage page** (`tools/triage/atlas-image-picker.html`, owner, 2026-11-19; renamed from `index.html` 2026-11-22): the usual way to choose images. The owner's choices
  arrive as `data/triage/<volume>_decisions/*.json` on a `triage/…` branch; `triage-apply.yml` applies them and opens
  a PR. They count as the visual check below. When a request mentions images chosen there, do not re-select them. The review row of an image already in an entry can also change its kind or remove it (misidentified images; `retype` / `remove` in the decision file, owner, 2026-11-28).
- Finding images: Commons categories `Category:<Genus>` and its sub-categories ("… fossils",
  "… life restorations", "… skeletal mounts", "… skulls"); every candidate is checked visually
  before it is added (keep a contact sheet), and gets `review: unreviewed`. Second source:
  figures of CC BY / CC0 open-access articles found through Europe PMC (article licence checked
  per article; captions screened to drop phylogenies, maps, charts, CT renderings, schematic
  comparisons and figures of other taxa).
- **I6 S** Every genus has at least one image.
- **Representative picture** (owner, 2026-11-28): wherever one picture stands for a genus (index record, spotlight, tree,
  cards, clade subgroups, Biota and formation lists) a `photo` comes before a `life` restoration (`genus_index` in
  `build.py`, `repImg` in `core.js`); `draft_genera.py` also suggests photographs before the other kinds (at most max(15, species) suggestions).
- **I7 E** `external`: artwork that may not be copied (e.g. DeviantArt, ArtStation, personal
  sites, journal figures under restrictive licences) is only **linked**, never downloaded:
  `kind`, `title`, `artist`, `site`, `url` (https, the artwork's own page), `accessed`
  (YYYY-MM-DD), `review` (same scale as I4). Max 6 per genus; shown under the gallery as
  "More reconstructions elsewhere". No permission requests: anything that would need one is a link.
- **I8 E Blocked artists** (owner, 2026-12-25): work by an artist listed in `data/blocked_artists.yaml` is never used, whatever its licence:
  not copied, not linked (`external`), not used as a silhouette, not suggested in the triage page. To block another artist, add the name and its spellings there, remove the pictures from the entries and list the removed copies under
  `purge` (path and sha256, so `media.py push` drops them from the media branch). Never argue from a free licence to bring one back.
  Do not write in the repository why an artist is listed or what was said in private (owner, 2026-12-25). The About page tells artists how to ask.
- Free sources besides Commons (copy allowed, licence checked per item and recorded): figures of
  open-access papers under CC BY (PLOS ONE, PeerJ, Scientific Reports, Royal Society Open Science,
  Acta Palaeontologica Polonica, Fossil Record, Frontiers…; cite the paper in `caption`),
  Smithsonian Open Access (CC0), Biodiversity Heritage Library (public domain, fossil plates
  only), Flickr/Openverse items under CC BY or CC BY-SA, PhyloPic.
- Silhouettes come from PhyloPic, with `attribution`, `license`, `page`; `genus_level: false`
  means it depicts a relative (the site says so). Size diagram: a 1.8 m human beside a schematic
  pterosaur scaled to the maximum wingspan; for
  `length_m` volumes the genus's PhyloPic silhouette stretched to the maximum length beside the human.

### 4.5 Sources

Each item: `kind`, `text` (full citation), `url` (optional).
- `original` — the publication that named the taxon. **S2:** every genus has one.
- `literature` — redescriptions, phylogenies, size or biology papers.
- `database` — PBDB (ages, formations, occurrences, species).
- `encyclopedia` — English Wikipedia; **S3 E:** always a fixed revision (`...&oldid=<rev>`).
- **S1 E** at least one source; kinds from the list; text non-empty.
- **S2 S** at least one `original` or `literature` source (Wikipedia alone is not enough).
- **M7** Prefer the most recent revision of a taxon. When sources disagree, say so in the relevant
  `note` and cite both.

### 4.6 Curation status

```yaml
curation:
  status: draft          # draft | checked
  origin: ai-draft       # Q2 E  ai-draft | human — who wrote the first version
  checked_by: ''
  checked_on: ''
  notes: []
  reviews:               # Q3 E  one item per review (issue "Submit a review" → PR)
  - by: Jane Doe         #       name; on = YYYY-MM-DD
    on: 2026-12-01
    scope: [all]         #       all | identity, classification, age, formations, size,
                         #       fossil_material, biology, images, sources, text
    verdict: accepted    #       accepted | changes | rejected
    notes: ''
    confirmed_by: ''     #       a second person, never the same as `by`
    confirmed_on: ''     #       required when confirmed_by is set
```
- **Two-person rule (Q1 E).** `checked` requires a review with `scope: [all]`, `verdict: accepted`,
  confirmed by a different person; `checked_by` = that review's `by`; `notes` empty; all **S** rules
  pass. Nobody confirms their own review.
- Anything doubtful you notice goes into `curation.notes` as a short to-do — never silently.
- Claude never sets `checked`, never records a review or confirmation in its own name, and never
  approves a pull request. Entries Claude drafts get `origin: ai-draft`.
- Contribution process, roles and audits: [`CONTRIBUTING.md`](CONTRIBUTING.md). GitHub side: issue
  forms in `.github/ISSUE_TEMPLATE/` (correction, review, image, new genus), the PR template,
  `CODEOWNERS`, branch protection on `main` (one approval by someone other than the author, stale
  approvals dismissed, `check` must pass), monthly `audit.yml` (random sample of checked entries,
  `scripts/audit.py`).

### 4.7 Formation entries (`entries/formations/<id>.yaml`)

A formation is a place where atlas taxa were found; Biota mode shows it on the map of its time.
Every formation item of a genus entry carries `id:` = the formation entry it belongs to.

```yaml
id: romualdo-brazil       # F1 E  = file name (slug of name + country); rank: formation; name; country
name: Romualdo
rank: formation
group: Santana
country: Brazil
regions: [Ceará, Pernambuco]
location:                 # F2 E  degrees; basis says how the point was chosen (PBDB collections)
  lat: -7.2
  lng: -39.576
  basis: median of 4 PBDB collections that yielded the atlas genera
age:                      # F2 E  first_ma ≥ last_ma ≥ 0; span of the dated beds with atlas taxa
  first_ma: 119.57
  last_ma: 113.2
  note: ...
environment: [lagoonal/restricted shallow subtidal]   # PBDB terms, most frequent first
lithology: [limestone, shale]                          # PBDB terms
pbdb_collections: ['12816', ...]
summary: One sentence.    # F5 S  what the formation is
paleoenvironment: ...     # F5 S  setting, climate, notable biota — own words, sourced
sources: [...]            # S1 E; S2 S needs literature, not only PBDB
curation: {...}           # Q1
```
- **F3 E** every genus formation item links an existing formation entry, and every formation is
  listed by at least one genus. Run `python3 scripts/make_formations.py` after adding formations to
  a genus: it creates the entry, fills the PBDB fields and the genus `id` links, and never touches
  `summary`, `paleoenvironment`, extra sources or curation.
- **F4 E** the formation's location has palaeo-positions in `data/raw/paleomaps/formation_points.json`
  (refresh them through the GPlates Web Service when a location changes; see §7).
- **Merging units of the same formation** (`scripts/make_formations.py`, every merge is written in
  the entry's `includes` and shown as "Units grouped here"): other names of the same unit
  (`ALIASES`, each with its reason/source: Posidonienschiefer → Posidonia Shale; Calcari di Zorzino →
  Zorzino Limestone; Solnhofen → Altmühltal Formation, Solnhofen Member); a unit PBDB records as a
  **member** of another formation goes into that formation (Alum Shale → Whitby Mudstone, Sharon
  Springs → Pierre Shale). Beds without a formation are placed **per PBDB collection**: (1) member
  or collection name = a PBDB member of a formation → that formation; (2) collection name contains a
  formation's name (same country) and its beds overlap the formation's age (±5 Myr) → that formation (Nusplingen
  quarry → Nusplingen Limestone; Pleistocene "Cutler Hammock" is not the Permian Cutler Formation; names that are plain
  landscape words, such as the Ridge Formation, never match: `PLACE_WORDS`);
  (3) PBDB gives a group → one entry "<Group> Group (beds not assigned to a formation)" per
  country; (4) otherwise one "Unnamed beds, <site>" entry per site (0.25° cell, 5-Myr age bucket).
  A genus item may then link several entries (`id: [a, b]`). Different formations are never merged.
- After changing formations run `python3 scripts/paleo_points.py`: it reuses known palaeo-positions,
  prunes unused ones and lists what still has to be fetched from GPlates (then merge the results
  with `python3 scripts/paleo_points.py results.json`).
- Biota lists only taxa with atlas entries; no PBDB faunal lists.

### 4.8 Tree names

- **L1 S** Everything in the tree backbone — node names and notes — is in English (the Portuguese
  glosses of the first prototype were translated on 2026-11-16; the validator flags any that return).

- **T1 E** The backbone holds only real taxa: no informal groupings ("Basal X", "Uncertain position",
  "Unidentified", "Other X") and no nodes pooling several families ("X and Y", "X and relatives"). Their members
  sit directly in the real clade; a genus whose position inside it is unknown carries the note *incertae sedis
  within X*. When a genus's family is missing, add the family (recognised by PBDB and the literature).
- **The tree is an approximate phylogeny** (owner, 2026-11-17), built like the Pterosauria volume: nested
  clades only; every genus in the most exclusive clade on which recent analyses agree; where they disagree,
  in the deepest clade they share, with the note *incertae sedis within X* (M2). The structure of each group
  comes from the cladograms of recent analyses (the `{{clade}}` diagrams of the cited Wikipedia revisions,
  `data/raw/tree/cladograms_<date>.json`, with their source study) checked against PBDB; clades are added
  only when needed to place genera (M6), and paraphyletic grades ("Rauisuchia", "Protosuchia") are removed.
  Done group by group, together with the clade-entry batches.
- **Placement** follows the recent literature (owner, 2026-11-23): when the backbone (built from PBDB) and the
  literature diverge, the literature wins. Check a node's PBDB parent chain
  (`data/raw/tree/pbdb_lineage_<date>.json`) as a first guide, then change the tree to match recent studies; where
  analyses disagree among themselves, M2 applies (deepest shared clade, *incertae sedis*). Record every change,
  with the study that justifies it, in `docs/TREE_REVIEW.md`.

### 4.9 Start page (`entries/home.yaml`)

`title`, `lead`, `intro` (paragraphs in our own words), `hero` and `groups` (each `node` = a tree node
id, `label`, `image` with `file`, `page`, `artist`, `license`, `license_url`, `caption`, `local`),
`sources`. **H1 E** title and intro; **H2 E** every image complete, licence allowed (§4.4 I3) and in
the media store; **H3 E** every group node exists in the tree. The hero fills the width of the screen, so it is kept in
high definition (owner, 2026-12-21): `scripts/fetch/page_media.py` (media-fetch.yml) downloads it again from Commons at up
to 2560 px (`img/home/<name>-hd.webp`) whenever its file is narrower than 1800 px. Facts in the text follow §3 like any
entry (sources: fixed Wikipedia revisions or literature).

### 4.10 Group pages (`entries/pages/<node>.yaml`, owner 2026-12-17)

The start page's layout applied to one group of the tree (the 19 groups of the start page's grid first): `node` (= file
name, a tree node), `title`, `wiki` (article whose lead picture is the hero), `lead`, `intro` (paragraphs in our own words),
`hero`, `groups` (cards: `label`, optional `node` = tree node the card opens, `wiki` = article whose lead picture the card
shows, or a chosen `image.file`), `sources`, `curation`. Same rules as §4.9 (**H1–H3**); a card or hero without `local` has no
picture yet. Pictures: `scripts/fetch/page_media.py` (run by media-fetch.yml) takes the free lead picture of the `wiki` article
(or the given `file`), checks the Commons licence (I3), stores WebP in `img/pages/<node>/`; captions are then rewritten after a
visual check. Museum models and maps are not used here either.

### 4.11 Selective volumes: hyperdiverse groups whose genera look alike (owner, 2026-12-30 and 2026-12-31)

Some invertebrate groups have far more genera than the atlas can write now, most of them told apart only by details. The groups
are listed in `data/census/scope.yaml` (living and extinct genera decided apart; `python3 scripts/deferred.py scope`); any group
not listed as `selected` follows the general rule (every valid genus). Moving a group is the owner's decision.
- **What a selection holds**: every genus that is **bizarre or distinct in appearance, ecologically interesting, or famous**. None of
  these may be left out (owner): there is no maximum per family, and in doubt the genus goes in. A family without any keeps one
  genus that stands for it (C3: a clade needs a genus; the type genus when it has good sources and pictures).
- **`data/census/selected/<vol>.yaml`** makes a volume selective: its `scope` (copied from scope.yaml; `complete` = orders or
  families written whole) and its `genera`, each `{why: …, note: …}`. `why`: `appearance` (recognisable without a lens, strange body
  plan, display, extreme size), `ecology` (parasitism, mimicry, farming, social life, extreme habitat, key role for people or
  ecosystems, or, for fossils, for dating rocks or building reefs), `famous`, `representative`, or `passed` (looked at in the
  review and left out). `note` says what makes it so, from a source.
- **Steps**: (1) `atlas.yml` with `"stop": "census", "fame": true` for the whole group; (2) write the selected file, going through
  the group **family by family** (family articles, the census list, the literature), not from memory alone; (3)
  `deferred.py <vol> review` names every well-known genus still left out (8 or more Wikipedia language editions, or 1,500 views in
  60 days) and every family without a genus: select each, or mark it `passed` with the reason; (4) `deferred.py <vol> pick` gives
  the request that collects the volume; (5) draft as usual. The review cannot see strange or ecologically interesting genera
  that few people read about: step 2 is what finds them.
- **V2 E** census present, scope and reasons well formed, every written genus of the selective part has its reason. **V2 S** nothing
  left in `review`.
- **Every family gets its clade entry**, which carries what its unwritten genera share (diagnosis, diversity, biology).
- **Deferred genera** are valid, never `excluded.yaml` or `not_written.yaml`. They are derived from the census: `deferred.py <vol>
  list`; counted per family in `docs/REGISTRY.md`, kept out of NEXT, shown as `selected` (not as gaps) by the coverage check.
- **Going complete later**: `deferred.py <vol> complete [--family F]` prints the requests (at most 400 genera each, merged into the
  volume); add what is written to the selected file, or set the scope to `all` to send every deferred genus back to NEXT.

## 5. Workflow: from a request to a commit

Every request follows these steps. Do not skip validation or the visual check.

1. **Understand.** Restate the request in one line. If it touches §3 or §4, say which rules apply.
   If it is ambiguous or conflicts with this file, ask before editing.
2. **Branch.** `git switch -c <type>/<short-name>` (`entry/`, `fix/`, `site/`, `data/`, `docs/`).
3. **Change the source, not the output.**
   - Content → `entries/**.yaml` (then `python3 scripts/fmt.py`).
   - Website → `site/js/*.js`, `site/css/atlas.css`, `site/index.html`.
   - Never `site/data.json` / `site/life.json` / `data/raw/`.
4. **Build.** `python3 scripts/build.py` (it also regenerates `docs/QUEUE*.md` and the registry `docs/REGISTRY.md` /
   `data/registry.json`: commit them with the entries; `check.yml` fails when they are out of date)
5. **Validate.** `python3 scripts/validate.py` → must print `0 error(s)`.
   For consolidation work also run `--strict` and confirm the count went down.
6. **Look.** `python3 tests/screenshots.py [Genus]` and open the PNGs in `tests/out/` for the views
   you touched. For interactive changes, also test the interaction (click, search, switch view).
7. **Review the diff.** `git diff --stat` and `git diff` — only intended files changed.
8. **Commit.** One focused commit, message in English, imperative mood:
   ```
   <What changed, ≤60 chars>

   <Why, and anything a reviewer should know: sources used, rules affected.>
   ```
   Include `site/data.json`, `site/life.json` and the registry files when the build changed them.
9. **Report.** Tell the owner what changed, what was checked, and anything left open
   (add it to `curation.notes` or `docs/DECISIONS.md`).
10. **Merge / publish.** After the owner is happy: push the branch, open a pull request, merge into
    `main`. GitHub Actions re-runs fmt/validate/build on every push (`.github/workflows/check.yml`; it parses and
    formats only the entries that changed, "Run workflow" repeats everything without the cache)
    and publishes `site/` to GitHub Pages from `main` (`pages.yml`).
    `python3 scripts/validate.py --report` refreshes `docs/CONSOLIDATION.md` (commit it).

New project decisions (a rule changed, a licence policy, a UI convention) are appended to
`docs/DECISIONS.md` in the same commit, and this file is updated to match.

## 6. Website conventions (keep them when changing the site)

- **Look and navigation** (owner, 2026-12-19, "Noturno"): near-black theme, amber accent, ICS colours for time; Spectral
  (titles) and DM Sans (interface); every colour is a variable at the top of `css/atlas.css` (SVG drawn in js uses the same
  values). **One navigation bar** in the header: Home · Index · Explore · Tree of life · Map (Biota) · Formations ·
  About, with the search box on the right and a thin strip of the ICS periods under the header. About has two parts, switched by
  pills at the top: "About & sources" (`#about`) and "Excluded names" (`#excluded`). Clicking the title returns to the start
  page. The outline of the tree (sidebar) is shown beside entry pages only.
- **Start page** = the root of the tree ("Life", `#vida`): "Life on Earth" — lead, a short sourced
  introduction, a hero picture, links to the three modes, counts, and a grid of pictures of very
  different groups (bacteria to mammals); each card opens that group: its entry, topped by its group page (§4.10) when it has one. Sources and
  picture credits at the bottom. Content from `entries/home.yaml`.
- **One selection shared by all views** (`cur` in `core.js`): the entry being read is the node
  highlighted in the Tree of life (every layout), and vice versa. Switching mode keeps it.
- Tree of life (owner, 2026-12-19; Timeline view removed and folded into "Through time", owner, 2026-12-20; Radial back,
  owner, 2026-12-20): three layouts, same selection and open groups, both drawn from one group (the searched or shown clade; "↑ Parent group" widens it;
  Root shows the whole tree). **The root is never lost**: above the view, the path from Life to the group drawn, every step
  clickable (long paths show Life, "… n more", and the last seven). **Growing tree**: the tree grows from the ground up in
  levels; every branch is as thick as the number of genera it carries (thickness measured across the branch, and every branch
  starts from a round joint in its parent's node, so no branch thins out or comes loose from the root); each first subdivision
  keeps one colour; **genera of a group in one row, sub-groups above them** (owner, 2026-12-20): all genera placed
  directly in a group stand in one row, at one height (names slanted above the tips), each genus on its own
  branch from the group's node; when the group has sub-groups the row is split in two halves, one on each side of them, so the
  genera placed directly in a group never look like a natural group of their own (owner, 2026-12-21). Its sub-groups, open or closed (owner, 2026-12-21: closed sub-groups are not put in the genera's row; they stand together in the first tier), stand higher than that row (owner, 2026-12-21: the row of
  genera at 120 units above the group's node, its sub-groups at 340, two medallions higher than at first) and lead the tree, but may stand at different heights: they are stacked in tiers up
  the group's central leader, choosing the number of tiers that keeps the block nearest 0.75 times as tall as wide. **Deepest
  lineages in the centre** (owner, 2026-12-21): sub-groups are ordered by depth (longest path to a genus; ties: more genera):
  shallow ones in the lower tiers and furthest out at the sides, the deepest in the top tier standing on the leader itself, so
  the deepest lineage continues the tree's axis. Blocks are packed
  against each other's outline (slanted names outlined along their slant; the leader's lane kept free), so the low rows of
  genera can tuck under a neighbour; genera with an
  entry are shown by their picture in a round medallion (thumbnail); below the group, its
  ancestors form the trunk down to Life (click one to widen the view to it). **Radial** (same scheme as before the redesign): the group drawn at the centre, one dashed ring
  per level of nesting, every branch leaving its parent's ring along an arc and running straight out, tips evenly spaced on
  the outer circle with names pointing outwards (never upside down), coloured sectors behind the tips (one per open group,
  labelled with its name and genus count); names of open inner groups run along their ring. **Readable names** (owner,
  2026-12-20): in both tree drawings the names grow in tree units when the view is zoomed out, so they stay about 12.5 px on
  screen, up to what the spacing of the tips allows (CSS variables `--tf`, `--ts`, set by `labelSize` in `tree-of-life.js`).
  **Through time**: the outline as rows (indented
  names and genus counts on the left, ▸/▾ to open or close a group) beside a horizontal ICS time axis fitted to the open groups;
  the axis stays at the top while the rows scroll; every genus is a bar from its first to its last record, every group a
  thinner bar over its members; genera without dates keep their row, marked "undated"; the end-Cretaceous line when in range.
  **Two modes** (owner, 2026-12-21), switched by pills beside the layouts: **Tree + ranges** (the rows above, plus the tree
  scaled to time: every open group is a node at its oldest record, a vertical line runs from it past its members' rows and a thin
  branch leads to each member's first record, before its bar; within each group the sub-groups come first, ordered by age —
  oldest first record at the top — then the genera placed directly in it, also by age, undated ones last) and **Diversity** (groups only, no genera: every group shown is a
  spindle on a vertical time axis — oldest at the bottom, the present at the top, ICS strips sticky on the left — as wide at each
  time as the number of its genera alive then (a genus counts from its first to its last record, 160 equal time steps); an open
  group keeps only the genera placed directly in it and its sub-groups branch off it, a horizontal branch at each one's oldest
  record, joined by a thin stem; larger sub-groups stand nearest their parent; names run upwards from the top of each spindle;
  a scale bar gives the width of a round number of genera; width **Linear** by default or **√ Square root** so a huge group,
  such as living birds, does not flatten the rest; groups with no dated genus are counted, not drawn).
  Time units come only from the ICS chart in `D.timescale`; never hard-code period boundaries (entry pages use the same units
  for their small time bar). `#time` and `#tree-of-life/time` open this layout (Tree + ranges), `#tree-of-life/diversity` the
  Diversity mode. Single click = select; double click =
  open/close a clade; **Search** (ranked suggestions, clades first, arrows + Enter) and **Show** open the clade three levels
  down (owner 2026-12-04). **The tree only grows** (owner, 2026-12-21): opening a clade in any way (double click, Search, Show,
  coming back from another entry) never closes another one; a clade outside the group drawn widens the view to the least
  inclusive group that holds both, and the view moves to the clade opened. The first clade opened, also after Collapse all, is
  drawn as the root. Only closing a group by hand, Prune and Collapse all make the tree smaller; **Prune** closes everything except the path to the selected node. An
  entry is opened from the info card ("Open entry", or double-click the card); double-clicking a tree node never opens it.
  Never call the tree a "cladogram".
- **One page column** (owner, 2026-12-20): every full-width page (start page body, Explore, Index, Formations, About,
  formation entries) uses the same column as the header: up to 1560 px wide, centred, 32 px gutters (`--col`, `--gut`,
  `--edge` in `css/atlas.css`); entry pages beside the outline use the remaining width (up to 1320 px).
- Clade entries of the tree backbone (§4.2b, `scope: "tree"`): rank and living/extinct status, summary, counts
  of genera in the tree outline, diagnostic features, notes on classification, subgroup and genus chips
  (green when the group has an entry), sources and the review card.
- Clade pages: genera sitting directly in the clade are split into "Genera placed directly here"
  and **"Incertae sedis"** (those with `incertae_sedis: true`).
- Excluded names: follows the selected entry and lists only the names placed **directly** in it,
  plus the sub-groups that hold more (with counts) and a "↑ Parent group" button.
- Index: A–Z with **stackable filters**: pick **Search by** (Name / Clade / Time), type, press
  Enter or "+ Add filter" to keep it as a chip, then add another; entries must match every chip
  (and the text being typed). Time = an ICS interval name or an age/range in Ma, matched when the
  stratigraphic range overlaps it. A type filter (Full entries / Clades / Genera / All) applies on top. Sidebar search with keyboard support.
  **Genus spotlight** (owner, 2026-11-21): a side column of the Index (above the list on narrow screens) with 25
  random genera that have a full entry and a `photo` or a `life` image that is not `outdated` (photographs of living genera
  count, owner 2026-11-28): 4:3 thumbnail (`thumbSrc`), genus
  name and parent clade; click opens the entry. It follows the stacked filters (re-drawn when a chip changes) and has a
  ↻ Shuffle button. The column is part of the page and scrolls together with the list (owner, 2026-11-21: not fixed on screen); 170 px wide below 1250 px, and narrower than 700 px it becomes a row above the list.
  **Weighted draw** (owner, 2026-12-09): famous and unusual genera come up more often, and no group fills the column because
  it is large (passerines). `scripts/spotlight.py` (run by `build.py`, settings in `data/spotlight.yaml`) gives every genus
  that can be shown a weight `sp` (1–1000) and a spotlight group `sg`: interest = 1 − (1 − fame)(1 − singularity), weight =
  (0.05 + interest²) × (1 + 6 × fame³⁰) × max(genera of its group, 150)^−0.5 (owner, 2027-01-01: the best-known genera come first, and a
  group with a handful of pictures no longer tops the draw; the volumes of one group of animals share a spotlight group). Fame = percentiles of English Wikipedia page views and language editions
  (`data/raw/fame/fame.json`, `fame.yml`); singularity = phylogenetic distinctiveness in the atlas tree + `size_rank` +
  `oddity` of the entry's `spotlight` block. The site draws by weighted sampling with at most 2 cards per parent clade and 5
  per group (relaxed when the filters leave too few). `python3 scripts/spotlight.py` shows the share of each group.
- **Explore mode** (owner, 2026-12-12; `#explore`, `explore.js`): opened by the "Explore mode →" link at the top of
  the Index (the Index tab stays highlighted; crumbs lead back). A grid of cards, one per genus with a full entry and at least
  one image: the picture (`spotImg`, else `repImg`; thumbnail, with its kind as a caption), the genus name,
  the broad group (spotlight group of `data/spotlight.yaml`; raw volume ids shown as the clade name) and the parent clade, the
  time it lived (ICS units as swatches in their chart colours, then Ma; "Living" for living genera), and the entry's
  `summary`. Plain catalogue look like the rest of the site (owner, 2026-12-12): thin rules, no shadows, motion or icons. Order: weighted draw by `sp` like the spotlight, at most 3 cards of one parent clade per batch of 24. Filters:
  group, period, All / Extinct / Living; ↻ Shuffle deals a new hand; more cards on scrolling or "Show more". Returning from
  an entry keeps the same cards.
- **Biota** (third mode in the top bar, `#biota`, deep link `#biota/<formation id>`): a **search
  box** (genera with formations on the map, and formations; arrows + Enter): a formation jumps to the
  middle of its record and opens its card; a genus becomes the selected entry (its formations get the
  dashed ring), the map goes to the time closest to the middle of its range at which one of its
  formations is shown, and that formation's card opens. A time slider
  (oldest left, present right, on a gently non-linear scale — position = 1 − (age/1000 Ma)^0.6 — so
  recent times get more room; ◀ ▶ step one map, arrow keys, an ICS era/period strip on the same
  scale that can be clicked,
  "⌖ Selected entry" jumps to the selected entry's time, "Next formations" to the next older time with
  new formations). The map (Equal Earth projection) shows the continents of that time from the
  Merdith et al. 2021 plate model (coastlines every 5 Myr to 540 Ma, every 20 Myr to 1000 Ma) and the
  formations whose dated beds overlap the time ± 2.5 Myr, placed at their reconstructed positions,
  coloured by environment (marine, coastal & lagoon, lake, river & land), sized by the number of
  atlas genera; formations of the selected entry get a dashed ring. Points closer than ~16 px on
  screen are drawn as one **cluster** marker with a count (recomputed after each zoom): hover lists
  them, click lists them beside the map, double-click zooms in ×4 towards them. **Zoom** (scroll, drag to pan,
  + / − / ⟲ buttons with the current factor shown; + zooms towards the highlighted formation; up to
  ×96; at the deepest zoom, points that still overlap — same or neighbouring sites — are fanned out
  around their spot with thin leader lines) is kept while the time
  changes, and points keep their size on screen. Hover = name; **click** = the
  formation's card beside the map (age, PBDB environment and rock types, palaeolatitude,
  palaeoenvironment text, the atlas taxa found there — click = select, double-click = open entry —
  and sources); **double-click** = the formation's encyclopedia entry.
- **Formations** section (`#formations`, Encyclopedia sub-tab): every formation entry in a table
  (name, group, country/region, ICS age range, atlas taxa, Biota link), filters stackable: text
  (name/country/region/group), environment chips, period menu, "only those of the selected entry";
  sort by oldest/youngest (grouped by period), name or number of genera; a row opens the entry.
- **Formation entries** (`#formation/<id>`, Encyclopedia mode, Formations tab): name, group, country,
  age, environment badge, summary; cards for palaeoenvironment, atlas taxa found there (grouped by
  clade), sources; time range, a small map of where it lay (mid time of its record) with
  "Explore in Biota", and the PBDB geology. Genus entries link each formation to its entry. Longitudes in the model are not constrained (palaeomagnetic frame): say so, never
  interpret them.
- No group gets special treatment in code because it is the pilot (no hard-coded "pterosauria"
  defaults); the start page is the root of the tree.
- **Review status** on every entry page (genus, clade, formation): a badge next to the title —
  "✓ Checked · <by> & <confirmed_by>", "AI draft · not yet reviewed" or "Draft · not yet reviewed" —
  and a **Review & contribute** card after Sources with the review history and buttons that open
  pre-filled GitHub issue forms (Suggest a correction, Submit a review, Review or suggest an image
  [genera only], **Edit this entry** → the entry's YAML in GitHub's web editor, which forks and opens
  a pull request; path from `cur.src`, How reviewing works → CONTRIBUTING.md). The issue forms only
  work once they are on `main` (GitHub reads them from the default branch).
- Images are served from the atlas's own media store: the Cloudflare R2 bucket named in `media/config.json`
  (`D.media_base`, applied by `imgSrc`/`thumbSrc`/`silSrc` in `core.js`), or, while `base_url` is empty, the
  copies published with the site. `?localmedia` in the address forces the local copies (screenshot tests,
  previews). Never load images from third-party sites (Commons etc.); libraries are served locally.
- **Loading:** `data.json` is a light index (clades, one short record per genus with its
  representative image, formations, timescale); the full genus entry (`g/<Genus>.json`) is fetched
  when its page is opened. Views other than the genus entry must work from the index alone. Lists,
  cards, the tree and maps use the 240-px thumbnails (`thumbSrc`); only the gallery's main image and the group cards of
  the start page and group pages (owner, 2026-12-20: thumbnails looked blurred there) use the full file.
- **Taxa of a place** (Biota card, formation entry) are grouped by the **tree of life**, never by the volume that brought
  them in (owner, 2026-12-13; `taxonTree` in `core.js`): the subclades of the clade holding them all, each group of more than
  12 split again the same way (at most 4 levels), named by the least inclusive clade of its members; a subclade with nearly all
  the taxa of its group (95 % or all but two) is skipped. Groups of up to 12 list their genera by parent clade. Up to 12 taxa
  everything is open; above that the inner groups start closed with their count and first names.

## 7. Getting data from the web

The build needs no network. Raw downloads live in `data/raw/` and are refreshed only on purpose.
In the original environment the shell could not reach external sites; downloads were made in a
browser with same-origin `fetch` on each site (scripts in `scripts/legacy/fetch/`). APIs used:
PBDB `data1.2` (taxa, occurrences, refs), English Wikipedia API (extracts, revisions, images),
Wikimedia Commons `imageinfo` (licences, authors), PhyloPic API (silhouettes), PBDB `colls/list`
(formation coordinates, environment, lithology → `data/raw/<volume>/pbdb_colls.json`), GPlates Web
Service `reconstruct/coastlines` and `reconstruct/reconstruct_points` with `model=MERDITH2021`
(coastlines simplified in the browser: rings < 1 deg² dropped, Douglas–Peucker 0.3°, coordinates
×10 as integers → `data/raw/paleomaps/`).
Record the download date in the source text when you add new data.

**Automated refresh** (`.github/workflows/data-refresh.yml`, on demand and monthly — GitHub Actions
can reach the web even when the maintainer's session cannot): `scripts/fetch/pbdb.py` re-downloads
each volume's PBDB occurrences and collections (same file layouts), `make_formations.py` updates the
formation entries, `scripts/fetch/gplates.py` fetches missing palaeo-positions, then fmt/build/
validate, and a pull request `data/pbdb-refresh` is opened listing PBDB genera not yet in the atlas
and the validation result. Genus entries are never changed automatically.
**New volume — one command** (owner, 2026-12-02): the owner names a clade, or a fraction of a large one, and
`.github/workflows/atlas.yml` (Actions → atlas → Run workflow, or a change to `data/raw/atlas_request.json` on a branch:
`{"volume": "<vol>", "clade": "A,B", "exclude": "X", "run": 1}`) runs `scripts/fetch/atlas.py`, fossil and living genera
alike, in four steps: (1) **census** of every genus name under the clade in PBDB, the GBIF backbone, the Catalogue of Life
(living genera) and English Wikipedia (the categories of `data/census/sources.yaml`, or automatically the clade and the
families PBDB and GBIF give), plus literature leads; (2) **triage**: a genus is valid when PBDB lists it as valid (no
synonym, no ichno- or oogenus), when it has an English Wikipedia genus article (2026-11-27) or when COL accepts it as
living; names only GBIF accepts are *doubtful* (listed, not collected); synonyms, nomina dubia, form taxa, `excluded.yaml`
and `not_written.yaml` names are rejected with their reason; genera that already have an entry in another volume are left
there; (3) **collection** for every valid genus (PBDB species, occurrences and collections; Wikipedia revision; Commons;
iNaturalist photographs and GBIF distribution of the living ones; PhyloPic; papers and open-access figures; contact sheets on
`sheets/<vol>`), in the file layout below; (4) the **raw volume file** `data/raw/<vol>/volume.json`: one record per valid genus
with everything an entry needs and its `gaps`. `census.md` (also in the run summary) gives the counts, the conflicts between
sources, the doubtful and rejected names and the leads; `"extra": "A,B"` adds checked names, `"stop": "census"` sizes a volume
before its scope is decided. Drafting reads `draft_genera.py <vol> card G…` (compact records of volume.json);
`draft_genera.py <vol> todo` lists the valid genera still without an entry and `fill` writes them from the data alone.
**No valid genus is left without an entry for lack of information** (owner, 2026-12-02; genera deferred by a selective volume, §4.11, are a choice of scope, not a lack of information): a missing authority, type species,
species list, age, formation, holotype/material, completeness, biology, size or placement is a pending item (curation note
"PENDING …", consolidation issue S), never a reason to skip the genus; ages missing from PBDB come from the Wikipedia taxobox
fossil range when it gives one, and placement falls back to the volume clade named after the PBDB parent, family or order,
else the root with `incertae_sedis`. Only a source is irreplaceable (S1). **Is a clade complete?** (owner, 2026-12-02) `.github/workflows/coverage.yml` (`data/raw/coverage_request.json`:
`{"clade": "Aves", "exclude": "", "wiki": false, "run": 1}`) runs `scripts/fetch/coverage.py`: the same census and triage for a
clade of any size (Wikipedia and literature only on request, since they are slow for very large clades), every valid genus
looked up across all volumes, lineages (order → family; PBDB parent when there is no family) marked **complete**, **partial**
or **missing**, and, for each gap, the `atlas_request.json` that fills it: a new volume for missing lineages (the whole order
when it is missing and fits, else its families, cut at `cap` genera, default 400), or `"merge": true` with `"genera"` to add
the missing genera of a partial lineage to the volume that holds it (merge keeps the volume's raw files and adds to them;
its contact sheets go to `sheets/<vol>-add-<run>`). Report: `data/raw/coverage/<tag>/coverage_<date>.{json,md}`.
The older workflows below remain for partial
re-runs (`harvest.yml` with `sheets: only`, `oa`, `wiki_retry`, `living_only`, `extra`; `census.yml` for groups of
`sources.yaml`; `gbif.yml` monthly). **Older path:** `.github/workflows/harvest.yml` runs
`scripts/fetch/harvest.py` (on demand, or when `data/raw/harvest_request.json` changes on a branch) and commits
`data/raw/<volume>/`: PBDB genera, species, invalid names, occurrences and collections; the English Wikipedia
revision of each genus (text, taxobox, citations); Commons metadata of the article images and of
`Category:<Genus>`; PhyloPic silhouettes; contact sheets of the image candidates as a workflow artifact.
With `"papers": true` it also writes `papers.json` (articles naming each genus, from OpenAlex and Europe PMC, with DOI,
open-access status and a short abstract) and `oa_figures.json`; pages that are not about the genus are asked again as
"<Genus> (genus)", "(dinosaur)", "(bird)", "(reptile)", "(animal)", "(mammal)", "(pterosaur)" in turn (`"wiki_retry": true` repeats this on data already harvested). Living genera are searched with words of taxonomy and biology instead of fossil words. Abstracts are for finding the primary
literature: entries cite the article, never copy its text.
**Living genera** (owner, 2026-11-28): PBDB only lists living genera that have a fossil record. `"living": "<COL taxa>"`
in `harvest_request.json` (`--living`, comma-separated names that COL uses, such as orders: `Anseriformes,Galliformes`; COL has no superorders such as Galloanserae) adds every accepted,
non-extinct genus the **Catalogue of Life** (latest release, ChecklistBank dataset 3LR) lists under those taxa
(`col_living.json`: authority, family, order, accepted living species, COL link), harvests the ones PBDB lacks like any
other genus (Wikipedia, Commons, PhyloPic), and collects photographs of all living genera of the volume from **iNaturalist**
(`inat.json`: the genus's taxon photos and each species' default photo, only CC0 / CC BY / CC BY-SA, at most max(15, species)
per genus), in the layout of `commons.json`, so contact sheets, `draft_genera.py` and the triage page use them like Commons
files. Living genera now also read `Category:<Genus>` on Commons; the living-only run reads it again for living genera harvested before that option existed. **Images come primarily from Commons** (owner, 2026-11-28): the triage page and `draft_genera.py` list Commons candidates first and use iNaturalist photographs only to fill what Commons lacks. `"living_only": true` does this on a volume already
harvested (contact sheets on `sheets/<volume>-living`). Code: `scripts/fetch/living.py`, offline tests `tests/test_living.py`.
Entries of living genera without a PBDB record take authority and species from COL (cited as a `database` source), age
Holocene–present and no formations.
**Wikipedia-recognised genera** (owner, 2026-11-27): Wikipedia recognition is enough to write a genus. `"wiki_group": "<census group>"` in
`harvest_request.json` (`--wiki-group`) adds to the harvest every genus article in that group's Wikipedia categories
(`data/census/sources.yaml`) that PBDB does not list as valid and the atlas does not have (`wiki_only.json`), with the
same Wikipedia, Commons, PhyloPic, papers and open-access material; `"extra": "A,B"` (`--extra`) does the same for named genera
on data already harvested. Such entries carry authority, ages, species and formations by hand (`species_manual`, `first_ma`…).
Categories may hold avian genera: leave those for the Avialae volume.
One-time setting:
Settings → Actions → General → "Allow GitHub Actions to create and approve pull requests".
The Pages workflow runs `scripts/media.py pull` before publishing, unless the images are served from R2.

**Present-day distribution** (owner, 2026-11-29: GBIF; IUCN and BirdLife range maps may not be redistributed, so they are
not used): `.github/workflows/gbif.yml` (Actions → gbif → Run workflow, a change to `data/raw/gbif_request.json` on a branch, or
monthly on main with a pull request) runs `scripts/fetch/gbif.py` for every genus entry with `extant: true`: an exact, accepted
GBIF backbone genus match (kingdom Animalia, with the class and the family or order of the entry's clades as hints) and the counts
of occurrence records per country, kept apart for human/machine **observations** and **preserved specimens** (occurrence status
present, no geospatial issue), with the counts flagged captive/cultivated/managed and flagged introduced/invasive/naturalised →
`data/raw/gbif/distribution.json` and the country names (`countries.json`). Not counted at all: material samples (GenBank, iBOL
barcodes: the place is where the sample was deposited), plain occurrences, fossil and living specimens. `scripts/distribution.py`
then writes each entry's `distribution` (owner, 2026-12-01, after zoo animals, GenBank samples and fossils catalogued as specimens
put crocodiles in the United States): observations only (owner, 2026-12-02: museum specimens never count, not even for genera with few observations, since they are zoo animals, fossils and mislocated sheets as often as wild records; their counts stay in the raw file) minus the captive-flagged ones; a country counts with at least 5 records and 0.1 % of those counted, and is `introduced`
when at least half its records are so flagged. `scripts/fetch/gbif_probe.py` (workflow `gbif-probe.yml`) shows why a country is
listed for a genus; `gbif_probe_dist.py` shows what native-range data GBIF and the Catalogue of Life hold for a species (free text, often truncated or continent-wide: not usable as a filter, 2026-12-02). The raw counts are kept, so the rule can change. Genus pages show the countries by region in a
"Present-day distribution" card, which starts with a **map** of the listed countries (`distMap` in `entry-genus.js`, `site/world.json`, Equal Earth projection like Biota; introduced countries in orange; countries too small to see get a ring; an approximation of the range, not a range map). A new living volume: run gbif.yml after its genus drafts are written.
A living genus with no fossil record in PBDB is normal: no formation, no curation note (owner, 2026-11-29).

**Spotlight data** (owner, 2026-12-09): `.github/workflows/fame.yml` (on demand and monthly) runs `scripts/fetch/fame.py`:
page views of the last 60 days of the English Wikipedia article each genus entry cites (else the genus name; redirects
followed) and the number of language editions of its Wikidata item → `data/raw/fame/fame.json`. The **AI pass**
(`scripts/spotlight_pass.py`) gives every genus entry its `spotlight` block — `oddity` and `size_rank` (0–3, one-line reasons)
— and fills `size` when it is still null and the cited Wikipedia revision states the genus's own adult size (never a relative's
size, never a juvenile; `size.note` says where it comes from): `todo` writes compact cards (summary, biology, current size, the
size and oddity sentences of the harvested Wikipedia text), `apply results.json` writes the entries, `check` lists size ranks
the numbers contradict, `stats` the progress. It runs at night as a scheduled task (owner: AI credits are for daytime
writing); new genus entries get the block when they are drafted, or from the next pass (`todo` lists every entry without it).

**Census** (owner, 2026-11-21: no genus list is complete, every clade must be checked for new discoveries):
before writing or extending a volume, run the census (`.github/workflows/census.yml`: Actions → census → Run workflow with the
group names, or push a change to `data/census/request.json` on a branch). `scripts/fetch/census.py` lists, for each group of
`data/census/sources.yaml`, the genera that PBDB (valid names), English Wikipedia (genus articles in the group's categories) or
the recent literature (Crossref and Europe PMC titles announcing a new genus) have and the atlas does not (entry in any volume,
excluded.yaml or backbone node counts as known), newest first; the entries of the group that no source confirms (misspelling,
synonym, redirect); and the entries PBDB lists as invalid. It writes `data/raw/census/<group>/census_<date>.{json,md}` to the
branch and the report to the run summary. It never edits entries: the lists are work for people (or the next harvest), and every
literature lead is checked by hand. A wrong Wikipedia category name shows up in the report; fix it in `sources.yaml`.
The first census of a group also gives the real size of a volume before it is planned.

**Image storage.** The branch `media` is the reference copy of all images. `.github/workflows/media-sync.yml`
copies it to the Cloudflare R2 bucket when `media/manifest.json` changes on main (and on demand), uploading
only new or changed files and deleting files no longer in the manifest. Secrets `R2_ACCOUNT_ID`,
`R2_ACCESS_KEY_ID`, `R2_SECRET_ACCESS_KEY` and variable `R2_BUCKET` in the repository settings; Claude never
handles the keys. Once the bucket is filled, set `base_url` in `media/config.json` (the bucket's public
address) and rebuild: the site then loads images from R2 and GitHub Pages publishes only code and data.

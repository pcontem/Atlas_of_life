# Decisions

Append-only log. Newest at the bottom. Each line: date — decision — why.

## 2026-11-15 (prototype phase, decided with the owner in chat)

- Scope is life on Earth only; the earlier "Antichton" built-world framing is dropped.
- The genus is the unit of an entry; species are listed inside the genus entry (species-level
  entries would multiply work without adding much for fossil taxa).
- Every clade node is also an entry describing the group.
- Extinct genera must list their geological formations and the known fossil material
  (holotype, material, completeness, exceptional preservation).
- Incertae sedis taxa sit under the most exclusive clade with consensus support.
- Nomina dubia (and nuda, inquirenda) are excluded from the tree and listed with their reason.
- Every piece of information must be sourced.
- Images: real photographs and credited paleoart from Wikimedia Commons and PhyloPic only.
  No AI-generated images. Each genus has a size comparison with a 1.8 m human.
- Entries are written in English. The term is "entry", not "ficha".
- Pterosauria is the pilot volume.
- Website: Encyclopedia and Cladogram modes share one selection; opening an entry is done from
  the top bar only; double click opens/closes cladogram nodes; Search + Prune in the cladogram;
  Timeline follows the selected entry and is condensed to 3 sub-clade levels by default; Index
  has name, type and clade filters; no special-casing of the pilot group in code.

## 2026-11-15 (repository set-up)

- Entries are stored as one YAML file per genus/clade (`entries/`) and are the source of truth;
  `site/data.json` is generated. Reason: small, reviewable diffs and one file per request.
- Consolidate Pterosauria before any new volume. "Consolidated" = `validate.py --strict` passes.
- PhyloPic silhouettes under CC BY-NC are tolerated while the atlas is non-commercial, but are
  listed as consolidation issues to replace. ND licences are never used.
- The PBDB "type species" field proved unreliable (Pterodactylus and Scaphognathus came out
  wrong); type species are checked against the original description during consolidation.
- d3 is vendored in `site/vendor/` so the site has no runtime network dependency.

## 2026-11-15 (owner request)

- The excluded-names list holds only real published names rejected as invalid (nomina dubia,
  nuda, inquirenda, junior synonyms). Misspellings and duplicates of the prototype's list
  (Linglongopterus, Diocephalus, Pterodactyle) are removed; they were never real names.
- The "Cladogram" mode is renamed **Tree of life**: the view is an outline of the classification
  (ranks and groups), not a cladogram built from a phylogenetic analysis. URL `#tree-of-life`
  (the old `#cladogram` still works).
- Tree-of-life search shows ranked suggestions and centres the found sub-tree on screen.
- In the Tree of life, double-clicking the info card of the selected node opens its entry in the
  encyclopedia (in addition to the Encyclopedia button). Double-clicking a node still only
  opens/closes it.
- The Tree of life has a **Radial** layout besides the Linear one, drawn around the selected group
  (the whole tree in radial form is unreadable: ~30 rings of ancestors); both share selection, open
  groups, search, prune and the info card.
- Radial branches are drawn as elbows (arc along the parent's ring, then a straight spoke) and
  each classification level is one equally spaced ring, so divergence points are readable.
- Radial view restyled after an example from the owner (circular phylogeny): tips aligned on the
  outer circle, internal groups on equally spaced level rings, elbow branches, coloured sectors
  for the main groups (the largest group is split into its sub-clades, max 12 colours).
- Radial sectors: each tip is coloured by the least inclusive open group that contains it (not
  by the top-level group), so colours follow the part of the tree being explored.
- Index search has a "Search by" selector: Name, Clade or Time. Time search uses the ICS
  International Chronostratigraphic Chart v2024/12 as served by PBDB (`data/raw/timescale/`),
  the same timescale PBDB uses for the genus ages; an entry matches when its range overlaps the
  interval. Note: the Timeline and the genus time bar still draw the Jurassic/Cretaceous boundary
  at 145 Ma (older chart); to align with 143.1 Ma in a later change.
- Timeline and entry time bars cover the whole of Earth history (Hadean to Holocene) using the
  ICS chart from PBDB, including the Precambrian eons, eras and periods; the hard-coded
  Triassic–Cretaceous bands (with the old 145 Ma boundary) are gone.
- Index filters stack (AND): each Name / Clade / Time filter becomes a removable chip, so e.g.
  "inside Pterodactyloidea" + "lived in the Aptian" can be combined.
- Timeline simplified: only the direct subdivisions of the selected group (no condensed / all
  genera toggle), with a "↑ Parent group" button. The Earth-history strip uses a logarithmic
  age scale, because recent time is divided much more finely in the ICS chart.
- Earth-history strip: log offset raised from 1 to 50 Myr (owner: Cenozoic was too wide);
  now Cenozoic ≈ 19 %, Mesozoic ≈ 21 %, Paleozoic ≈ 15 %, Precambrian ≈ 45 % of the strip.
  In the Timeline a double-click on a genus opens its entry.
- Excluded names are placed in the tree (`parent` in excluded.yaml, from PBDB taxonomy) and the
  Excluded names page shows only those placed directly in the selected node, with sub-groups to
  go down into and a parent button, so every level stays navigable.
- "Genera through time" moved from clade pages to the Timeline (mode "All genera"). New Timeline
  mode "Diversity": genera known at each moment per subdivision (range-through counting from the
  PBDB first/last appearances) and ghost lineages back to the oldest record of the parent group
  (minimum divergence implied by the record; no phylogenetic dating is attempted).
- Clade pages list incertae sedis genera under their own heading "Incertae sedis".
- Diversity mode shows the selected group as a whole (not one spindle per subdivision), with
  its own ghost lineage back to the oldest record of its parent group. All-genera bars are
  coloured by subdivision.
- Ghost lineages are measured against the sister groups (other subdivisions of the parent),
  each dated by its firm first appearance (`fad_firm`: youngest possible age of the oldest
  occurrence, or the end of the first stage named when there are no dated occurrences). The
  earlier rule used the maximum possible age of the parent's oldest record, so broadly dated
  occurrences (Caelestiventus "Late Triassic–Early Jurassic", Pterodactylus "Angulata /
  Kimmeridgian") gave almost every group a long ghost lineage. Groups in polytomies still get
  one when a sister is securely older, as they should.
- Ghost lineages revised again (owner): drawn only within the group's own range, as gaps in its
  record between first and last appearance. Comparisons with sister groups were dropped — the
  classification is full of polytomies, not binary splits, so they produced more ghost lineages
  than a resolved phylogeny would. (`fad_firm` removed from the build; no longer needed.)
- Timeline: "Subdivisions / All genera" replaced by a Resolution menu (Genus by default, then
  sub-group levels); bars always coloured by direct subdivision. The same menu sets what the
  Diversity mode counts (genera, or sub-groups of a given level).
- Timeline resolution is chosen by taxonomic rank (Genus, Family, Superfamily, Suborder…), not by
  depth. Clade entries gain `taxon_rank` from PBDB taxonomy (several pterosaur clades are unranked
  there and are never offered as a resolution). Bars use a more vivid palette.
- Genus entries now have image galleries (up to 8 per kind: life restorations, fossils,
  skeletal reconstructions). 359 images added from Wikimedia Commons (category trees per genus,
  licence- and AI-filtered, every one checked visually; 74 rejected: models, statues, park
  sculptures, dark or duplicate shots, old restorations, other taxa). All new reconstructions
  are `unreviewed` for accuracy.

## 2026-11-16

- No permission requests to artists. Artwork without a compatible open licence (DeviantArt,
  ArtStation, personal sites…) is only linked from the entry (`external`, rule I7), never
  copied. Other free sources (CC BY open-access papers, Smithsonian Open Access, BHL, Flickr CC)
  may be copied, with the licence recorded per image.
- Galleries gain figures from open-access articles (CC BY, found through Europe PMC/PMC): 44
  figures (29 fossil, 6 life, 9 skeletal) for 22 genera, from 63 candidate articles and 89
  downloaded figures; 22 dropped as copies of figures already taken from Commons (image-hash
  comparison per genus), 23 rejected on the contact sheet (charts, CT renderings, schematic
  outlines, a shark tooth, insects of the beetle genus *Sordes*, a figure of *Sinopterus* filed
  under *Huaxiadraco*). Image `page` may now be the article's DOI link (validator I2); each
  article is also added to the genus sources. Figures kept at 1000 px so their labels stay
  legible. All are `unreviewed`.
- New third mode, **Biota** (owner's design): a time slider moves a palaeogeographic map; the
  formations with atlas taxa are points; double-click opens the place's environment and the taxa
  that shared it. Choices made with the owner:
  - Map: vector coastlines from the **Merdith et al. (2021)** plate model (1000–0 Ma, CC BY 4.0,
    Zenodo), fetched from the GPlates Web Service and stored simplified in `data/raw/paleomaps/`
    (every 5 Myr to 540 Ma, every 20 Myr to 1000 Ma). Chosen over Müller et al. 2019 (only 250 Ma,
    too short for the whole atlas) and over Scotese PALEOMAP images (licence unclear). Formation
    points are reconstructed with the same model, so points and continents agree. The model is in a
    palaeomagnetic frame: palaeolatitudes are meaningful, longitudes are not. Coastlines are
    present-day shorelines carried back in time; ancient seaways are not drawn.
  - Biota lists **only atlas entries** (for now only pterosaurs); no PBDB faunal lists.
  - Places are a **new entry type**, `entries/formations/`, shared by all volumes: PBDB fields
    (location, age, environment, lithology) generated by `scripts/make_formations.py`, prose
    (`summary`, `paleoenvironment`) written by hand with sources (rules F1–F5). 101 formation
    entries created as drafts (unnamed units are one locality per genus); their prose is open
    consolidation work (F5, S2, Q1).
- Biota (owner): the slider and the era/period strip use a gently non-linear scale
  (1 − (age/1000)^0.6) so recent times get more room; a single click on a formation shows its card
  beside the map, a double-click opens the formation's own encyclopedia entry (`#formation/<id>`,
  new view `entry-formation.js`), also linked from the formation table of genus entries.
- Biota map zoom (owner): scroll/drag and + / − / ⟲, up to ×8 (coastlines are simplified to
  0.3°, so closer zooms would only show their simplification), kept across time steps.
  New Encyclopedia sub-tab **Formations** (owner: "a section of geological formations"), between
  Timeline and Excluded names, listing and filtering all formation entries.
- Formation clean-up (owner: units of the same formation and unnamed units cluttered the map):
  units are merged only when they are the same formation — other names of the same unit (with
  source), units PBDB records as members of a formation, and beds without a formation placed per
  PBDB collection (member/collection name → formation; else PBDB group → "<Group> Group (beds not
  assigned to a formation)"; else one entry per site). 101 → 93 entries; Solnhofen is now the
  Altmühltal Formation (Solnhofen Member), Rauhut et al. 2017. Distinct formations close together
  (e.g. Crato and Romualdo, Altmühltal and Mörnsheim) stay separate entries; on the map, points that
  overlap on screen are drawn as one cluster marker that splits when zooming in.
- Biota zoom made finer (owner: ×8 did not separate the formations): up to ×96, the factor shown
  under the buttons, double-click on a cluster zooms ×4; at the deepest zoom, points that still
  overlap (sites a few km apart or the same site) fan out around their spot. The coastlines stay
  simplified to 0.3°, so at high zoom they are only indicative.
- Scaling (owner asked for the four changes):
  1. **Lazy loading**: `data.json` is now an index (891 → 323 KB for 126 genera); each full genus
     entry is its own file `site/g/<Genus>.json`, fetched when its page opens.
  2. **Images out of main**: the owner chose GitHub Releases, but release assets cannot be created
     or edited from the sessions that maintain the atlas (403). Same goal with plain git instead: the
     images live on the branch `media`, kept as a single commit that `scripts/media.py push` replaces
     (no old versions pile up); main keeps only `media/manifest.json`; the Pages workflow pulls them
     before publishing. 240-px thumbnails added for every image. Note: the published site is still
     subject to GitHub Pages' 1 GB limit; this change keeps the repository history light, it does not
     raise that limit (images ≈ 230 KB per genus incl. thumbnails → about 4,000 genera).
  3. **Automated data refresh** in GitHub Actions (PBDB + GPlates → PR), monthly and on demand.
  4. **Collapsible taxa groups** (by volume, then parent clade) in the Biota card and formation entry.
- Interface (owner): Biota search box (genus or formation); "Excluded names" and "About & sources"
  merged into one Encyclopedia tab; the Encyclopedia sub-tabs moved to their own bar, apart from
  the mode selector; all Portuguese removed from the atlas (177 backbone names and notes translated;
  L1 now checks the whole backbone); the root page "Life" became the start page: an introduction to
  life on Earth (sourced to fixed revisions of six Wikipedia articles) with 19 openly licensed
  pictures of very different groups, each linking to its place in the tree (`entries/home.yaml`,
  rules H1–H3).
- Contributions and reviews (owner chose option A, GitHub only): AI builds the drafts, people
  review them. Issue forms (correction, review, image, new genus), a PR template with checklists,
  CODEOWNERS, labels, and branch protection on `main` (1 approval by someone other than the author,
  stale approvals dismissed, `check` required; the owner can still merge as admin). Every entry's
  `curation` gained `origin` (ai-draft | human) and `reviews` (by, on, scope, verdict, notes,
  confirmed_by, confirmed_on); all 240 existing entries are `origin: ai-draft`. **Two-person rule:**
  `checked` needs an accepted full review confirmed by a second person (validator Q1–Q3). The site
  shows an "AI draft" badge and a "Review & contribute" card with pre-filled issue links. A monthly
  workflow opens an audit issue with 5 random checked entries. Still open for the owner: the licence
  of text and code, who is invited as reviewer, and whether 2 approvals are required for
  classification changes (for now the second-reviewer rule is in the PR checklist, not enforced by GitHub).
- Image review form without tick boxes (owner: the criteria are too complex and group-specific to
  tick). The reviewer describes the assessment and sources in free text, which a reviewer or the AI
  reads. Rule I4 states general criteria for any group; group-specific points are guidance under
  `restoration_checks` in each volume's `_volume.yaml` (Pterosauria: pycnofibres, wing membrane to
  the ankle, crest/teeth/skull).
- Image storage moves to Cloudflare R2 (owner's choice: most flexible while free; the site stays on
  GitHub Pages). Reason: GitHub Pages sites may not exceed 1 GB, about 4,000 genera at ~250 KB of images
  each. R2's free tier gives 10 GB of storage with free egress (~40,000 genera), then $0.015/GB/month.
  The `media` branch stays the reference copy; a workflow syncs it to the bucket; `media/config.json`
  `base_url` switches the site to the bucket. Hotlinking Wikimedia Commons was rejected: files can be
  changed or deleted there, and since 2026 non-standard thumbnail sizes are refused. Note: Cloudflare
  marks the free `r2.dev` address as rate-limited and not meant for production; a custom domain (~$10 a
  year) is the long-term address. Only `base_url` changes when switching.
- Phase rule removed (owner, 2026-11-16): clade entries for the whole tree of life may be written now, not
  only after Pterosauria is consolidated. Scope: all 787 named clade nodes of the backbone (89 informal
  groupings get none), full entries (as for Pterosauria clades), written in batches by group, one PR per
  batch. New files in `entries/tree/clades/`; the structure stays in `backbone.json`. Sources harvested on
  2026-11-16 in the browser: Wikipedia (title, fixed revision, text, citations of that revision) and PBDB
  (rank, authority, primary reference).
- Tree taxonomy review (owner, 2026-11-16): authority = PBDB + recent literature (changes only where they
  agree; disagreements kept and listed). Informal groupings and multi-family nodes removed (99), members placed
  in the real clade or in their PBDB family (21 families added), 15 clades moved, 135 genera placed more
  precisely, duplicate nodes merged, Portuguese leftovers renamed. New validator rule T1. Full log and open
  questions: docs/TREE_REVIEW.md.
- The tree must be an approximate phylogeny of nested clades, like the Pterosauria volume, not a set of
  groupings (owner, 2026-11-17). Each group is restructured from recent cladograms (Wikipedia {{clade}}
  diagrams of the cited revisions, with their source studies) checked against PBDB, before its clade entries
  are written. Pseudosuchia done first: 10 clades added (Suchia, Paracrocodylomorpha, Loricata, Solidocrania,
  Mesoeucrocodylia, Protosuchidae, Gobiosuchidae, Longirostres, Gavialidae, Desmatosuchia), the grades
  Rauisuchia and Protosuchia removed.

## 2026-11-17 — Pseudosuchia genus volume started
- Owner request: genus entries for all 646 valid PBDB genera of Pseudosuchia, by the Pterosauria method; size as
  body length plus mass when published; images written together with the text.
- The 59 Pseudosuchia clade entries move from `entries/tree/clades` to the new volume `entries/pseudosuchia/clades`
  and their nodes leave `backbone.json`; compound ids lose their prefix (`crocodylia__alligatoroidea` →
  `alligatoroidea`). Backbone genera of the group stay in the outline until their entry is written.
- Size generalised: `size_measure` per volume (`wingspan` | `length`), `length_m`, optional `mass_kg`; genus
  `extant` flag; volume clades living/extinct computed from the genera below them.
- Raw material is downloaded by a GitHub Actions workflow (`harvest.yml`), since the runners reach PBDB,
  Wikipedia, Commons and PhyloPic directly.
- Scope of the volume (2026-11-17): PBDB's 646 valid genera of Pseudosuchia include 33 ichno- and egg form-genera
  (flags I/F: footprints such as *Chirotherium*, *Batrachopus*; eggs such as *Krokolithes*) — not entries, since an
  entry is a body-fossil or living genus — and 29 phytosaurs, which the atlas tree keeps outside Archosauria
  (TREE_REVIEW: "Phytosauria … kept where it was"); they get entries with Archosauriformes. PBDB's living flag is
  wrong for some fossil and ichno genera, so `extant` is set by hand.
- Living genera: image kind `photo` (photographs of the living animal), at most the article's pictures; formations
  only the named units with fossils of the accepted species; ages from those occurrences, `last_ma: 0`.
- `scripts/make_formations.py`: beds without a formation are matched to a genus item by country as well as region
  (unnamed Tanzanian beds were being filed under Chad); the ISO country table moved there from the drafting helper.
- Images (2026-11-17): 23 of the first 52 Pseudosuchia genera had no free picture on Commons beyond navigation-box
  images of other genera. The harvest now also collects figures of CC BY / CC0 open-access articles from Europe
  PMC whose caption names the genus (`data/raw/<volume>/oa_figures.json`, contact sheets on branch
  `sheets/<volume>-oa`), the second image source of CLAUDE.md §4.4. The request-file workflows no longer run on main.

## 2026-11-19 — Clade work queue
- `docs/QUEUE.md` is the ordered list of backbone clades still without an entry, with the working
  procedure for Claude, so a new session needs no chat history: read CLAUDE.md and QUEUE.md, take the
  next batch (10 by default), write the entries (§4.2b), run fmt/build/validate, re-run `scripts/queue.py`.
- The file is generated (`python3 scripts/queue.py`): done = an entry file exists; order = top-down walk of
  the backbone (parents first), with optional priority subtrees in `docs/queue_priority.txt`.

## 2026-11-19 — Image triage page
- Owner request: classify candidate images by clicking a button and have them added to the genera automatically.
- `tools/triage/index.html` (one static page, no build) loads `data/triage/<volume>.json` — the Commons and
  open-access candidates of `data/raw/<volume>/`, generated by `scripts/triage_data.py` — and the earlier decisions.
  Buttons: photo / life / fossil / skeletal / reject, and accepted / outdated / unreviewed for images already in an
  entry. Disallowed licences and `photo` for extinct genera cannot be chosen.
- Send = a new branch `triage/<volume>-<time>` with one file `data/triage/<volume>_decisions/<time>.json` (one file
  per send, so sends never conflict), written through the GitHub API with the owner's fine-grained token (kept only
  in the browser). `.github/workflows/triage-apply.yml` applies it (`scripts/apply_triage.py`, reusing
  `draft_genera.py addimg|addoa`), fetches the files into the media store, validates and opens a pull request.
  Nothing reaches `main` without that PR.
- The page shows Commons and article images directly from their sites (it is a tool, not part of the published site,
  so the §6 rule against remote images does not apply to it).
- Volumes from before `harvest.py` (Pterosauria) have no candidate file yet.
- Triage page hides pictures of relatives by default (owner, 2026-11-19): `triage_data.py` marks a candidate `other`
  when its file name or description names another genus of the volume and not the genus itself, one of its
  synonyms (PBDB, excluded.yaml) or one of its species epithets. About 55% of the Pseudosuchia candidates; nothing is
  deleted, a checkbox shows them.

## 2026-11-21 — Queue split: general clades vs production units
- Owner request: a queue where a less inclusive clade is written together with ALL its genera; very inclusive
  clades stay "entry only".
- `scripts/queue.py` now writes two files. `docs/QUEUE.md` = general clades (entry only). `docs/QUEUE_GENERA.md` =
  production units: the most inclusive clades with at most `UNIT_MAX` (default 30) genera, plus blocks of genera
  sitting directly in a general clade (chunked by 30), plus genera still waiting inside a volume (Pseudosuchia, 184).
- One unit = one conversation = one branch/PR (clade entries first, then one genus batch, `atlas-entries` skill).
- Redundancy: genera with an entry in any volume are ticked automatically; backbone nodes for Caiman, Mecistops and
  Paleosuchus (entries exist, parents already in the Pseudosuchia volume) are still to be removed from `backbone.json`.
- 2026-11-21 (follow-up): a production unit must also have at most `CLADE_MAX` (default 12) sub-clades, so very inclusive clades
  with few known genera (Archaeplastida, Embryophyta) stay general until their subtree is filled in.

## 2026-11-21 — G10 relaxed: a genus may be drafted without a formation
- Owner request: write the pseudosuchian genera that PBDB has no occurrences for, and note the missing formation in `docs/NEXT.md`.
- G10 is now an error only for a genus with no formation **and** no curation note; with a note it is a consolidation (S) issue, so the
  entry may stay a draft. Items that exist still need `formation` and `country`. Such genera have no map point in Biota.
- The genus page shows "No formation is recorded for this genus yet". CLAUDE.md §4.1 updated to match.

## 2026-11-21 — Genus spotlight on the Index
- Owner request: a genus exploration tool beside the Index, like the "Species spotlight" column of prehistoric-wildlife.com: thumbnail of a reconstruction plus the genus name.
- Built in `site/js/index-search.js` and `atlas.css` (no new data, no build step): random genera with a full entry and a non-outdated `life` image, three at a time, following the Index filters, with a Shuffle button. CLAUDE.md §6 updated.

## 2026-11-21 — Genus spotlight stays in view
- Bug: below 1100 px wide the column was switched to a static row and scrolled away with the list; on short windows the fixed column was taller than the window and cut the last card.
- Now sticky down to 700 px (compact 170 px column below 1250 px), with a maximum height of the window.

## 2026-11-21 — Genus spotlight scrolls with the Index
- Owner: the spotlight must move together with the list when scrolling, not stay fixed on screen. The sticky behaviour added earlier the same day is removed (the column is ordinary page content).

## 2026-11-21 — Genus spotlight shows 25 cards
- Owner: 25 cards instead of 3, still scrolling with the list and not stretched to the whole page height. Fewer when the filters match fewer genera.

## 2026-11-21 — Census of genera per group
- Owner: no genus list in the atlas is complete (the backbone counts are only a lower bound, and PBDB lags behind new descriptions), so every clade
  has to be checked against PBDB **and** Wikipedia (and the recent literature) for new discoveries.
- New tool `scripts/fetch/census.py` + `.github/workflows/census.yml` + `data/census/sources.yaml` (see CLAUDE.md §7). It only reports; entries are
  never changed automatically. Tested offline (`tests/test_census.py`, also run by `check.yml`); the live APIs can only be reached from GitHub Actions.
- To be done per group: run the census before planning or finishing its volume. Pseudosuchia and Pterosauria first.

## 2026-11-21 — Sauropodomorpha genus volume started
- Owner request: create the Sauropodomorpha volume, using the new census (`data/raw/census/sauropodomorpha/census_2026-11-21.md`:
  449 valid PBDB genera, 291 missing from the atlas, 39 of them named since 2023, 138 more waiting in the backbone, 41 form taxa).
- `entries/sauropodomorpha/` created (`_volume.yaml`, root clade entry, empty `excluded.yaml`); size measure `length`, as for Pseudosuchia.
  The root node leaves `backbone.json`; its sub-clades and the backbone genera stay in the outline until their entries are written.
  No Sauropodomorpha clade entry existed in `entries/tree/clades`, so none moved.
- Raw material is requested through `data/raw/harvest_request.json` (all PBDB genera of Sauropodomorpha; `harvest.yml` runs on the branch).
  Ichno- and oogenera (flags I/F) are not entries. Genera that only Wikipedia lists (e.g. Musango, Yantaloong) and literature leads need a
  check against PBDB before they are drafted.

## 2026-11-21 — Sauropodomorpha: scope and clade entries
- Owner: one volume (449 valid PBDB genera, close enough to the ~300 limit); ichnogenera and oogenera (PBDB flags I/F) stay out;
  clade entries are written together with the genera.
- 20 clade entries written from the backbone's Sauropodomorpha clades (Wikipedia revisions and PBDB records of 2026-11-16): Sauropodiformes,
  Sauropoda, Diplodocoidea, Rebbachisauridae, Dicraeosauridae, Diplodocidae, Apatosaurinae, Diplodocinae, Macronaria, Brachiosauridae,
  Titanosauria, Lognkosauria, Saltasauroidea, Euhelopodidae, Mamenchisauridae, Turiasauria, Unaysauridae, Plateosauridae,
  Massospondylidae, Riojasauridae. They moved from the backbone to `entries/sauropodomorpha/clades`; compound ids lost their prefix and the
  parents of the backbone genera were remapped. Tree structure unchanged. Authorities that PBDB and Wikipedia attribute differently
  (Rebbachisauridae, Dicraeosauridae, Saltasauroidea, Mamenchisauridae) are noted in `curation.notes`.
- Clades seen only in Wikipedia categories (Massopoda, Saturnaliidae, Anchisauria) are not added yet (M6): they come with the genera that need them.

## 2026-11-22 — Image picker: always current, and a name that cannot be confused with site/index.html
- Bug: the triage page showed old entries and images. It reads `data/triage/<volume>.json`, which was regenerated only inside the
  triage-apply workflow, so it stayed at 96 entries / 149 images / 583 genera while the atlas had 506 / 728 / 609.
- `scripts/build.py` now also runs `scripts/triage_data.py` (every volume with a harvest), and `check.yml` fails when
  `data/triage/*.json` differs from the build — same rule as `site/data.json`. The Volume box lists the volumes found on the branch.
- `tools/triage/index.html` renamed to `tools/triage/atlas-image-picker.html` (two `index.html` files in the repository were easy to mix up).

## 2026-11-22 — Sauropodomorpha: first genus batch (Diplodocoidea) and size limits
- Batch 1 of the Sauropodomorpha volume: 16 genus entries (ai-draft) — Apatosaurus, Brontosaurus, Kaatedocus, Ardetosaurus, Barosaurus,
  Diplodocus, Galeamopus, Supersaurus, Tornieria, Haplocanthosaurus, Amargasaurus, Bajadasaurus, Brachytrachelopan, Dicraeosaurus,
  Suuwassea, Lingwulong. Their backbone nodes were removed; nine PBDB junior synonyms went to `excluded.yaml`.
- `scripts/validate.py` (G8): the upper limits of the size ranges were 25 m (any measure) and 20,000 kg, set for pterosaurs and
  pseudosuchians. They rejected normal sauropod values (Barosaurus 25–27 m, Supersaurus 33–39 m, Apatosaurus 16–22 t). New limits:
  length_m < 60 m (wingspan_m stays < 25 m) and mass_kg < 150,000 kg. Only a sanity bound; flagged for the owner to confirm.
- Kaatedocus and Lingwulong sit in Diplodocoidea as `incertae_sedis` (analyses disagree, M2); Diplodocus has no usable image among the harvested candidates.

## 2026-11-22 — Sauropodomorpha: batches 2 and 3
- 16 Macronaria/Turiasauria genera (batch 2) and 16 titanosaur and mamenchisaurid genera (batch 3: Lognkosauria, Mamenchisauridae, Saltasauroidea) written as ai-draft; PBDB junior synonyms added to `excluded.yaml`.
- Diplodocus images were taken from the contact sheet of its synonym Seismosaurus, because the harvest took only 15 loose Commons files for Diplodocus and missed the article pictures.
- Licence note: two Opisthocoelicaudia photos are CC BY-SA 3.0 PL (Polish port); `validate.py` rejects the string although CLAUDE.md allows CC BY-SA in any version. The photos were left out pending the owner's decision.

## 2026-11-22 — Harvest: image collection fixed
- Cause 1: the Wikipedia query `prop=images` (40 titles, `imlimit=max`) was read without following the API's `continue` token, so about 200 of 449 pages came back with no images. `harvest.py` now merges every answer through `mw_pages`.
- Cause 2: the Commons category step let the alphabetically first files of the main category fill the whole cap, so sub-categories (fossils, skulls, life restorations) were never reached. Each category now gets an equal share first, then the remaining slots are filled in order.
- Noise names (size comparisons, cladograms, maps, sculptures, stamps, posters, models, silhouettes) are dropped before the cap is counted.
- Existing raw data is not edited; a new harvest run regenerates `data/raw/sauropodomorpha/` and the contact sheets.

## 2026-11-22 — Sauropodomorpha: batches 4-8 and image revision
- New harvest adopted; extra images added to existing genus entries (clades have no image field, so they got none). 71 genera written in batches 4-8 as ai-draft, all images `unreviewed`.
- PBDB clades that the atlas has no entry for (e.g. Eutitanosauria, Lithostrotia) are mapped to the nearest atlas clade (Titanosauria); Histriasaurus is `incertae_sedis` within Rebbachisauridae (M2).
- Branch name: `entry/sauropodomorpha-1` already existed on GitHub with unrelated older history, so the work lives on `entry/sauropodomorpha-4-8`.

## 2026-11-22 — Sauropodomorpha: batches 9-13
- 69 more genera (Euhelopodidae, Mamenchisauridae, Rebbachisauridae, Titanosauria, Titanosauriformes, Brachiosauridae). PBDB clades with no atlas entry (Titanosauriformes) map to the nearest atlas clade (Macronaria).
- Ichnogenera and oogenera (PBDB flags I/F) stay out of the volume; names with no usable Wikipedia article wait for a new harvest.

## 2026-11-22 — Sauropodomorpha: batches 14-24
- 141 genera written as ai-draft (all valid PBDB genera with an English Wikipedia article now have an entry). PBDB clades without an atlas entry map to the nearest atlas clade (Titanosauriformes and Somphospondyli to Macronaria, Rinconsauria and Lithostrotia to Titanosauria, Gravisauria and Eusauropoda to Sauropoda, Guaibasauridae, Anchisauridae and Massopoda to Sauropodomorpha).
- Licence case: Commons licences with a country port (CC BY 2.5 AR, CC BY-SA 3.0 PL) are rejected by the validator's I3 string check, so those two photos were left out and flagged in curation notes; the owner decides whether ported versions are allowed.
- Genera whose Wikipedia article is not about the dinosaur (Coloradia is a moth) or whose group or validity is doubtful (Actiosaurus, Nopcsaspondylus) were not written.

## 2026-11-22 — Ornithischia: census, split and setup of part A
- Census of 2026-11-22 (`data/raw/census/ornithischia`): PBDB 596 valid genera, 378 missing from the atlas and 216 waiting in the backbone, about 590 to write. Too large for one volume, so owner (2026-11-22) split it in two parts: **A** = Thyreophora + Marginocephalia (about 260 genera), **B** = Ornithopoda (with Hadrosauridae), Heterodontosauria and basal ornithischians (about 330).
- Silesauridae (8 PBDB genera in the group) stay out: most analyses treat them as dinosauriforms outside Ornithischia. Ichnogenera and oogenera (57) stay out, as in Sauropodomorpha.
- A volume has one root clade (`_volume.yaml`), and Thyreophora and Marginocephalia sit in different parts of the tree, so part A is two directories prepared and delivered together: `entries/thyreophora` (attaches to Ornithischia) and `entries/marginocephalia` (attaches to Neornithischia). Their clade ids drop the backbone's `parent__` prefix.
- Polacanthidae has no clade entry yet (source not read); its four backbone genera sit in Ankylosauria meanwhile. PBDB nomina dubia that still wait in the backbone as valid genera (Minmi, Chialingosaurus) are not in `excluded.yaml` until their entries settle validity (M1).

## 2026-11-23 — Literature over backbone
- Owner: whenever the tree backbone (which follows PBDB) and the recent literature diverge, choose the literature. This replaces the earlier rule of changing the tree only when PBDB agreed with recent studies (CLAUDE.md §4.8, Placement). Every change is recorded in `docs/TREE_REVIEW.md` with its source; disagreement among recent analyses still goes through M2.

## 2026-11-24 — Ornithischia part B: structure and set-up
- Part B (Ornithopoda with Hadrosauridae, Heterodontosauria, basal ornithischians) is three directories prepared and delivered together, like part A: `entries/ornithopoda` (root Ornithopoda, attaches to Neornithischia), `entries/heterodontosauria` (root Heterodontosauria, attaches to Ornithischia) and `entries/ornithischia` (root Ornithischia, attaches to Dinosauria; it holds the basal ornithischians that sit directly in the root clade).
- `scripts/build.py` and `scripts/validate.py` now accept an `attach_to` that is the root clade of another volume, so Thyreophora, Marginocephalia and Heterodontosauria hang from the Ornithischia volume clade; the backbone node `ornithischia` was dropped for it.
- Early forms whose group is disputed (Lesothosaurus, Laquintasaura, Pisanosaurus, Agilisaurus, Hexinlusaurus) are `incertae_sedis` directly in Ornithischia (M2). Silesauridae stay out of scope, so Technosaurus (a silesaurid in the English Wikipedia revision cited) has no entry.
- Lanasaurus and Stormbergia (junior synonyms of Lycorhinus and Lesothosaurus) and Fabrosaurus (nomen dubium) are in the excluded names of their volumes, following the English Wikipedia revisions cited.

## 2026-11-25 — Creative Commons licences with a country suffix are accepted
- Owner: images under CC BY or CC BY-SA with a national port (e.g. CC BY 2.5 AR, CC BY-SA 3.0 PL) may be included. `validate.py` and `triage_data.py` now accept an optional two- or three-letter port after the version (I3). Images left out earlier for this reason were added (Foskeia, Titanomachya, Opisthocoelicaudia); their curation notes were removed.

## 2026-11-25 — Tree nodes must have an existing parent (T2)

The site showed "Could not load the data file" because one backbone genus node (*Changchunsaurus*) still pointed to
a clade node removed when Thescelosauridae got its entry (`ornithopoda__thescelosauridae`, now `thescelosauridae`):
`init()` in `core.js` fails on a missing parent. The node was fixed and the validator got rule **T2 (E)**: the parent of
every backbone node is a backbone node or a clade entry.

## 2026-11-25 — Ornithopoda subgroups follow PBDB and English Wikipedia

Eight clade entries were added below Ornithopoda (see `docs/TREE_REVIEW.md`). Placement rule used: the PBDB parent of each genus
checked against the lead of its Wikipedia article; if they differ, the deepest shared clade with `incertae_sedis` (M2).
New tool: `scripts/fetch/clades.py` + `.github/workflows/clades.yml` download Wikipedia revisions and PBDB records of clades
(request in `data/raw/clade_request.json` on a non-main branch), because the shell cannot reach those sites.

## 2026-11-26 — Theropoda I is one volume

The census gave about 409 names; after dropping PBDB synonyms, ichnogenera and egg form-genera, and genera whose PBDB parent is a
maniraptoran group, 267 genera were left in scope (owner: write them as a single volume, no split). Maniraptora other than the
backbone node, birds included, stay for later volumes. A name whose English Wikipedia page is a different subject (Kol, Moros, Dilong,
Thanos, Kurupi, Lepidus, Niebla, Becklespinax) gets `use_wiki: false` or a curation note; names that redirect to another taxon go to
`excluded.yaml` (Angaturama, Dromiceiomimus, Fenestrosaurus, Syntarsus, Yezosaurus).

## 2026-11-27 — Theropoda II is one volume; the harvest gathers scientific articles

Owner (2026-11-26): the next volume of the plan is Theropoda II (non-avian maniraptorans), written whole, without division. The census
base is `Maniraptora^Aves^Avialae,Alvarezsauroidea,Therizinosauria`: PBDB files most birds under Aves outside its Avialae (the first
run with `Maniraptora^Avialae` gave 2,061 genera, birds included) and keeps alvarezsaurs and therizinosaurs outside its Maniraptora.
Result: 222 PBDB genera (12 form taxa), 193 entries; birds (Jeholornis, Sapeornis, Confuciusornis…) stay for the Avialae volume.
The harvest now also collects the scientific literature (owner: survey articles in GitHub Actions with few AI tokens):
`harvest.py --papers` (`"papers": true` in the request) writes `papers.json` (OpenAlex + Europe PMC, per genus: citation, DOI,
open-access status and licence, abstract cut to 1,500 characters) and `oa_figures.json`; `draft_genera.py brief` lists the papers
and `write` accepts `papers: [n]` / `original_paper: n`. Wikipedia pages that are missing, disambiguation pages or about another
subject are asked again as "<Genus> (dinosaur)" (`--wiki-retry`, `"wiki_retry": true`); 15 genera were recovered this way.
`draft_genera.py write` fills an empty type species from the taxobox of the fixed revision, or from the only valid PBDB species, and
says which in `type_species_note`.

## 2026-11-27 — Wikipedia recognition is enough to harvest and write a genus
Owner: genera found only by the Wikipedia census (or waiting in the backbone) must also get entries. `harvest.py` gained
`--wiki-group` (all Wikipedia-only genera of a census group join the normal harvest, listed in `wiki_only.json`) and `--extra`
(named genera, merged into data already harvested); `draft_genera.py` writes genera without a PBDB record (manual authority,
ages, formations, `species_manual`). Avian genera stay for the Avialae volume.

## 2026-11-27 — Avialae volume: scope
Owner: the third volume of the plan of 2026-11-25 (Mesozoic Avialae) is one volume, not divided. It covers the avialans
outside the crown group (Neornithes); Mesozoic crown birds (Vegavis, Asteriornis, Teviornis, Polarornis…) are left for the
Aves volumes, so the crown-bird tree is built once. Ichnogenera and oogenera stay out. Census of 2026-11-27 (census group
`avialae`, PBDB base `Avialae,Aves^Neornithes`, two runs; Category:Ornithurae dropped because it holds Category:Birds):
213 PBDB genera first recorded before 66 Ma, plus Archaeopteryx and Wellnhoferia from the backbone and 23 Wikipedia-only
genera to sort (crown birds, nomina dubia, new genera). Volume folder `entries/avialae`, root `avialae` attached to
`paraves` (the backbone node Avialae became the volume root).

## 2026-11-28 — Aves I volume: root and scope
Volume `entries/aves1` (owner's plan of 2026-11-25, written on the owner's request of 2026-11-27 for the night check): the root is the crown
group Aves (the backbone node became the volume root, attached to Ornithurae of the Avialae volume), with Palaeognathae and
Neognathae → Galloanserae. Living and fossil genera; living genera come only from PBDB (genera with a fossil record) until the owner
picks a source for the full list. `validate.py` H3 now also accepts home-page groups whose node is a volume clade (needed for Aves).

## 2026-11-28 — Aves II volume: root and first drafts
Volume `entries/aves2` (plan of 2026-11-25; written on the owner's request of 2026-11-27): root Neoaves attached to Neognathae of Aves I,
with Charadriiformes and Aequornithes; the backbone node Passeriformes now hangs from Neoaves. Given its size (about 380 PBDB genera), the
genus entries were generated as thin drafts from PBDB data, with curation notes saying so, to be rewritten from the sources batch by batch.

## 2026-11-28 — Living genera in the harvest: Catalogue of Life names, Commons and iNaturalist photos
Owner: the harvest collects names and images of living genera. Names: the Catalogue of Life (latest release, ChecklistBank
dataset 3LR), accepted non-extinct genera under the volume's living base taxa, with authority, family and accepted living species
(`--living`, `col_living.json`); chosen over the GBIF backbone (more provisional names) and per-group lists (one connector per
group). Images: Wikimedia Commons, now including `Category:<Genus>` for living genera, and iNaturalist photographs whose own
licence is CC0, CC BY or CC BY-SA (iNaturalist applies version 4.0), `inat.json`. Rule I2 now also accepts the iNaturalist photo page
as `page`. Entries of living genera that PBDB does not list cite COL as a database source; age Holocene–present, no formations.

## 2026-11-28 — Images of living genera primarily from Commons (owner)

Living genera get their photographs primarily from Wikimedia Commons; iNaturalist photographs (CC0, CC BY, CC BY-SA only)
only fill what Commons lacks. The triage page and `draft_genera.py` list Commons candidates first. The living-only harvest
now reads Commons again (`Category:<Genus>` and sub-categories) for living genera harvested before that option existed.
A proposal to accept every Creative Commons licence (NC and ND) was withdrawn by the owner the same day: rule I3 is unchanged.

## 2026-11-28 — Change the kind of an image, or remove it, from the triage page (owner)

The owner found misidentified images in entries. The triage page's review section for images already in an entry now
also offers the four kinds (move a misclassified image; it returns to `unreviewed`) and "✕ remove" (misidentified or not
acceptable; it is taken out of the entry and shown as rejected among the candidates). Decision files carry them as
`retype` and `remove`; `apply_triage.py` applies them (photo only for living genera, at most 8 per kind).

## 2026-11-28 — Photographs before life restorations; photos in the genus spotlight (owner)

For living genera a photograph of the animal now outranks a life restoration everywhere one picture stands for the
genus: the representative image of the index record (`genus_index` in `build.py`: photo → life not `outdated` → any
life → first image), the thumbnails of clade subgroups, Biota and formation lists (`repImg` in `core.js`), and the
gallery suggestions of `draft_genera.py` (photographs first; Commons before iNaturalist within each kind). The Genus
spotlight of the Index now also takes genera whose picture is a photograph, not only those with a life restoration.

## 2026-11-28 — Up to 15 images per kind, or one per species (owner)

The gallery limit (I1) rises from 8 to 15 images per kind; a genus with more than 15 species may hold as many images
of a kind as it has species, so every species can be shown. `validate.py` (`max_per_kind`), `apply_triage.py` and the
suggestions of `draft_genera.py` use the same limit, which matches the iNaturalist harvest (max(15, species) photos
per genus).
## 2026-11-29 — Aves III volume: several top clades, living species from COL
Volume `entries/aves3` (owner, 2026-11-28: the next two volumes continue the birds). It holds the Neoaves outside Telluraves that are
not in Aves II: Mirandornithes, Columbimorphae, Otidimorphae, Strisores, Opisthocomiformes, Gruiformes and Eurypygimorphae. Recent
genome studies disagree on how these groups are related, so by M2 each sits directly in Neoaves (Aves II). `root` in `_volume.yaml` may
therefore be a list of top clades, each with `parent: null`, all attached to `attach_to` (`validate.py` V1/C1 accept a list).
Genus drafts of living genera list the accepted living species of the Catalogue of Life plus the PBDB species that COL does not list
(fossil species). Type species are taken from the taxobox of the cited Wikipedia revision, also when it gives the original combination
(the species of the genus with the same epithet), or from the only species, or from the only species named by the same author in the same
year as the genus, always with a type_species_note; genera with none of these are left pending, not filled from general knowledge.
`draft_genera.py`: PBDB leaves the minimum age empty for beds reaching the present; such formation items now get 0 instead of null.

## 2026-11-29 — Aves IV volume
Volume `entries/aves4` (owner, 2026-11-28): Telluraves without Passeriformes, root Telluraves attached to Neoaves (Aves II). The
passerines stay a backbone node, now under Psittacopasserae, until their own volume. Cariamiform genera harvested with Aves III (PBDB
keeps them in Gruiformes) are written here from the Aves III raw data. Same drafting rules as Aves III.

## 2026-11-29 — The media branch keeps files other branches need
Two media-fetch runs (Aves III and Aves IV branches) each replaced the `media` branch with their own checkout's images, so
the second erased the 2,451 Aves III files and `pages.yml` failed on main (`media.py pull` found them missing). `media.py
push` now adds to the new snapshot every file of the current `media` branch that the checkout lacks, and media-fetch runs
`media.py pull missing-ok`, which reports missing files instead of failing so that `fetch` downloads them again. Files
no manifest uses may now stay on the branch; R2 still holds only the manifest's files (`media.py sync`).

## 2026-11-29 — Central entry registry with a NEXT section
Owner (2026-11-29): the production queue (`docs/QUEUE_GENERA.md`) said “0 / 2337 genera have an entry” although 3,187 genus
entries exist. `queue.py` only sees the genus nodes still in `data/tree/backbone.json`, and a node is removed when its entry
is written, so written genera never counted; it also knew nothing of thin drafts or of harvested genera left without an entry,
and the committed file was days out of date because nothing ran it. New `scripts/registry.py` writes `docs/REGISTRY.md` and
`data/registry.json` from the entries themselves: every genus and clade entry with its content level (**full** = holotype,
material and biology written; **partial** = one or two still “Not given / Not read”; **thin** = all three missing or marked
*Thin draft*) and review status, a summary per volume, and a **NEXT** section of ordered work units (at most 30 genera each):
genera to write (backbone nodes inside a volume, and harvested genera — PBDB valid names without the ichno/form flags I/F,
Wikipedia-only and Catalogue of Life genera — with no entry, excluded name or node anywhere, counted once in the smallest
harvest), thin drafts to rewrite and partial entries to complete (grouped by clade, depth-first), images (genera without one,
life restorations not yet accepted), and scope checks (harvested genera whose PBDB family is not a clade of the volume).
Volumes go oldest first. `build.py` now runs `queue.py` and `registry.py`, `check.yml` fails when their output is stale,
and the workflows that rebuild or harvest commit them. `docs/NEXT.md` stays hand-written (reasons, open questions);
QUEUE.md / QUEUE_GENERA.md remain the lists for the tree outline outside the volumes.

## 2026-11-29 — Names left out on purpose are recorded (unit write-pseudosuchia-01)
The first NEXT unit listed 24 Pseudosuchia names the volume had left out in November without a record, so the registry
counted them as still to write. Checked one by one against the harvest (PBDB records, fixed Wikipedia revisions):
4 valid genera written (Dollosuchus, Ferganosuchus, Langstonia, Symptosuchus); 10 invalid names added to
`entries/pseudosuchia/excluded.yaml` (Steneosaurus, Fenhosuchus, Pliogonodon and Oweniasuchus as nomina dubia;
Thecachampsoides, Caimanosuchus, Eocenosuchus, Isselosaurus, Rhabdosaurus and Baroqueosuchus as junior synonyms, the last
five from Wikipedia redirects, as in Aves I); the other 10 go to the new `data/census/not_written.yaml`, for names that
§4.3 keeps out of `excluded.yaml`: a misspelling (Capellineosuchus), an ichnotaxon PBDB does not flag (Mehliella), names
of other groups (Browniella, Rileyasuchus) and names with nothing to write from (Lupersuchus, Peipesuchus, Pinaosuchus,
Proalligator, and the prototype backbone nodes Crocodileimus and Domicosuchus, for which an extra harvest found no PBDB,
Wikipedia or literature record). `registry.py` leaves these names out of NEXT and lists them under "Left out on purpose";
a `no source` name returns to NEXT when its item is removed.

## 2026-11-29 — Unit write-sauropodomorpha-01 (31 names)
The 31 Sauropodomorpha names of the unit were checked against a fresh extra harvest (current harvester: Wikipedia retry
as "<Genus> (dinosaur)", papers, open-access figures; contact sheets off to keep `sheets/sauropodomorpha`). Most were valid
genera the first harvest (2026-11-22) had matched to the wrong Wikipedia page or that were named after the volume was
written. 18 entries written: Ahvaytum, Bellusaurus, Bicharracosaurus, Camelotia, Ceratocaudia, Dyslocosaurus, Huayracursor,
Kholumolumo, Nagatitan, Nyana, Qianlong (PBDB and the original article only), Sanpasaurus, Saturnalia, Tiamat, Uragasaurus,
Wamweracaudia, Yuanmousaurus, Zigongosaurus; no images yet (to be chosen on the triage page). 6 names to `excluded.yaml`:
Nopcsaspondylus (nomen dubium), Microsaurops (redirects to Microcoelus), and the nomina nuda Dachongosaurus, Damalasaurus,
Microdontosaurus and Oshanosaurus (Zhao 1983/1985). 6 to `data/census/not_written.yaml`, which gains two reasons,
`replaced name` (Coloradia, preoccupied, now Coloradisaurus) and `not a genus` (Eosauropoda): Galveosaurus (variant
spelling of Galvesaurus), Tapinosaurus (no page), and the backbone nodes Jichuanlong and Wudinglong (no source found).
The backbone node "Huryacursor" was a misspelling of Huayracursor and is removed (docs/TREE_REVIEW.md).

## 2026-11-29 — Open points of units write-pseudosuchia-01 and write-sauropodomorpha-01
Owner: resolve the open points of the two units.
- The four prototype genus nodes with no source at all (Crocodileimus, Domicosuchus, Jichuanlong, Wudinglong) are removed
  from `data/tree/backbone.json` (CLAUDE.md §3, rule 1); they stay listed in `data/census/not_written.yaml` and return with
  an entry when a source is read (docs/TREE_REVIEW.md).
- Langstonia gets the Villavieja Formation (Colombia) from the two PBDB occurrences of its species, which PBDB still files
  as Sebecus huilensis; its age and occurrence count now include the species' four occurrences.
- Image triage: `triage_data.py` no longer offers the Commons files found only through a Wikipedia article that is about
  something else (homonyms such as the emperor Qianlong, Saint Columba or Picus of Roman myth: no taxon word in the
  lead and the genus name not in brackets there). Files from Commons categories are kept; the owner still judges them.
  58 genera of eleven volumes lose such candidates. The 22 new entries of the two units are on the triage page.

## 2026-11-29 — Units write-marginocephalia-01, write-thyreophora-01, write-ornithischia-01, write-ornithopoda-01
The four Ornithischia write units (21 names) were done together, after extra harvests of the backbone genera with the
current harvester (Wikipedia retry, papers; contact sheets off).
- Written (10): Cryptarcus, Miragaia, Minmi (incertae sedis in Thyreophora: Parankylosauria in a recent analysis),
  Zhongyuansaurus, Denversaurus, Jinzhousaurus, Changchunsaurus, Paludohadros, Koutalisaurus (validity disputed), and
  Paulodon, the 2025 genus for Iguanodon galvensis, which Iguanodon no longer lists (M3).
- `excluded.yaml` (5): Eucentrosaurus (→ Centrosaurus), Sauraechmodon (→ Echinodon, in the Heterodontosauria volume),
  Proiguanodon (nomen nudum), Chialingosaurus and Ferganocephale (nomina dubia).
- `not_written.yaml` (6): Hylosaurus (variant of Hylaeosaurus), Euskelesaurus, Priodontosaurus, Nectosaurus and
  Huaxiazhulong (no source), Krzyzanowskisaurus (an archosaur tooth taxon outside the Ornithischia volumes).
- Backbone nodes removed: Huaxiazhulong (no source) and Chialingosaurus (excluded); the written genera replace theirs.

## 2026-11-29 — Units write-theropoda1-01, write-avialae-01, write-theropoda2-01 (17 names)
Done together after extra harvests of the backbone and unharvested genera (current harvester, contact sheets off).
- Written (6): Eodromaeus and Chilesaurus (both incertae sedis in Theropoda), Tromerosaurus (Albertosaurinae), Anteavis,
  Guildavis and Qinornis (both incertae sedis in Ornithurae; Qinornis is Paleocene and stays in Avialae on Mayr's 2007
  reading as a non-neornithine).
- `excluded.yaml` (5): Protoavis, Altispinax (nomina dubia), Teihivenator and Ubirajara (nomina nuda: not validly
  published), Ovoraptor (→ Velociraptor, in Theropoda II).
- `not_written.yaml` (6): Himeoolithus (egg form-genus), Ornithomimidorum (no source), Ingenia, Nemegtia and Bellulia
  (replaced names: Heyuannia, Nemegtomaia, Bellulornis), Yaverlandia (identity unresolved, no volume can place it).
- Backbone node Ubirajara removed; the written genera replace theirs.

## 2026-11-29 — Bird write units: drafts by rule, synonyms by redirect
Owner: resolve all the bird units (about 410 names). A generator (work/aves_gen.py, not committed, like the earlier batch
helpers) applies the Aves III/IV drafting rules to every pending name and writes thin drafts only where they hold:
- Type species read from the taxobox of a Wikipedia page about the genus in its usual bird form, "<vernacular>|<binomial>"
  or "<binomial> (<vernacular>)", including the link target of "[[<target>|<shown>]]"; a binomial in another genus (the
  original combination) is matched to the current species with the same epithet stem; candidates must be known genus names,
  so vernaculars such as "Black francolin" are never read as binomials. Then "type species is ..." in the page text, then
  the only species. Otherwise the genus stays pending (never filled from general knowledge).
- Ages: PBDB occurrences; for fossil genera without any, the ICS units named in the taxobox fossil range of a page about
  the genus (rule M5), with an age note.
Result: 92 thin drafts (56 living genera). 16 names whose Wikipedia title redirects to a genus with an entry, or to a page
that places them in one (the tattlers "formerly had their own genus, Heteroscelus"), go to the senior genus's
excluded.yaml as junior synonyms. Three unnamed formation entries left without genera by the regrouping of shared PBDB
collections were removed. The remaining names and their reasons are listed in docs/NEXT.md.

## 2026-11-29 — Present-day distribution of living genera from GBIF
Owner: add the geographic distribution to the entries of living genera, from GBIF (IUCN and BirdLife range maps allow
non-commercial use but forbid reposting and redistribution, also within derived works, which a public repository and a site
that serves its data would do). New `scripts/fetch/gbif.py` (workflow `gbif.yml`, on demand and monthly), `scripts/distribution.py`
and `tests/test_gbif.py` (also run by check.yml): GBIF backbone match of each living genus, wild occurrence records per country,
and a `distribution` block in the entry (countries, introduced, records, GBIF key, basis, optional summary and note) with a GBIF
database source. Rule: a country with at least 5 records and 0.1 % of the genus's records; introduced when half its records are
flagged so. Validator D1 (E: codes, basis, note when empty, GBIF source) and D2 (S: living genus without distribution). The genus
page gets a "Present-day distribution" card (countries grouped by GBIF region); country names from GBIF's country list.
Owner, same day: a living genus without fossil occurrences is normal. G10 no longer asks a formation (nor a curation note) of a
living genus with no PBDB occurrence, the genus page says "No fossil record of this living genus in the Paleobiology Database",
`draft_genera.py` stops adding the note, and the 296 notes "Living genus with no PBDB record/occurrence: … formations left empty"
were removed from the entries.

## 2026-12-01 — GADM levels 1–3 tried and dropped
Collecting GBIF counts and unit names per GADM level 1–3 made the run far too large (cancelled by the owner). The distribution stays at country level (2026-11-29 rule); the levels code was reverted.

## 2026-12-01 — Distribution map on genus pages
The Present-day distribution card shows a map of the countries with wild GBIF records (owner request). Outlines: Natural Earth 1:50m via the npm package `world-atlas` (public domain), converted by `scripts/make_worldmap.py` to `site/world.json` (~1 MB, loaded only when such a card is opened). Country level only, as the distribution data.

## 2026-12-02 — Aves V and Aves VI: the first passerine volumes
Owner (2026-12-01): prepare two more volumes of about 300–400 genera overnight. Passeriformes, the only bird group left, is
split along its main lineages (~1,400 living genera in all):
- **Aves V** (`entries/aves5`): the passerines outside the songbirds — New Zealand wrens (Acanthisittidae), Old World
  suboscines (Eurylaimides) and New World suboscines (Tyranni, with Tyrannida and Furnariida). Three top clades placed
  directly in Passeriformes (`root` is a list, as in Aves III). 356 names harvested (PBDB has no Tyranni record, so the
  suboscine families are named one by one in the census and harvest).
- **Aves VI** (`entries/aves6`): the songbirds (Passeri, root) outside Passerida — lyrebirds, scrubbirds, bowerbirds and
  Australasian treecreepers placed directly in Passeri; Meliphagoidea; Pomatostomidae; Orthonychidae; Corvides; and
  Passerides with its families outside Passerida (Callaeidae, Notiomystidae, Melanocharitidae, Cnemophilidae). 282 names.
  Passerida (~800 living genera) stay for two or three later volumes.
Same drafting rules as Aves III/IV (2026-11-29), with three additions: a Wikipedia page counts as being about the genus when
its taxobox names the genus even under a vernacular title ("Shrike-tyrant" for Agriornis), but not when its text never
mentions birds (homonyms such as the plant genus Traversia); a binomial in another genus in the taxobox is matched by the
epithet stem without the Latin ending (fusca/fuscus); candidate images named after a binomial of the genus that is not one
of its species (iNaturalist homonyms) and old plates (Keulemans, Gould, Buller, "Extinct birds" 1907, pre-1950 dates) are
not suggested. When the PBDB reference of a genus does not carry the year of its authority, it is cited as literature, not
as the original description. GBIF distribution of the new living genera waits until the GBIF wild-record rule
(branch `data/gbif-wild-rule`) is on main.


## 2026-12-01 — GBIF distribution: observations first, no samples, no captive
The probe (`gbif_probe.py`) showed why implausible countries appeared (*Osteolaemus* in the United States: 29 GenBank/iBOL samples and zoo specimens; *Tomistoma*: Florida fossils catalogued as preserved specimens). New rule: count only human/machine observations minus captive/cultivated/managed ones; specimens only when the genus has fewer than 50 observations; no material samples or plain occurrences. Raw counts are kept per kind, so the rule can change again. Remaining known limit: captive animals that GBIF does not flag (zoo/farm observations on iNaturalist) still count.

## 2026-12-02 — Observations only; native-range filter not possible
Museum specimens no longer count at all (the Tomistoma case: Florida fossils catalogued as specimens). Genera with no observation in a country simply do not list it. A native-range filter from GBIF/COL distributions was probed (`gbif_probe_dist.py`) and rejected: the data are free text ("Africa", "Global", country lists cut off after a few names, e.g. Osteolaemus 'Angola, Benin, Burkina Faso, Cameroon,'), without country codes, so using them as a filter would drop true countries.

## 2026-12-02 — A missing type species no longer blocks a genus entry
Owner (2026-12-02): genera whose type species is not in the sources used are written all the same; the type species is a
pending item. `type_species` may be `''` in a draft: G5 now reports an empty value as a consolidation issue (S), not an error;
a non-empty value must still belong to the genus (E). The draft carries a curation note starting "Type species pending:",
with the name the cited taxobox gives when it is not among the listed species (synonym or older combination). Nothing is
filled from memory (rule 3.2 unchanged). First applied to the 146 such genera of Aves V and Aves VI.

## 2026-12-02 — One command for a new volume; no valid genus left out for lack of information
Owner (2026-12-02): the harvest is one process the owner starts with a clade (or a fraction of a large clade): a census in
PBDB, GBIF and Wikipedia (and the Catalogue of Life for living genera), a triage that keeps the valid genera, a collection of
the data and images the atlas needs, and a raw volume file from which the AI drafts are written; fossil and living genera
go through the same steps. Implemented as `scripts/fetch/atlas.py` and `.github/workflows/atlas.yml`
(`data/raw/atlas_request.json`); output `data/raw/<vol>/census.{json,md}` and `volume.json` beside the files harvest.py
always wrote. Validity: PBDB valid, an English Wikipedia genus article (2026-11-27) or COL living genus, any one is enough;
GBIF-only names are listed as doubtful, not collected, because the GBIF backbone keeps many fossil names no other source
accepts. Owner: "não deixe de criar fichas de gêneros válidos por falta de alguma informação específica" — extending the
type-species decision of the same day, G4 (empty authority), G9 (no age; age.note required), G11 (holotype/material empty,
completeness `unknown`) and G12 (empty biology) become consolidation issues instead of errors; `draft_genera.py write` fills
whatever a batch lacks from volume.json and records the rest as a "PENDING" curation note; `draft_genera.py fill` writes
the genera no batch reached; a `not_written.yaml` item with reason `no source` no longer keeps a valid genus out. The genus
page shows "age not yet established" when an entry has no age. A source stays required (S1): a name no source gives is
not a valid genus.

## 2026-12-02 — Coverage check of a clade: missing lineages and the harvests that fill them
Owner (2026-12-02): a tool that checks whether a clade, usually larger than a volume, is complete in the atlas (no lineage
missing) and reports the missing lineages so a harvest can be run for each. `scripts/fetch/coverage.py` /
`.github/workflows/coverage.yml` reuse the atlas.py census and triage, look every valid genus up across all volumes, group
by order and family, and write ready `atlas_request.json` lines: new volumes for missing lineages, `"merge": true` additions
for partial ones (new in atlas.py: merge keeps a volume's raw files and adds to them). First dry run on the Aves V raw data:
331 of 334 valid genera covered; Pachyplichas, Traversia and Pseudoseisuropsis missing — genera held back for lack of
information, which the rule of the same day no longer allows.

## 2026-12-03 — Aves IX: the gap harvest of Aves is written across the bird volumes
Owner (2026-12-03, scheduled task): the atlas.yml census of the whole of Aves (`data/raw/aves9`) collects only the valid
genera without an entry; every one is written. Rule G2 keeps a genus in the volume of its clade, so the drafts go into the
volume that holds their family or deepest agreed clade (aves1: 79, aves2: 47, aves3: 53, aves4: 91, aves5: 2, aves6: 9, aves8: 1, aves9: 23, avialae: 3); only
families whose place among the crown birds is disputed form the new volume Aves IX, attached to Aves (docs/TREE_REVIEW.md).
Families of an agreed order with no clade entry are not created: their genera sit in that order as incertae sedis, the
family named in `placement_note` (no diagnosis can be written for them from the harvested texts). `draft_genera.py write`
takes `raw_vol` so one harvest can write into several volumes. Junior synonyms whose senior genus a harvested source names
(Wikipedia taxobox or text, GBIF backbone, PBDB) go to that volume's excluded.yaml; the obsolete names the owner listed
as junior synonyms but for which no harvested source names the senior genus (Marila, Erismatura, Chaulelasmus, Olar, Pelidna, Squatarola, Baza, Cyanocephalus, Cryptoglaux, Ceophloeus) go to excluded.yaml under
their PBDB family, with the reference marked pending. Names with no harvested source at all (45, from the Wikipedia
list of fossil bird genera), misspellings, non-genera and non-birds misfiled under Aves in PBDB go to
`data/census/not_written.yaml`; a source found later brings them back (CLAUDE.md §7: only a source is irreplaceable).
Also fixed: `scripts/fetch/atlas.py` loads the standard library's `queue` before putting `scripts/` on the path
(scripts/queue.py shadowed it and stopped the first aves9 run).

## 2026-12-04 — Archosauromorpha harvest written as four volumes
Owner (2026-12-04, request "next two volumes"; Testudinata is the other, on its own branch): the atlas.yml census of Archosauromorpha minus Pseudosuchia,
Pterosauria, Ornithischia, Sauropodomorpha, Theropoda, Aves and Avialae (`data/raw/archosauromorpha`) lists 889 valid genera, of which 674 are turtles
(PBDB puts Testudinata under Archosauromorpha; they form the Testudinata volume). The 227 others are written in four volumes because a volume has one
`attach_to` and the groups sit in different places of the tree: **Archosauromorpha** (rhynchosaurs, allokotosaurs, tanystropheids, prolacertids,
helveticosaurids, the shell-less stem-turtles Pappochelys and Eorhynchochelys, early archosauromorphs of uncertain position; attached to Archosauromorpha),
**Archosauriformes** (proterosuchids, erythrosuchids, euparkeriids, doswelliids, proterochampsians, phytosaurs; attached to Archosauriformes),
**Avemetatarsalia I** (silesaurids, lagerpetids, aphanosaurs and other early bird-line archosaurs; attached to Avemetatarsalia) and **Herrerasauria** (attached to Saurischia).
Archeopelta and Tarjadia (erpetosuchids), Euscolosuchus and Dasygnathoides belong to Pseudosuchia and were written there (rule G2).
Genera whose position is not settled in the cited sources sit in three working groups (`archosauromorpha-incertae`, `archosauriformes-incertae`,
`avemetatarsalia-incertae`: informal, flagged as such in their entries, not taxa) with `incertae_sedis: true`; the backbone's clades of the same groups and the genus nodes
of the written genera were removed (G1). Backbone genera that the census did not list (Asilisaurus, Sacisaurus, Mystriosuchus, Protome; the reason was not checked, the
PBDB base excludes several neighbouring clades) were requested through a merge run of atlas.yml; until it is written their backbone nodes wait under their new clade.
Lagerpetids stay with Avemetatarsalia although 2020 fossils suggest they are pterosauromorphs (Wikipedia, Lagerpetidae revision cited in the entry).
Tooling: `scripts/make_formations.py` now visits volumes written from the harvest of another volume (`SHARED_RAW`), otherwise their genus items got no formation links.
## 2026-12-03 — Testudinata: turtles and their shelled relatives as one volume
Owner (2026-12-03, overnight request): after Aves IX, the next volumes are the stem of Archosauria outside the volumes already
written (Archosauromorpha) and the turtles (Testudinata), the other half of Archelosauria. Testudinata is written whole
(674 valid genera in the harvest: 551 extinct, 123 living; 673 written, Therezinosaurus being a spelling of a theropod), without dividing, as Sauropodomorpha and Theropoda I were; ichnogenera and
oogenera (11 names) stay out. The harvest (atlas.yml, `data/raw/testudinata`) used PBDB `Testudinata`, the Wikipedia turtle
categories of `data/census/sources.yaml`, and `living: Testudines`. The volume attaches to Archelosauria; the backbone leaf
`testudines` is removed because the volume now holds that clade (crown group) below Perichelydia (docs/TREE_REVIEW.md).
The 84 clade entries follow PBDB's families and named clades, nested by the clade articles of fixed English Wikipedia revisions
(clade sources: `data/raw/tree/clade_sources_2026-12-03_testudinata.json`); where PBDB and the literature disagree the
literature wins, and stem groups whose place analyses dispute sit in Mesochelydia, the deepest clade they share (M2).
PBDB "Pan-" clades (total groups, Joyce et al. 2004) are kept as clades above the families they contain. All 673 genera
are thin drafts written from the data alone (`draft_genera.py fill`): summary, size, holotype, material, biology and, for
many, type species are pending. The 120 junior synonyms, nomina dubia and nomina nuda that PBDB lists go to excluded.yaml,
with their senior genus or PBDB parent; Therezinosaurus (a spelling of the theropod Therizinosaurus) goes to not_written.yaml.
Odontochelys is placed at the root as incertae sedis: the cited revision puts it outside Testudinata (Pantestudines).

## 2026-12-04 — No working groups: genera of uncertain position sit in the real clade
Owner (2026-12-04): the clades "Early archosauromorphs of uncertain position", "Archosauriforms of uncertain position" and
"Early avemetatarsalians of uncertain position" broke two rules of the atlas: they were not taxa (false clades pooling unplaced
forms, T1) and the tree names must be English and real. The three entries (`archosauromorpha-incertae`, `archosauriformes-incertae`,
`avemetatarsalia-incertae`) were deleted; their 61 genera (17 + 37 + 7) and 13 excluded names now have the real clade (the volume's
`attach_to`: Archosauromorpha, Archosauriformes, Avemetatarsalia) as `parent`, still with `incertae_sedis: true` and their
placement notes, so clade pages list them under "Incertae sedis". `validate.py`: a genus or excluded name may take the volume's
`attach_to` clade as parent (G2, X2); clade entries whose id or name is an informal grouping are errors (T1), and so are clade
names not in English (L1). This replaces the working-group paragraph of the Archosauromorpha harvest entry above.

## 2026-12-04 — Tree of life: Search opens three levels; new Show button
Owner (2026-12-04): searching a clade opened every subgroup down to the genera, which is unreadable for large clades. Search
now opens the found clade only three levels down (its subgroups, theirs and the next level; deeper groups stay closed and can be
opened by double-click), collapses the rest and centres the result. A **Show** button next to Search does the same for the
selected clade (`SHOW_DEPTH` in `tree-of-life.js`; links from other views that open a group in the tree use the same rule).

## 2026-12-04 — Turtle phylogeny: Testudinata inside Pantestudines; families hold their type genera
Owner (2026-12-04) found two kinds of error in the new volumes. (1) Pantestudines (Archosauromorpha volume) held only
Pappochelys and Eorhynchochelys, while the Testudinata volume hung from Archelosauria beside it: the Testudinata volume now
attaches to `pantestudines` (a volume may attach to a clade of another volume), so the whole turtle line is one clade; Odontochelys,
outside Testudinata in the cited revision, moves from the Testudinata root to Pantestudines (incertae sedis). (2) Families
built from PBDB did not hold their type genus (Proganochelyidae held only Ypomonetikochelys, Proganochelys sat at the
Testudinata root). A family-group name is founded on its type genus (ICZN), so the type genus always sits in its family when
both are in the atlas. Moved, each with the family named in its cited Wikipedia revision: Proganochelys → Proganochelyidae,
Australochelys and Palaeochersis → Australochelyidae, Pelomedusa → Pelomedusidae (was in Panpleurodira), Toxochelys →
Toxochelyidae, Thalassemys → Thalassemydidae, Compsemys → Compsemydidae, Peiropemys → Peiropemydidae, Eurysternum →
Eurysternidae; also Chersobius (a living tortoise left at the root) → Testudinidae and, in Theropoda I, Ceratosaurus →
Ceratosauridae. Desmatochelyidae (PBDB only, no literature) is removed: its type genus Desmatochelys is a protostegid in the
cited revision, and Atlantochelys and Neptunochelys sit in Chelonioidea as incertae sedis. Spelling duplicates merged
(Podocnemidoidae → Podocnemidoidea, Dermochelyoidae → Dermochelyoidea); ranks contradicted by the name corrected
(Kinosternoidea superfamily, Terrestria unranked clade). `validate.py` now lists (T2, consolidation) every family-group clade
whose type genus has an entry outside it; the check matches names by their stem, so it also lists a few unrelated
look-alikes (Picidae / Pica), which are left as they are.


## 2026-12-06 — Formations: a collection named after a formation must also be of its age
Adding the Permian formations of the Synapsida I volume showed that rule (2) of `scripts/make_formations.py` (a PBDB collection
without a formation goes to the formation whose name its collection name contains, same country) also needs the ages to agree:
Pleistocene "Cutler Hammock" (Florida) had gone to the Permian Cutler Formation, "Torrejon Arroyo" to the Permian Arroyo Formation,
and earlier Miocene bird sites at Lufeng (China) to the Jurassic Lufeng Formation, "Santa Fe River" sites to the Santa Fe
Formation, and so on. The collection's beds must now overlap the age span of the formation's beds with atlas taxa (±5 Myr);
otherwise the collection is placed by rules (3)–(4). Formation names read from PBDB occurrences are stripped of spaces (" Sydney
Mines" had no coordinates). Two unnamed-bed entries left without genera by the change (Carrollton, Irvington) were removed (F3).

## 2026-12-06 — Synapsida I: early synapsids and non-cynodont therapsids as one volume
Owner (2026-12-05, overnight request): two volumes for the night, the early reptiles and Synapsida I, with the usual routine
(harvest, clades, genus entries, one pull request per volume), without dividing, ichnogenera and oogenera left out. Synapsida I
holds the synapsids outside Cynodontia: the "pelycosaur" grades (Caseasauria, Varanopidae, Ophiacodontidae, Edaphosauridae,
Sphenacodontidae and the basal sphenacodonts) and the non-cynodont therapsids (Biarmosuchia, Dinocephalia, Anomodontia,
Gorgonopsia, Therocephalia). The census (atlas.yml, PBDB base `Synapsida^Cynodontia`, Wikipedia categories of
`data/census/sources.yaml`) gave 488 valid genera, more than the usual 300–400, and the volume is written whole like Testudinata.
The volume attaches to Synapsida with two roots (Caseasauria, Eupelycosauria); its clades replace the backbone nodes of the same
groups, and the backbone node Cynodontia now hangs from the volume clade Eutheriodontia (a backbone node may have a volume clade
as parent, T2), waiting for its own volumes. 32 clade entries; families whose harvested revisions give no diagnostic features, or
that the literature treats as body types rather than groups (Kannemeyeriidae, Stahleckeriidae, Shansiodontidae), are not written
and their genera sit in the next clade up (M6). Varanopidae stays in Eupelycosauria, its traditional place, with the dispute noted.
483 genus drafts from the data alone, placed by PBDB family or parent mapped onto the volume clades, Wikipedia-only genera by
their article; 106 PBDB junior synonyms to excluded.yaml; eight names to not_written.yaml (PBDB misspellings, the beetle
Dinocephalia from the Catalogue of Life, the tritylodontid Triglyphus).
## 2026-12-06 — Early reptiles: Sauropsida outside Lepidosauria, Archelosauria and the marine volumes
Owner (2026-12-05, overnight request, with Synapsida I): the reptiles not yet in any volume except Lepidosauria — the former
"parareptiles" (millerettids, bolosaurids, acleistorhinids, lanthanosuchids, nycteroleterids, procolophonoids, pareiasaurs), the
mesosaurs, captorhinids and "protorothyridids", araeoscelidians, the early neodiapsids (younginids, tangasaurids, weigeltisaurids,
drepanosauromorphs, choristoderes, kuehneosaurids) and the stem lepidosauromorphs — written whole as the volume `sauropsida`.
Harvest: run 1 (PBDB `Reptilia^…^Lepidosauria^…`) kept the squamates because PBDB ignored `^Lepidosauria`, pulled 1,108 living
squamate genera from the Catalogue of Life and timed out; run 2 excludes Squamata and Rhynchocephalia by name and asks COL only for
extinct families (243 valid genera); runs 3–4 add Eunotosaurus and Mesosaurus (PBDB keeps Eunotosaurus with the turtles, and its
"Mesosauria" is a homonym that returned two teleosaurids). The shared GBIF file changed by run 1 was restored.
Tree: where the cited revisions report disputes, genera sit in the deepest clade the analyses share (M2): Parareptilia,
Procolophonomorpha, Ankyramorpha, Lanthanosuchoidea, Pareiasauromorpha, Younginiformes, Protorothyrididae and Neodiapsida are not
written as clades. The volume attaches to Sauropsida with six roots (Millerettidae, Bolosauridae, Acleistorhinidae, Procolophonoidea,
Pareiasauria, Eureptilia); the tree entries Eureptilia and Diapsida move into the volume; Lepidosauromorpha is a new volume clade under
Diapsida that holds the backbone node Lepidosauria; Archelosauria stays in the backbone under the volume clade Diapsida, and the marine
volumes keep Diapsida as their attachment. 236 genus drafts from the data alone; 35 PBDB synonyms and the nomen inquirendum Actiosaurus
to excluded.yaml; 10 names to not_written.yaml (squamates, a dinocephalian, a poposaur, two possible sauropterygians, two teleosaurids).

## 2026-12-09 — Weighted Genus spotlight (owner)
- Problem: the spotlight drew uniformly from the 3,950 genera with a picture; living birds are 57 % of them and passerines
  32 %, so the column was mostly random passerines.
- Each genus now gets a weight from **fame** (English Wikipedia page views and number of language editions, `fame.yml`) and
  **singularity** (phylogenetic distinctiveness in the atlas tree, an AI-judged size record and an AI-judged oddity, both 0–3
  in a new optional `spotlight` block of the genus entry, rule P1), damped by the square root of the size of its spotlight
  group (`data/spotlight.yaml`). Draw: weighted sampling without replacement, ≤2 cards per parent clade, ≤5 per group.
- Distinctiveness alone is not enough: the most distinct genera are passerines of one-genus families (Notiomystis, Dulus,
  Hypocolius…), because bird families are finely split; the group damping is what brings passerines from 32 % to ~16 % of the draw.
- Size records are judged by the AI, not computed, because few entries have sizes (445 lengths, 225 masses); the same pass
  fills missing sizes from the cited Wikipedia revision. Until it has run, the top/bottom 2 % of sizes in a group count as records.
- The AI pass runs at night as a scheduled task, so the owner's daytime credits stay for writing entries.
## 2026-12-10 — Synapsida II: cynodonts outside the crown mammals as one volume
Owner (2026-12-09, overnight request): two more volumes built during the night with the usual routine (harvest, clades, genus
entries, one pull request per volume). Claude chose the next two lineages of the synapsid line, left open by Synapsida I:
Synapsida II, the cynodonts outside crown Mammalia (procynosuchids to the mammaliaforms: morganucodonts, docodonts, haramiyidans),
and Mammalia I, the crown mammals outside Theria. The census (atlas.yml, PBDB base `Cynodontia^Mammalia`, Wikipedia categories of
`data/census/sources.yaml`) gave 202 valid genera; run 2 added Triglyphus (set aside in not_written.yaml while Cynodontia had no
volume); Kirtlingtonia, also harvested in run 2, is a PBDB synonym of the euharamiyidan Kermackodon and goes to the excluded
names of Mammalia I. The volume attaches to the Synapsida I clade Eutheriodontia with the root
Cynodontia; the backbone node Mammalia hangs from its clade Mammaliaformes. 29 clade entries; genus drafts from the data alone,
placed by PBDB family or parent mapped onto the volume clades and by the cited revisions where they differ (docs/TREE_REVIEW.md);
33 PBDB junior synonyms to excluded.yaml; Sanshuilophus (a placental) and Akidolestes (a spalacotheriid, Mammalia I) to
not_written.yaml. PBDB marks the Rhaetian cynodont Mitredon as extant: written as extinct with a curation note.

## 2026-12-10 — Mammalia I: crown mammals outside Theria as one volume
Owner (2026-12-09, overnight request, with Synapsida II). The census (atlas.yml, PBDB base `Mammalia^Theria`, COL Monotremata for the
living genera) first ran without its `sources.yaml` group and read the Wikipedia categories of every mammal family; run 2 with the
group gave 394 valid genera. PBDB keeps some therians outside its Theria (dinoceratans, ptolemaiidans, Australian Oligocene
marsupials, Cenozoic genera left in Mammalia without a family): 26 of them, and the Wikipedia matches Echidna (the monotremes; the
genus is a moray eel) and Volaticotherini (a clade name), go to not_written.yaml, waiting for the Theria volumes; ten mammaliaforms
outside Mammalia (Late Triassic haramiyidans, shuotheriids, Erythrotherium, Tikitherium, Kalaallitkigun…) are left to Synapsida II.
The volume attaches to the backbone node Mammalia with five roots; Theria hangs from its clade Cladotheria. 49 clade entries; 356
genus drafts from the data alone, placed by PBDB family and by the cited revisions (docs/TREE_REVIEW.md); the three living genera
(Ornithorhynchus, Tachyglossus, Zaglossus) carry their GBIF distribution; 37 PBDB junior synonyms to excluded.yaml (Kirtlingtonia,
a synonym of Kermackodon, is therefore removed from Synapsida II).

## 2026-12-11 — Afrotheria as one volume, without the South American native ungulates
Owner (2026-12-11, overnight request): two more volumes built during the night with the usual routine. Claude chose the next
lineages of the mammal line after Metatheria I and II: Eutheria I (therians outside Metatheria and Placentalia) and Afrotheria, the
first placental volume. The census (atlas.yml, PBDB base `Afrotheria`, COL Proboscidea, Sirenia, Hyracoidea, Tubulidentata,
Afrosoricida and Macroscelidea) gave 559 valid genera, but PBDB's Afrotheria holds the South American native ungulates (273 genera of
Notoungulata, Astrapotheria, Xenungulata and Pyrotheria), which the atlas tree places in Panperissodactyla, and Paleogene apheliscids,
louisinids, amphilemurids and adapisoricids that it puts in Macroscelidea (32 genera; their own revisions place them elsewhere).
Both sets, the desmostylians and Phenacolophus go to not_written.yaml for later placental volumes; the volume keeps 245 genera
(merge runs added the ptolemaiidans Kelba and Cleopatrodon, which Mammalia I had parked, the 2021 sengis Rukwasengi and
Oligorhynchocyon, and the backbone sengi Galegeeska). 27 clade entries from the cited Wikipedia revisions and PBDB
(data/raw/tree/clade_sources_2026-12-11_afrotheria.json); genus drafts from the data alone, placed by PBDB family and by the cited
revisions (docs/TREE_REVIEW.md); 109 PBDB junior synonyms and dubious names (Halitherium, Pachyspondylus, Hypsamasia…)
to excluded.yaml.
## 2026-12-12 — Eutheria I: the eutherians PBDB keeps outside Placentalia
Owner (2026-12-11, overnight request, with Afrotheria). Run 1 of atlas.yml (clade Eutheria minus Placentalia) ran out of time: COL has
no Placentalia, so "Eutheria" brought the 1,219 living placental genera, and the Wikipedia category "Prehistoric eutherians" holds 691
fossil placentals. Run 2 collected only the 235 genera PBDB keeps outside Metatheria and Placentalia (PBDB base
`Theria^Metatheria^Placentalia`) and seven Wikipedia-only stem eutherians (Altacreodus, Bayshinoryctes, Cokotherium, Microtherulum,
Protungulatum, Prozalambdalestes, Quadratodon), with a COL base that has no living genera. The volume therefore holds the Cretaceous stem
eutherians and the Paleogene "archaic" groups PBDB puts outside the crown (pantodonts, taeniodonts, tillodonts, apatemyids,
palaeoryctids, didymoconids, leptictids, cimolestids); dinoceratans, mesonychians, arctocyonids and other condylarths stay in the tree
outline for the placental volumes. 14 clade entries from the cited Wikipedia revisions and PBDB
(data/raw/tree/clade_sources_2026-12-12_eutheria1.json); 235 genus drafts from the data alone; 39 PBDB synonyms and dubious names to
excluded.yaml; seven Jurassic–Early Cretaceous cladotheres (PBDB Eupantotheria and relatives) to not_written.yaml for Mammalia I. PBDB
marks Zhelestes as extant: written as extinct with its last appearance at the end of the Coniacian.

## 2026-12-12 — Explore mode, opened from the Index
Owner (2026-12-12): an "explore" mode showing many creatures in a grid, each with a short description taken from the entry, the
group it belongs to, the period in which it lived and its picture, entered through a button on the Index page. `#explore`
(`site/js/explore.js`) uses only the light index (`data.json`): the entry's `summary` is the description, the spotlight group and
parent clade are the group, the ICS intervals and ages are the period. Genera without an image are left out, and the cards are dealt
with the spotlight weights (`sp`) so that famous and unusual genera come first without one family filling the page.


## 2026-12-13 — Xenarthra and the South American native ungulates as overnight volumes
Owner (2026-12-12, overnight request): two volumes built during the night with the usual routine (harvest, clades, genus drafts,
one PR per volume) and kept compatible with each other and with the nightly improvement PR. Claude chose the placental groups
after Afrotheria that are each one volume: Xenarthra (311 genera, 15 living) and the South American native ungulates, whose
273 genera Afrotheria had parked in not_written.yaml. The South American ungulates PR is stacked on the Xenarthra branch
(its base is `data/xenarthra`), because both touch the same South American formations, the backbone, the media manifest and the
generated site files: merged in that order, neither needs a rebuild after the other.
Xenarthra follows the molecular classification where PBDB keeps the older one (glyptodonts inside Chlamyphoridae; Megalocnidae,
Choloepodidae and Scelidotheriidae as families; docs/TREE_REVIEW.md).
South American native ungulates (volume `sanu`): the five orders conventionally grouped as South American native ungulates
(Notoungulata, Litopterna, Astrapotheria, Pyrotheria, Xenungulata) as one fossil-only volume of 360 genera, five roots attached to
Panperissodactyla; "Meridiungulata" is not used as a clade (doubtful monophyly). Diadiaphorus is written although PBDB sinks it
into Proterotherium (its revisions treat it as valid; M1 note), and pre-1950 restorations suggested from Commons (Knight, Harder,
Abel) are removed from both volumes.

## 2026-12-13 — Taxa of a place grouped by the tree, not by volume

Owner: the taxa listed in a formation entry and in the Biota card were grouped by the volume they came in with (Theropoda I,
Aves VII…), which says nothing about the animals. They are now grouped by clades of the tree of life (`taxonTree` in
`site/js/core.js`): the subclades of the clade that holds the whole list, each group of more than 12 taxa split again (at most
4 levels), every group named by the least inclusive clade of its members; a subclade with 95 % (or all but two) of its group's
taxa is skipped so chains such as Coelurosauria → Maniraptora → Paraves do not add empty levels. Real clades only (T1):
genera sitting directly in a clade stay under that clade's name.

## 2026-12-17 — Group pages in the style of the start page

Owner: every group linked from the start page gets a page in the start page's style. Done as `entries/pages/<node>.yaml`
(lead, intro, hero picture, cards of subgroups, sources), drawn on top of the node's entry (which follows below, so
classification, subgroups and genera stay). Text from the fixed Wikipedia revisions already harvested; pictures are the free
lead pictures of the cited articles, licence-checked by `scripts/fetch/page_media.py` and captioned after a visual check. Cards
link a tree node only where the tree has it; others are plain pictures. Rules H1–H3 extended to these pages (CLAUDE.md §4.10).

## 2026-12-19 — Site redesign "Noturno" (owner)

Owner chose, after comparing three visual directions and several tree layouts on a design canvas: a near-black theme
(ground `#0f1318`, cards `#171c23`, text `#ece7dc`, amber accent `#e8b04b`, ICS chart colours for time), Spectral for titles
and DM Sans for the interface, instead of the cream-and-rust look. Every colour is a CSS variable in `site/css/atlas.css`.
Navigation: one bar (Home · Explore · Tree of life · Map · Timeline · Formations · Index · About) with the search in the
header, and a thin strip of the ICS periods under it; the outline of the tree stays beside entry pages only. Tree of life:
two layouts replace Linear / Radial — **Growing tree** (grows from the ground up in levels, branches as thick as the number of
genera they carry, genera with an entry shown by their picture in a medallion) and **Through time** (rows of the outline on
an ICS time axis fitted to the open groups; genera without dates keep their row, marked undated). The owner dropped the plain
outline/cladogram view as redundant with these two. Start page: hero picture with the title panel over it and picture cards.
Other pages keep their layout with the new theme; their redesign (entry pages, Explore, Index…) follows in later PRs.


## 2026-12-20 — Timeline folded into the tree; one page column (owner)

- The Timeline view and the tree's "Through time" layout were redundant: the owner chose to **remove the Timeline** and keep
  Through time as a layout of the Tree of life. `site/js/timeline.js` and the "Timeline" tab are gone; `#time` now opens the
  tree in Through time. Lost with it: the Diversity spindle and the rank-resolution menu (open and close groups instead).
- Through time rebuilt: outline rows with indented names on the left, the ICS axis fixed at the top while the rows scroll
  (before, axis and labels scrolled away and text became unreadable in large groups).
- "The tree loses its root": both layouts now show the path from Life to the group drawn above the view, and the Growing
  tree draws the ancestors as its trunk down to Life; each step widens the view.
- Pages were misaligned, with empty space at the edges: every full-width page now uses one centred column aligned with the
  header (CSS `--col` 1560 px, `--gut` 32 px); About shows its cards in two columns.

## 2026-12-20 — Index second in the menu; full-size pictures on the start page (owner)

- Navigation order: Home · Index · Explore · Tree of life · Map · Formations · About.
- The group cards of the start page ("Life") and of the group pages load the full image instead of the 240-px thumbnail,
  which looked blurred at the cards' size. Everything else keeps the thumbnails.

## 2026-12-20 — Radial layout back in the tree of life (owner)

- The radial layout removed with the 2026-12-19 redesign returns as a third layout of the tree of life, between
  "Growing tree" and "Through time", in the same scheme as before: centred on the group drawn, one ring per level,
  arc-then-straight branches, tip names pointing outwards, coloured sectors with group names and genus counts.
- It follows the new conventions: drawn from the same group as the other layouts (path from Life above the view,
  ↑ Parent group, Root), colours of the "Noturno" theme (each first subdivision keeps one colour), entry pictures in
  round medallions.

## 2026-12-20 — Readable names in the tree of life (owner)

- Names in the Growing tree and the Radial layout no longer shrink with the zoom below about 12.5 px on screen: when the
  view is zoomed out they grow in tree units, capped by the spacing of the tips. Slightly heavier type and a wider dark halo.
- Radial: the coloured band is sized for the longest tip name, the fit leaves room for the sector names, and the names of
  open inner groups run along their ring instead of across the branches.

## 2026-12-20 — Growing tree: compact and upright

Owner: the Growing tree spread its branches too far sideways and left the vertical space unused, and branches seemed to
lose their connection with the root; the genera of a group should still fan out horizontally, but the groups should be
placed more vertically so their spaces overlap and the tree is more compact and readable.
- The tips of a group still fan out side by side above it with slanted names; a fan of more than 16 tips wraps into rows,
  each higher up a stem that runs through the free middle of the rows below.
- Sub-groups stand one level up, left and right of the group's central leader, and are stacked in tiers up the leader (the
  group's own fan may go above all tiers) whenever that brings the group's block nearer 0.75 times as tall as wide. Groups at
  different heights share the same horizontal space. (A first try with genera on vertical twigs was dropped the same day.)
- Branches are drawn with their thickness measured across the branch (before, a ribbon widened sideways thinned to a
  hairline where it ran flat), and each starts from a round joint in its parent's node.

## 2026-12-20 — Growing tree: sub-groups lead, basal genera form a base branch

Owner: taxa of the same level (in the same group) should stand at the same height; included clades should be higher than the
genera placed directly in the group: the sub-groups sprout and lead the tree, the basal forms make a base branch.
- The tiers of sub-groups are gone: all sub-groups of a group stand one level up, at the same height (level height 300 units).
- The genera and closed groups placed directly in a group form a side branch at its base, on the left (a fan rising from 40
  units above the node, names slanted; more than 10 tips wrap into rows up the fan's stem).
- Compactness now comes from packing blocks against each other's outline (bands of 20 units): a block's high parts may
  stand over a neighbour's low base branch.

## 2026-12-20 — Growing tree: taller, narrower fans

Owner: make large trees such as Mammalia more vertical while keeping the rules above (same-level groups at one height,
sub-groups leading, basal genera on a base branch).
- With every group of a level on one row, the width is set by the fans at the top, so fans now wrap into as many rows as
  keep them about 0.6 times as wide as tall (at least 3 tips a row), instead of at a fixed 10 tips.
- A fan of several rows has its stem on the left, every row fanning out to the right and starting above the names of the
  row below, so names never cross the stem or the branches.
- Slanted names are outlined along their slant when blocks are packed; a group's own name is measured at the largest name
  size. Tip spacing 58 units.

## 2026-12-20 — Growing tree: genera of a group in one row, sub-groups above in tiers

Owner (replacing the two entries above): sub-groups may stand at different heights, but all genera placed directly in the
same group stand at the same height, and the sub-groups grow higher than those genera.
- A group's genera (and closed groups) form one row only (no wrapping), a fan with slanted names on a low side branch at the
  group's base, on the left.
- Its sub-groups are stacked in tiers up a central leader, always above that row; the number of tiers is the one that
  keeps the block nearest 0.75 times as tall as wide (a small cost per extra tier); a tier with one sub-group puts it on
  alternate sides. The leader's lane is kept free over the whole height of the tiers.
- Blocks are still packed against each other's outline, so the base branch can tuck under a neighbour.

## 2026-12-21 — Growing tree: deepest lineages on the axis, sub-groups just above the genera

Owner: in a clade, the sub-groups should stand slightly above the genera placed directly there; the deepest branches (the
longest path to the farthest genus) should stand in the centre of the tree and the shallower ones at the sides.
- A group's row of genera stands lower (tips 120 units above the node, was 160) and its sub-groups at 240 (was 260), so
  the sub-groups stand visibly but only a little above the genera (a first try with 160/200 left them at the same height).
- Sub-groups are ordered by depth (ties: more genera): shallow ones in the lower tiers and furthest from the leader, the
  deepest in the top tier standing on the leader itself, continuing the axis (Pterosauria → Monofenestrata → Pterodactyloidea;
  Mammalia → Trechnotheria → Cladotheria; Aves → Neognathae → Neoaves).
- Same day, owner: still not visible enough; sub-groups raised by twice a medallion (2 × 46 units) to 340 above the node,
  the row of genera staying at 120.
- Same day, owner: closed sub-groups (e.g. Azhdarchoidea inside Pterodactyloidea) still stood in the row of genera, at the
  same level. They now count as sub-groups: only genera form the base row, and the closed sub-groups of a group all stand
  together in its first tier, above that row; only open sub-groups are spread over tiers.
- Same day, owner: the genera placed directly in a group are split in two halves, one on each side of its sub-groups,
  each genus on its own branch from the group's node (no shared base branch), so they do not look like a natural clade.
  Same height as before (120 above the node).

## 2026-12-21 — Tree of life, Through time: two modes (owner)
"Through time" gets two modes. **Tree + ranges** keeps the rows and range bars and adds the tree scaled to time (each open
group a node at its oldest record, branches to its members' first records). **Diversity** shows only groups, as spindles on a
vertical time axis (oldest at the bottom), each as wide at each time as the number of its genera alive then, branching from its
parent group at its oldest record (a Romer-style spindle diagram). Width is linear by default, with a square-root option so very
large groups (living birds, therians) do not flatten the others. Counting genera alive per time step was chosen over a constant
width equal to the total genus count, since the vertical axis is time.
- Same day, owner: in Tree + ranges the sub-groups of each group are ordered by age (oldest first record at the top), then
  the genera placed directly in it, also by age; undated ones last.

## 2026-12-21 — Start page hero in high definition (owner)
The stromatolite picture at the top of the start page now fills the screen and looked soft (960-px Commons thumbnail).
The hero is kept in high definition: page_media.py downloads the original again at up to 2560 px when the stored file is
narrower than 1800 px (img/home/<name>-hd.webp). Group cards keep 960 px.

## 2026-12-21 — Tree of life: opening a clade never prunes the tree (owner)
Search, Show and coming back to the tree from another entry closed every other group and redrew the tree from the clade
opened. Now opening a clade only adds to the tree, in every layout: what is open stays open, and a clade outside the group drawn
widens the view to the least inclusive group that holds both. Coming back with the same selection finds the tree as it was left.
Only closing a group by hand, Prune and Collapse all make it smaller; after Collapse all the next clade opened is the root again.

## 2026-12-22 — The check scales with the change, not with the atlas (owner)
With 25,500 entry files `check.yml` took 11 to 21 minutes. Nearly all of it was reading YAML: the slow Python parser, the
whole atlas read again by each step, `validate.py` run twice, and, inside it, the clades of every volume read again for each
volume (a cost that grew with the square of the number of volumes). Now:
- `scripts/entries_io.py` reads entries with the C parser (same result on every file of the atlas) and keeps them parsed
  in `.cache/`, under the hash of each file's text; `fmt.py` keeps the same way which texts are already canonical.
  `check.yml` carries `.cache/` from run to run. No rule was dropped: each one still looks at every entry.
- `validate.py` runs once (its last line already counts the consolidation issues) and reads the backbone and the other
  volumes' clades once.
- A new push to a branch cancels the check of the previous push. New generated files that were not committed (for example
  `site/g/<Genus>.json`) now fail the check; before, only changed files did.

## 2026-12-22 — Lepidosauria is cut into volumes; the first is not about living lizards (owner)
The owner chose, after the rodents, Lepidosauria I = Rhynchocephalia, early squamates and Mosasauria, to finish the marine reptiles and the
fossil side first. The census gives 1,907–1,919 valid genera (about 1,210 living), so the living lizards and snakes, with the fossils
of their groups, need several volumes. A fossil squamate goes into Lepidosauria I when it belongs to Paramacellodidae, Polyglyphanodontia or
Mosasauria, or when no recent study in the harvested sources ties it to a living superfamily; the others wait for their group.

## 2026-12-22 — How the living lizards are cut into volumes
The owner asked for the next two volumes without choosing. Following the queue of Lepidosauria, they are Lepidosauria II = Gekkota, Dibamidae and
Iguania, and Lepidosauria III = Scincoidea and Lacertoidea (with the amphisbaenians). Anguimorpha (about 110 genera) and the snakes (about 725) follow.

## 2026-12-23 — Species lists of living genera join PBDB and the Catalogue of Life
`draft_genera.py` took the species of a living genus from PBDB alone when PBDB listed any, so *Gekko* had one species instead of about a hundred.
It now adds the accepted living species of the Catalogue of Life to the PBDB ones. Applied to Lepidosauria II and III; the older volumes with
living genera (mammals, birds, turtles, crocodiles) still have the short lists.

## 2026-12-23 — Figures and drawings of fossils are not life restorations (owner)
The owner saw many fossil drawings and photographs under "Life restorations". Cause: `img_kind` in `draft_genera.py` read every
"illustration", "drawing" or "reconstruction" as `life` (and even the "life" of "wildlife") before it looked for words such as skull or
holotype, and sent anything mentioning a skeletal to `skeletal`; nobody then checked the guess on the picture. All 3,635 images of
kind `life` were looked at on contact sheets: 587 moved to `fossil`, 90 to `skeletal`, 79 (living animals) to `photo`; 10 pictures of
something else (a chameleon, a fish, mythological figures, the sensory homunculus…) were removed. A text search of the other kinds
brought 57 restorations back to `life`. `img_kind` now names bones first; tests in `tests/test_img_kind.py`. Images the owner had
already accepted were not touched. Still open: the kinds `fossil` and `skeletal`
were only searched by text, not looked at one by one.

**Museum sculptures are kept** (owner, same day; §4.4 used to refuse them): the 38 found (31 genera) all show the animal in the flesh and
stay `life`; a sculpted, replica or reconstructed skeleton is `skeletal` (13 of the 587 above moved on from `fossil`). The automatic
suggestions still skip files named "model" or "sculpture"; they can be added by hand.

## 2026-12-23 — Search for the life restorations the script missed (owner)
The owner asked for the restorations the script had not caught and for a script that catches more. An image classifier (ResNet-50 features and
logistic regression, trained on the pictures checked the same day; not part of the repository) ranked the images of kind `fossil` and `skeletal`
and the harvested Commons candidates of the extinct genera that no entry used; everything it scored 0.3 or more was looked at on contact sheets.
- In the entries: 229 restorations were filed as `fossil` or `skeletal`, and 127 photographs of living animals as `fossil`; 7 pictures of namesakes removed.
- Not in the entries: 2,214 restorations added, `unreviewed`. Left out: charts, stamps, theme-park statues, restorations before 1950,
  toys, flipped or transparent copies, scenes named after another genus.
- `img_kind` now knows the palaeoartists of Commons, the initials they add to file names and words in other languages; on the checked
  pictures it names 86 % of the restorations (61 % at the start of the day). `BAD_IMG` dropped any picture whose description
  mentioned a clade, a diagram or a comparison: only pictures that are one are dropped now. `auto_images` keeps up to 8
  restorations whatever the number of fossils. Pictures of unknown kind are listed for a look instead of dropped in silence.
- The image store passed 2 GB, the most GitHub takes in one push, and `media.py push` sent all of it every time: it now sends only the new files.

## 2026-12-24 — Anguimorpha and the first snakes
The owner asked for the next two volumes without choosing. They are Lepidosauria IV = Anguimorpha (117 genera) and Lepidosauria V = the snakes outside
Caenophidia, fossil and living (186 genera). The snakes have about 700 valid genera, too many for one volume: Caenophidia (about 500) follows in two more, cut between
its families. Until then its genera stay in the tree outline, under the volume clade Afrophidia.

## 2026-12-24 — Caenophidia in two volumes (owner)
The owner approved the split of the advanced snakes: Lepidosauria VI = Caenophidia outside Colubridae (212 genera) and Lepidosauria VII = Colubridae.
Colubridae is taken in the wide sense of the Reptile Database, with natricines and dipsadines as subfamilies, as the tree outline already had it.

## 2026-12-24 — Two genera with one name: the literature decides (Fordonia)
The owner asked to settle Fordonia. The name belongs to the snake (Fordonia Gray 1842); the Eocene mammal Fordonia Marandat 1989 is a junior
homonym, and Prokofiev (2023, Munis Entomology & Zoology 18(1): 696–697) already replaced it with **Ypresocyon**. The mammal's entry is renamed and
the snake gets the entry Fordonia. PBDB still uses the old name, so the entry carries the optional field `pbdb_name`, which `make_formations.py` and
`triage_data.py` read to find its occurrences. For other homonyms: look for a published replacement name first; never coin one here.

## 2026-12-24 — Two amphibian volumes after the amniotes: Tetrapoda I and Lissamphibia I
The owner asked for the next two volumes without naming them. The amniotes are complete, so the next groups along the tree were taken: **Tetrapoda I** (four-limbed
vertebrates outside the amniotes and the living amphibian groups, all extinct) and **Lissamphibia I** (salamanders, caecilians, albanerpetontids and frogs
outside Neobatrachia). Neobatrachia, with most living frogs, is left for its own volumes. Tetrapoda is used in the wide sense, for all vertebrates with limbs, so the Devonian forms
are in; fish-like relatives are out. A volume may have several roots under one `attach_to` clade (here nine under Tetrapoda).

## 2026-12-24 — A second homonym settled by a published name (Nevobatrachus)
Same rule as for Fordonia: the Cretaceous frog Cordicephalus Nevo 1968 has a published replacement name, **Nevobatrachus** Mahony 2019, so its entry carries that
name and `pbdb_name: Cordicephalus`.

## 2026-12-25 — Blocked artists (owner)
The work of an artist on the list is not used in the atlas. For the first name on it, 21 pictures (one in each of 21 genera) are taken out of the entries, the media store and the triage page,
and `data/blocked_artists.yaml` keeps the work out from now on (rule I8), even when its licence would allow it. The raw Commons metadata in `data/raw/`
stays as downloaded (it holds no pictures and is never edited by hand); every script that reads it skips those files.

## 2026-12-25 — The About page says how AI is used (owner)
A card says what the AI model does (drafts text, looks at candidate pictures to sort them, helps with the code) and what it does not (make or alter pictures; the atlas trains no
model). A second card tells artists how to have their work taken out, whatever its licence. Keep both true: update them when the way of working changes.

## 2026-12-25 — Neobatrachia in two volumes
The owner asked for the next two volumes without naming them. The next group along the tree is Neobatrachia, the modern frogs, with about 500 genera: too many for one volume. It is cut at its
largest natural division: **Neobatrachia I** = the modern frogs outside Ranoidea (hyloids, southern frogs, Seychelles and purple frogs, ghost frogs) and **Neobatrachia II** = Ranoidea.
Neobatrachia I takes over the tree node; Neobatrachia II hangs from its root clade.

## 2026-12-25 — The harvest reads the articles of single-species genera
English Wikipedia often covers a genus with one species under the species' name. `harvest.py` marked such articles as "not about the genus" and the drafts lost their text and source. `about_genus`
now accepts them ("the only species in the genus X"), and pages are also asked for as "<Genus> (frog)". Older volumes still miss these articles (about 20 genera in each reptile and amphibian volume checked).
A merge run of `atlas.py` for a few genera no longer overwrites what `census.json` knew about the others.

## 2026-12-25 — Hylarana split, and genera the Catalogue of Life does not have
*Hylarana* is kept to four species and the nine genera split from it in 2015 have their own entries, although Amphibian Species of the World put them back in 2023: English Wikipedia and AmphibiaWeb keep them. Each entry
has a note; the owner may prefer one large genus. Genera split so recently that the Catalogue of Life still files their species elsewhere (*Rohanixalus*, *Wijayarana*, *Phrynoderma*, *Orixalus*) also have entries.

## 2026-12-25 — After the amphibians: Sarcopterygii and the first ray-finned fishes
The owner asked for the next two volumes without naming them. The amphibians are complete, so the next groups along the tree are the bony fishes: **Sarcopterygii** (lobe-finned fishes outside
Tetrapoda, about 300 genera) and **Actinopterygii I** (ray-finned fishes outside crown Neopterygii: bichirs, sturgeons, "palaeoniscoids", saurichthyids and the extinct lines leading to Neopterygii).
All ray-finned fishes outside the teleosts would be about 750 genera, too many for one volume, so gars, bowfins, pycnodonts, semionotiforms, pachycormids and aspidorhynchids follow in a volume of their own, then the teleosts.
Fishes from the stem of all bony fishes (Andreolepis, Lophosteus, Dialipina, Ligulalepis, Megamastax, Eosteus) stand directly in Osteichthyes, in the Sarcopterygii volume.

## 2026-12-25 — PBDB bases with several exclusions
In a PBDB `base_name` such as `A^X,B^A` the exclusions apply to every base of the list, not to the one they follow: the second base removed the first. Give one base per request, or list the orders wanted.

## 2026-12-25 — After the early ray-finned fishes: Actinopterygii II and Teleostei I
The owner asked for the next two volumes without naming them. **Actinopterygii II** takes what was left before the crown teleosts: gars, bowfins, pycnodonts, pachycormids, aspidorhynchids, ichthyodectiforms and the other stem
teleosts (about 490 genera). **Teleostei I** opens the crown teleosts with its two first living branches, Elopomorpha (tarpons, bonefishes, eels) and Osteoglossomorpha (bonytongues, elephantfishes), about 390 genera; the other teleosts follow.
Three PBDB names already used for other animals carry their published replacement names, with the old one in `pbdb_name`: *Texasensis* (Callodus), *Mercediella* (Camposichthys) and *Thurmondella* (Paramicrodon).

## 2026-12-25 — After Teleostei I: the otocephalans in volumes II to IV
The owner asked for new volumes to run in parallel (four, then three) without naming them, to be merged after Actinopterygii II and Teleostei I. The next group along the tree is Otocephala: **Teleostei II** = Clupeomorpha,
Alepocephaliformes, Gonorynchiformes and the stem members of Otophysi; **Teleostei III** = Cypriniformes; **Teleostei IV** = Characiformes and Gymnotiformes. Siluriformes (about 500 genera) are left for the volume after them.
Volumes III and IV hang from Otophysi, a clade of volume II. Drawings and engravings of living fishes are filed as `life`, since `photo` is kept for photographs (§4.4).

## 2026-12-27 — After Teleostei IV: catfishes in volumes V and VI, first euteleosts in VII
The owner asked for three more volumes without naming them; the tree goes on. Siluriformes (about 575 genera) are cut at the suborder **Siluroidei**: **Teleostei V** = the order itself, Loricarioidei and the basal genera (it owns the
clade Siluriformes); **Teleostei VI** = Siluroidei and Andinichthyidae; **Teleostei VII** = Euteleostei outside Acanthomorpha (about 340 genera). Acanthomorpha come next and need a division of their own.
Pictures of more than 15 per kind are cut to the limit of I1 when the batch is built.

## 2026-12-27 — GBIF "doubtful" does not remove a Catalogue of Life genus
`scripts/fetch/atlas.py` left out living genera that the Catalogue of Life accepts when GBIF listed the name as doubtful, against the rule that COL is enough. Ten catfish genera were lost this way.
Now only GBIF synonyms are skipped, and not even those when the name is given in `extra`. A genus COL accepts without any species is checked by hand: excluded when Wikipedia files its species elsewhere, written with a note otherwise.

## 2026-12-28 — The spiny-rayed fishes begin: Teleostei VIII, IX and X
The owner asked for three more volumes without naming them; the tree goes on with Acanthomorpha, divided along its branches (after Near and colleagues 2012 and Betancur-R and colleagues 2017, as summarised in the cited Wikipedia revisions):
**Teleostei VIII** = all acanthomorphs outside Percomorpha, with Ctenothrissiformes (about 350 genera); **Teleostei IX** = the first percomorphs, Ophidiiformes, Batrachoididae and Gobiiformes in the wide sense (about 560);
**Teleostei X** = Syngnathiformes and Scombriformes (about 300). Volume IX hangs from Acanthopterygii of volume VIII, volume X from Percomorpha of volume IX: merge in that order.
Left for later volumes of percomorphs: Anabantaria and Carangaria (with the billfishes and Palaeorhynchidae), Ovalentaria, and Eupercaria, which needs a division of its own.

## 2026-12-28 — PBDB "form taxon" flags on living genera
PBDB flags some living genera with an ear-stone record as form taxa (*Trachipterus*, *Amblyeleotris*, *Gobiosoma*, *Ostorhinchus*…), and the triage rejects them. They were put back with `extra`; check the "form taxon" list of every census
for living genera.

## 2026-12-28 — The other percomorphs: Teleostei XI, XII and XIII
The owner asked for the next three volumes without naming them; the tree goes on along Percomorpha. **Teleostei XI** = Anabantaria and Carangaria (about 305 genera); **Teleostei XII** = Ovalentaria without the cichlids and
Atherinomorpha (about 350); **Teleostei XIII** = Cichliformes and Atherinomorpha (about 540). XI and XII hang from Percomorpha of volume IX, XIII from Ovalentaria of volume XII: merge XII before XIII.
Eupercaria, the last and largest branch of the percomorphs, is left for later and needs a division of its own.
Names that only the GBIF backbone accepts were tested with `extra` and written only when the Catalogue of Life, Wikipedia or PBDB supports them; the others are in `data/census/not_written.yaml`.

## 2026-12-29 — Eupercaria: Teleostei XIV, XV and XVI
The owner asked for the next three volumes without naming them; the next group was Eupercaria, the last branch of Percomorpha, with more than 1,500 genera. It is cut along its orders: **Teleostei XIV** = Eupercaria itself and Perciformes in the
wide sense; **Teleostei XV** = Labriformes, Centrarchiformes and Acropomatiformes; **Teleostei XVI** = Acanthuriformes in the wide sense, with Lophiiformes and Tetraodontiformes nested inside. XV and XVI hang from Eupercaria: merge XIV first.
- **Genus authority**: when the Wikipedia article is about the only species of a genus, its taxobox gives the authority of the species. It was not taken for the genus unless a family list or the article says so; otherwise the authority is pending.
- **Homonyms among the excluded names**: a name excluded in one volume because it belongs to a living fish no longer stops the entry of that fish. *Micropterus* and *Diodon* (excluded in Cetacea), *Choerodon* (Artiodactyla) and *Tetraodon*
  (Synapsida) were taken out of those `excluded.yaml` files, since the names are valid for the fishes. Two genera with entries cannot share a name yet: see docs/NEXT.md.
- **Formations named with a landscape word** ("Ridge") no longer claim every site with that word in its name (`PLACE_WORDS` in `scripts/make_formations.py`).
- *Mioplosus*, harvested with the perches because PBDB files it in Percidae, is written in Latidae (Teleostei XI).

## 2026-12-29 — After the bony fishes: Chondrichthyes I, II and III
The owner asked for the next three volumes without naming them. The bony fishes are complete, so the next group along the tree is Chondrichthyes, the cartilaginous fishes, with about 1,240 genera. It is cut at its natural divisions:
**Chondrichthyes I** = the acanthodians and other stem chondrichthyans, Holocephali, the symmoriiforms and the elasmobranchs outside Euselachii (about 480 genera); **Chondrichthyes II** = Euselachii without the rays: hybodonts and
sharks (about 480); **Chondrichthyes III** = Batomorphi, the rays (about 280). II hangs from Elasmobranchii of volume I, III from Neoselachii of volume II: merge in that order. A census of Placodermi (388 genera) was made on the branch
`data/placodermi`: it is the next group.
- **Acanthodians** are a series of branches on the stem of the cartilaginous fishes, so Acanthodii and Climatiiformes, both paraphyletic, get no clade; their families and the other orders stand in Chondrichthyes.
- **Homonyms among the excluded names**: *Isurus* (Teleostei X), *Oxynotus* (Aves VI), *Tomodus* (Sanu) and *Oracanthus* (Xenarthra) leave those `excluded.yaml` files, since the names are valid for cartilaginous fishes.
- **Two PBDB records with one genus name**: the harvest keeps the last one. For *Oxynotus* and *Rhina* the drafts take the record of the cartilaginous fish that PBDB treats as valid.
- **Old names of living genera** that PBDB lists as valid without species (*Notidanus*, *Scyllium*, *Uraptera*...) get no entry when GBIF names the senior genus: they are in `excluded.yaml`, the others in `data/census/not_written.yaml`.

## 2026-12-30 — After the cartilaginous fishes: Placodermi, jawless vertebrates, Conodonta
The owner approved a plan for the three volumes that complete the large groups of vertebrates: **Placodermi** (379 genera), the **jawless vertebrates** (folder `agnatha`, about 460: ostracoderms, lampreys, hagfishes, Cambrian vertebrates) and
**Conodonta** (about 435). They hang from Gnathostomata and Vertebrata and do not depend on each other, but the branches are stacked in that order to avoid conflicts in the generated files.
- **No clade entries for Placodermi and "Ostracoderms"** (owner, 2026-12-30): both are probably series of branches, as with Acanthodii. The names appear in the volume titles only.
- **Homonyms**: a published replacement name is used when there is one; otherwise the genus waits without an entry (*Euryaspis*, *Palaeomylus*).
- **Conodonts hang from Vertebrata** with a note on the other proposals (owner, 2026-12-30).
- **Galeaspids in PBDB** are filed under names such as Eugaleaspidiformes and Polybranchiaspidiformes, not under Galeaspida: a census with the class name alone finds almost none of them.
- **Census bases that bring other animals**: "Cephalaspida" is also an order of sea slugs in PBDB, and "Agnatha" includes the conodonts.
- **Summaries of genera with stretched ranges** use the central 80 % of the PBDB occurrences, while the age field keeps the full PBDB range with a note.
- *Taphrognathus* (excluded in Tetrapoda I as a preoccupied name) is given back to the conodont that owns it.

## 2026-12-30 — Invertebrates: bizarre and extinct groups first
The owner wants the invertebrate volumes to stay diverse and to give priority to bizarre and extinct groups before the many modern ones. The proposed order, with the size of each group, is in docs/NEXT.md.

## 2026-12-31 — Hyperdiverse invertebrates: a selection now, the rest deferred
Living invertebrates have about 133,000 accepted genera in the Catalogue of Life, five times the atlas of today, and most of them look alike. The owner first chose, for insects, some genera per
family when they are distinct in appearance or ecology (2026-12-30), then approved the list of all the groups treated so, living and extinct (2026-12-31): `data/census/scope.yaml`. Exception to "one entry per valid genus", CLAUDE.md §4.11.
- **Selective, living**: insects (mantises, stick insects and the small orders whole), spiders, harvestmen, mites and pseudoscorpions, decapods, small crustaceans, ostracods, millipedes and centipedes, springtails,
  gastropods (nudibranchs and pteropods whole), bivalves, bryozoans, annelids, flatworms (polyclads whole), nematodes, ribbon and thorny-headed worms, hydrozoans and myxozoans, sponges (glass sponges whole).
- **Selective, extinct**: insects (extinct orders whole), trilobites (Lichida, Odontopleurida, Harpetida and Trinucleida whole), gastropods, ostracods, brachiopods, ammonoids (heteromorphs whole), bivalves (rudists whole), bryozoans.
- **No bizarre, famous or ecologically interesting genus may be left out** (owner): no maximum per family, in doubt the genus goes in, and `scripts/deferred.py review` names the well-known genera and the families still without an entry.
- Everything left out is recorded as deferred, derived from the census, so the complete version can be made later with `deferred.py complete`.

## 2027-01-01 — A volume may hang from several nodes
The first invertebrate volumes gather groups of different branches (Ediacaran fronds, radiodonts, vetulicolians; sea scorpions, arthropleurids, thylacocephalans). Hanging them all from one node would be wrong
and a shared parent would be a false clade. `attach_to` may now be a map: a node per root clade, a `default`, and the nodes that hold genera directly (`scripts/attach.py`; build and validate).



## 2027-01-01 — Spotlight: famous genera first, no bonus for tiny groups (owner)
With the fame data in place the two conodonts with a picture and the rabbits had the largest weights, because the damping by group size rewards groups with few pictures, while Tyrannosaurus shared
its weight with hundreds of theropods. Now a group counts as at least 150 genera, the volumes of one kind of animal are one spotlight group (also the group filter of Explore), and the best-known
genera (about the top 3 %) get up to seven times the weight. The dodo entry gets a life restoration (Julian P. Hume, CC BY 4.0), without which it could not be shown.

## 2027-01-01 — Extinct echinoderms, Trilobites I and graptolites
The owner asked for the next three volumes; they are numbers 3 to 5 of the invertebrate plan (docs/NEXT.md). The branches are stacked in the order trilobita1, graptolithina, echinodermata1 to avoid conflicts in the generated files: merge in that order.
- **Census of extinct classes**: PBDB files many groups outside the class that carries their name (Cincta beside Homostelea, Soluta beside Homoiostelea, Sphaeronitida beside Diploporita), so a census with the class names alone finds too few genera. Ask for the children of the parent node as well. The echinoderms grew from 389 to 603 genera.
- **Names shared with plants, fungi and microbes** are valid for the animal; the articles, pictures and silhouettes of the namesakes are taken out by hand (`use_wiki: false`, `no_silhouette`).
- **Paraphyletic families of graptolites** (Anisograptidae, Normalograptidae...) keep a clade because the Treatise uses them and no published names replace them; orders known to be ancestral series (Dendroidea, Eocrinoidea) get none.
- *Deanaspis*, left out while it was also the name of a galeaspid fish, has its entry as a trilobite.

## 2027-01-01 — Archaeocyaths and heteromorph ammonoids
The owner asked for the next two volumes. Archaeocyaths were next in the plan (docs/NEXT.md). For the second, three groups were sized: Palaeozoic winged insects (294 genera), rudists (202) and heteromorph ammonoids (287 with the families PBDB files elsewhere). The heteromorphs were taken: the strangest shapes, by far the most articles and pictures, and already marked to be written whole in `scope.yaml`.
- **Branches stacked**: entry/archaeocyatha, then entry/heteromorphs; merge in that order.
- **"|" inside PBDB fields** (a state written "||Kharas") broke the volume file: the harvest now drops it and the readers undo it in stored rows (`occ_fields`).
- **`make_formations.py` is fast and stable**: it reads the entries through `entries_io`, parses each harvest once, keeps the file of a formation that has not changed and keeps the order of ties. A run takes two minutes instead of more than half an hour and no longer touches unrelated formations.

## 2027-01-02 — Rudists, griffinflies and beaked insects, early nautiloids
The owner asked for the next three volumes. The first two were the groups already sized in the plan (docs/NEXT.md). For the third, four groups were sized: early nautiloids (490 genera with the Oncocerida), hyoliths and tentaculitoids (333), other extinct insect orders (367)
and belemnites (104). The nautiloids were taken, without the Oncocerida: giant shells (*Endoceras*, *Cameroceras*), strange body plans (*Ascoceras*, *Phragmoceras*) and the most articles and pictures.
- **Branches stacked**: entry/rudists, then entry/palaeoptera1, then entry/cephalopoda1; merge in that order.
- **Homonyms across animals**: a senior name wins over a junior homonym in `excluded.yaml` (*Caprina* and *Plagioptychus* are rudists); the item of the junior name is taken out, with a note in the entry.
- **Ancestral series get no clade** again: Palaeodictyoptera and Plectronocerida.
- **Size of insects** is the wingspan (`size_measure: wingspan`).

## 2027-01-02 — Oncocerids, belemnites, hyoliths and tentaculites, extinct insect orders, tabulate corals
The owner asked for five more volumes. Four were the groups already sized in the plan (docs/NEXT.md). For the fifth, tabulate corals (389 extinct genera) and conulariids with stromatoporoids and chaetetids (177) were sized: the corals were taken, because no coral was in the atlas yet and they built the reefs in which most animals of the last volumes lived.
- **Branches stacked**: entry/cephalopoda2, entry/belemnoidea, entry/hyolitha, entry/insecta2, entry/tabulata; merge in that order.
- **Families without a diagnosis in the sources** keep a clade when PBDB gives them two or more genera, but the entry says that no distinguishing feature is known and lists its genera instead (note "DEF").
- **Genera placed outside their PBDB family** by the usual classification carry a note to check it against a revision.

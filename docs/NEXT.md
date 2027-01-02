> **Work list:** the ordered units of what to do next (genera to write, thin drafts to rewrite, images…) are generated in
> [`REGISTRY.md`](REGISTRY.md#next). This file keeps the hand-written notes per volume: why genera were left out and the open
> questions for the owner.




# Wikipedia articles about something else (2027-01-01)

Done: 130 entries cited an article that is not about the animal (Diwali for *Dipavali*, a footballer for *Restes*, butterflies, plants and towns of the same name). 50 now cite the right article, 80 lost the source; each has a
curation note. 32 pictures of other things went with them (a star for the dolphin *Albireo*, a prison for the tayra, moths for a bat). `draft_genera.py` no longer cites such articles (`wiki_fits`, tests/test_wiki_fits.py).

Open:
- **Extend the 50 entries** from their correct articles, which were never harvested (*Danuvius guggenmosi*, *Joermungandr bolti*, *Yaksha perettii*, Cypriot pygmy hippopotamus…).
- **Probable synonyms**: for about 30 entries Wikipedia redirects to another genus that PBDB keeps apart: Bathyglyptus (Dimetrodon), Pachypleurosaurus (Neusticosaurus), Simonsius (Parapithecus), Euryboas (Chasmaporthetes), Morrillia (Stegomastodon),
  Miodugong (Metaxytherium), Selenolophodon (Platybelodon), Synconolophus (Choerolophodon), Hydaspitherium (Bramatherium), Citellus (Spermophilus), Epigaulus (Ceratogaulus), Anthracobunodon (Amphirhagatherium)… Check each against a revision.
- **Doubtful living genera** seen on the way: Galera (the tayra is Eira), Tarandus (Rangifer), Kachuga (mostly Batagur today), Lupus (Canis).

# Invertebrates — plan (2026-12-30)

Bizarre and extinct groups first (owner). Order proposed to the owner, sizes from censuses of 2026-12-30 (`"stop": "census"`, branches `data/<name>`; nothing collected yet):

| Order | Volume | Valid genera | Census branch |
|--:|---|--:|---|
| 1 | Ediacaran animals and Cambrian oddities (lobopodians, radiodonts, opabiniids, vetulicolians, halkieriids…) | written 2027-01-01 (350) | `data/ediacaran`, `data/cambrian1` |
| 2 | Eurypterids, chasmataspidids, horseshoe crabs, arthropleurids, euthycarcinoids, thylacocephalans | written 2027-01-01 (233) | `data/eurypterida` |
| 3 | Extinct echinoderms (stylophorans, helicoplacoids, edrioasteroids, cystoids, blastoids…) | written 2027-01-01 (603) | `data/echinodermata1` |
| 4 | Trilobites I: Lichida, Odontopleurida, Harpetida, Trinucleida | written 2027-01-01 (293) | `data/trilobita` |
| 5 | Graptolites and other pterobranchs | written 2027-01-01 (343) | `data/graptolithina` |
| 6 | Archaeocyaths | written 2027-01-01 (320) | `data/archaeocyatha` |
| 7 | Heteromorph ammonoids (Ancyloceratina, with the uncoiled ammonoids of the Triassic and Jurassic) | written 2027-01-01 (287) | `data/heteromorphs` |
| 9 | Palaeozoic winged insects (griffinflies, palaeodictyopterans and relatives) | written 2027-01-02 (304) | `data/raw-palaeoptera1` |
| 10 | Early nautiloids: Endocerida, Bisonocerida, Actinocerida, Discosorida, Ascocerida | written 2027-01-02 (312) | `data/raw-cephalopoda1` |
| 11 | Oncocerida (short-shelled nautiloids) | written 2027-01-02 (201) | `data/raw-cephalopoda2` |
| 13 | Hyoliths, tentaculitoids, machaeridians | written 2027-01-02 (329) | `data/raw-hyolitha` |
| 14 | Other extinct insect orders (Titanoptera, Caloneurodea, Protorthoptera…) | written 2027-01-02 (393) | `data/raw-insecta2` |
| 12 | Belemnites and relatives | written 2027-01-02 (121) | `data/raw-belemnoidea` |
| 8 | Rudists (Hippuritida) | written 2027-01-02 (200) | `data/raw-rudists` |

| 15 | Tabulate corals (honeycomb, chain, organ-pipe and sun corals) | written 2027-01-02 (387) | `data/raw-tabulata` |
| – | Conulariids, stromatoporoids and chaetetids | 177 | `data/conulariida` |

Not measured yet: the other ammonoids (a selection), horn corals (Rugosa), and the last orders of nautiloids. The last row was sized on 2027-01-02 and not collected. The other trilobites, and the groups listed as `selected` in `data/census/scope.yaml`, are written as a selection (CLAUDE.md §4.11).

Open:
- **To measure**: fossil decapods, Palaeozoic corals, crinoids and nautiloids follow the general rule for now, but PBDB may list many more than the Catalogue of Life: size them before their volumes.

# Tabulate corals (2027-01-02)

Done: atlas.yml run 233, 50 clade entries, 387 genus drafts, 7 excluded synonyms of PBDB. Summaries of 26 genera written by hand from the harvested text and general knowledge of the group; the others composed from the PBDB record (group, age, countries).
Every entry carries a note to check them. Placement in docs/TREE_REVIEW.md. Volume folder: `tabulata`.

Open:
- **Genera known only as names**: 104 genera have no age in PBDB, and 18 lack the author or the year.
- **Tetradiids** (*Rhabdotetradium*, *Paratetradium*, *Paleoalveolites*) may be red algae (Steele-Petrovich). For the owner: keep them here until the algae are written? *Tetradium* itself is not in the harvest.
- **Order unknown** for 28 genera, which stand directly in Tabulata, *incertae sedis*.
- **Families without a diagnosis**: 22 families are known here only by the list of their genera; read Hill (1981).
- **Names shared with others**: *Roemeria*, *Beaumontia*, *Sutherlandia*, *Pachyphragma* and *Cyrtophyllum* are plants, *Emmonsia* a fungus; *Actinopora* is a bryozoan and *Mastopora* a green alga, both probably older, so the corals may need replacement names.
- **Living namesakes**: the Catalogue of Life brought acoel worms (Proporidae) and glass sponges (Aulocystidae); they are in `data/census/not_written.yaml`.
- **Pictures**: 20 genera have one.
- **Country codes**: occurrences in small countries and in the oceans still show the two-letter code of PBDB (TL, CV, O2...) in many volumes: complete `COUNTRY` in `scripts/make_formations.py` and rebuild the formations.

# Lost orders of insects (2027-01-02)

Done: atlas.yml run 229, 50 clade entries, 393 genus drafts, 54 excluded synonyms of PBDB. Summaries of 20 genera written by hand from the harvested text and general knowledge of the group; the others composed from the PBDB record (group, age, countries).
Every entry carries a note to check them. Placement in docs/TREE_REVIEW.md. Volume folder: `insecta2`.

Open:
- **Genera of the old order Protorthoptera**: 79 genera stand directly in Neoptera, *incertae sedis*. Béthoux and others have placed many of them (Archaeorthoptera, stem cockroaches, stem stoneflies): read those revisions one by one.
- **Genera known from GBIF only**: 29 names of the old literature (*Gerarus* and relatives, *Cacurgus*, *Permosialis*, *Nugonioneura*...) are absent from PBDB. They were added with little data: take species, ages and localities from the Treatise (Carpenter 1992). More such names, without a family or doubtful, are listed in `census.md`.
- **Cnemidolestodea in the sense of Aristov and Rasnitsyn** is followed by PBDB; French authors use a much narrower order. Check the families Protembiidae, Sylvabestiidae and Tillyardembiidae.
- **Families without a diagnosis**: most families of Cnemidolestodea, Protelytroptera and Caloneurodea are known here only by the list of their genera.
- **Names shared with others**: *Stephanopsis* is also a living crab spider, with the older name; *Klebsiella* is also a bacterium. Two genera of fishes and mammals keep *Commentrya*, *Pseudogramma* and *Nanotitan* out.
- **Sizes**: only two genera have a wingspan.
- **Pictures**: 5 genera have one.

# Hyoliths, tentaculites and armoured worms (2027-01-02)

Done: atlas.yml run 228, 58 clade entries, 329 genus drafts, the excluded synonyms of PBDB. Summaries of 44 genera written by hand from the harvested text and general knowledge of the group; the others composed from the PBDB record (group, age, countries).
Every entry carries a note to check them. Placement in docs/TREE_REVIEW.md. Volume folder: `hyolitha`.

Open:
- **Genera known only as names**: 122 genera have no age in PBDB (Siberian hyoliths of Syssoiev and Valkov, tentaculites of Ljaschenko and Farsan), and 83 lack the author or the year.
- **Families without a diagnosis**: about 30 families are known here only by the list of their genera. Read Farsan (1994) for the tentaculites and Malinky's revisions for the hyoliths.
- **Catch-all names**: *Hyolithes*, *Orthotheca*, *Circotheca* and *Tentaculites* have PBDB ranges and species lists that take in other genera.
- ***Helenia*** was named for loose struts of hyoliths. For the owner: move it to `excluded.yaml`?
- **Doubtful hyoliths**: *Toxeumorphora*, *Pseudotoxeuma*, *Macrotheca*, *Glossolites*, *Ladatheca*, *Turcutheca*.
- **Possible double spellings**: *Jacutolitus* (Yacutolituus), *Dilites* (Dilytes).
- **Names shared with plants and places**: *Tetratheca*, *Ceratotheca*, *Nephrotheca*, *Sogdiana*: articles and pictures left out.
- **Pictures**: 18 genera have one. Life restorations need the check of rule I4.

# Belemnites and their cousins (2027-01-02)

Done: atlas.yml runs 230 and 234 (merge), 27 clade entries, 121 genus drafts, 9 excluded synonyms of PBDB. The census of the order names missed the Aulacocerida, which PBDB files under superfamilies of their own: they were added with the merge.
Summaries of 32 genera written by hand from the harvested text and general knowledge of the group; the others composed from the PBDB record (group, age, countries). Every entry carries a note to check them. Placement in docs/TREE_REVIEW.md. Volume folder: `belemnoidea`.

Open:
- **Genera known only as names**: 28 genera have no age in PBDB, and 56 lack the author or the year.
- **Families**: PBDB leaves 38 belemnites without one. 14 were placed by the usual classification (a note in each); the rest stand in Belemnitida, *incertae sedis*. Check them against a revision (Doyle 1990–1992, Riegraf 1998).
- ***Hibolithes*** and *Hibolites* are two spellings in PBDB, in two families: join their species and occurrences.
- ***Belemnotheutis*** is kept apart from *Acanthoteuthis*, against PBDB. For the owner: agree?
- ***Eobelemnites*** (Carboniferous) is very doubtful as a belemnite; ***Aussites*** is probably a misspelling of *Ausseites* Flower 1944.
- ***Duvalia*** is also a plant; its picture of *Duvalia hybrida* was found on Commons under Belemnitina.
- **Left for the living ten-armed cephalopods**: *Groenlandibelus*, *Longibelus*, *Naefia*, *Hungarosepia*, *Spirulirostra*.
- **Pictures**: 28 genera have one. Life restorations need the check of rule I4.

# Oncocerids (2027-01-02)

Done: atlas.yml run 227, 20 clade entries, 201 genus drafts, 10 excluded synonyms of PBDB. Summaries of 52 genera written by hand from the harvested text and general knowledge of the group; the others composed from the PBDB record (group, age, countries).
Every entry carries a note to check them. Placement in docs/TREE_REVIEW.md. Volume folder: `cephalopoda2`.

Open:
- **Genera known only as names**: 83 genera have no age in PBDB, many of them Devonian genera of Zhuravleva (1972, 1974) and Silurian genera of Foerste; 28 lack the author or the year.
- ***Cyrtoceras*** is a name that was never correctly established (English Wikipedia, after the Treatise), but valid in PBDB. For the owner: move it to `excluded.yaml`?
- ***Rizoceras*** and *Rizosceras* are two spellings in PBDB: find the original one and join their species.
- **Families without a diagnosis** in the sources (Aktjuboceratidae, Archiacoceratidae, Cyrthoceratidae, Devonocheilidae, Oonoceratidae, Tripleuroceratidae): the entry says so; read Zhuravleva (1972) and the Treatise.
- ***Xainzanoceras*** is a lituitid and waits for that order (`data/census/not_written.yaml`).
- ***Oligoceras*** is also a plant: the cephalopod has no author in PBDB.
- **Pictures**: 6 genera have one. The harvest brought a *Pleuroceras* ammonite for 50 stub articles; it was left out.

# Early nautiloids (2027-01-02)

Done: atlas.yml run 226, 32 clade entries, 312 genus drafts, 15 excluded synonyms of PBDB. Summaries of 64 genera written by hand from the harvested text and general knowledge of the group; the others composed from the PBDB record (group, age, countries).
Every entry carries a note to check them. Placement in docs/TREE_REVIEW.md. Volume folder: `cephalopoda1`. The Oncocerida (202 genera) were left for the next volume, to keep this one at the usual size.

Open:
- **Genera known only as names**: 140 genera have no age in PBDB, above all the Devonian discosorids of Zhuravleva (1972).
- **GBIF** knows none of the orders under these names, so no name was checked against it.
- **Orders still to write**: Oncocerida, Ellesmerocerida, Plectronocerida, Tarphycerida, Orthocerida, Pseudorthocerida, Lituitida, Nautilida.
- **Out of place?** *Rayonnoceras* and its family may be pseudorthocerids; *Richmondoceras* was named as an orthocerid; *Aletoceras* and *Gonatocyrtoceras* were oncocerids in the Treatise; *Palaeocycloceras* is an orthocerid and was left out.
- **PBDB ranges that are wrong**: *Armenoceras* (to the Triassic), *Actinoceras* (to the Carboniferous), *Ignoceras* (Carboniferous), *Plectronoceras* (middle Cambrian; set by hand to the late Cambrian).
- **Misspellings with an article in English Wikipedia**: *Kladisoceras*, *Kobyashiceras*, *Megadisocosorus* (see `data/census/not_written.yaml`).
- **Pictures**: 15 genera have one. English Wikipedia puts a *Pleuroceras* ammonite in its stub articles; it was left out. Plates of *Cassinoceras* marked "No restrictions" on Commons could not be used (rule I3).

# Griffinflies and beaked insects (2027-01-02)

Done: atlas.yml run 220, 23 clade entries, 304 genus drafts, the excluded synonyms of PBDB. Summaries of 55 genera written by hand from the harvested text and general knowledge of the group; the others composed from the PBDB record (group, age, countries).
Every entry carries a note to check them. Placement in docs/TREE_REVIEW.md. Volume folder: `palaeoptera1`.

Open:
- **Other early fliers**: *Eugeropteron*, the Erasipteridae, *Bojophlebia*, *Triplosoba*, the Syntonopteroidea and the Permian mayflies were not in the harvest; they wait for the volumes of dragonflies and mayflies.
- **Genera only in GBIF**: 39 old names, mostly of Handlirsch (*Aenigmatodes*, *Aethophlebia*, *Archaeoptilus*, *Campyloptera*...), are valid there and absent from PBDB: see `census.md` and check them against the Treatise (Carpenter 1992). Ten with a family or a recent description were added (*Bechala*, *Kemperala*, *Permoneura*, *Ponalex*, *Severinula*...), with little data.
- ***Commentrya***: the griffinfly has no entry, because a ray-finned fish holds the name in the atlas. Find the replacement name, if any.
- ***Meganeura***: Wikipedia accepts one species, PBDB six.
- **Sizes**: only five genera have a wingspan. Most papers give the length of single wings.
- **Names shared with plants, towns and others**: *Becquerelia*, *Boltonia*, *Compsoneura*, *Dictyoneura*, *Dunbaria*, *Madera*, *Moravia*, *Neuburgia*, *Ostrava*, *Aykhal*, *Scepasma*: their articles and pictures were left out.
- **Pictures**: 23 genera have one. Two plates of 1909 and 1911 marked "No restrictions" on Commons could not be used (rule I3). The well-known fossil often shown as *Meganeura* is *Arctotypus intermedius* of Lodève.
- **Other extinct insects**, sized on 2027-01-02 and not collected: the folding-winged orders of the Palaeozoic and Triassic (Titanoptera, Caloneurodea, Glosselytrodea, Miomoptera, Protelytroptera, Protorthoptera and others), 367 genera, branch `data/insecta2`.

# Rudists (2027-01-02)

Done: atlas.yml run 221, 20 clade entries, 200 genus drafts, 7 excluded synonyms of PBDB. Summaries of 63 genera written by hand from the harvested text and general knowledge of the group; the others composed from the PBDB record (group, age, countries).
Every entry carries a note to check them. Placement in docs/TREE_REVIEW.md. Volume folder: `rudists`.

Open:
- **Genera known only as names**: 42 genera have no age in PBDB (many named by Mitchell 2013 and in Yugoslav and Romanian papers).
- **Synonyms still counted as valid by PBDB** and sunk by GBIF: *Agria* (Agriopleura), *Caprinella* (Ichthyosarcolites), *Kuehnia*, *Kurtinia* and *Parasauvagesia* (Joufia), *Eodiceras*, *Megadiceras*, *Mesodiceras* and *Paradiceras* (Epidiceras), *Trechmannella* (Dictyoptychus), *Rajka* and *Synodontites* (Biradiolites), *Rhedensia* (Vaccinites), *Batolites* (Hippurites), *Kipia* (Caprina). A note in each entry; check against the Treatise.
- **Replacement names**: *Tekirdagensis* (for *Favus*; PBDB spells it *Tekirdagia*) and *Orestella* (for *Orestia*) follow GBIF. *Oryxia* and *Sawkinsonia* are not in PBDB: ages and localities to be filled from Rineau and Villier 2018 and Mitchell 2013.
- **Homonyms**: *Caprina* and *Plagioptychus* were in `excluded.yaml` as junior homonyms used for a goat-antelope and a condylarth; the rudists own the names, so those two items were taken out. *Carinella* stays excluded as a conodont. *Lapeirousia*, *Sauvagesia*, *Rousselia* and *Orbignya* are also plants.
- **Lithiotids** (*Lithocalamus* and other reef clams of the Early Jurassic) wait for the other bivalves.
- **New genera in papers, not in the databases**: *Saalidiceras* (Schneider and others 2026), *Valclusella* (Masse and others 2026).
- **Pictures**: 15 genera have one. The figures of open-access papers still did not load from Europe PMC.
- **Wrong spellings in PBDB**: most occurrences of *Ichthyosarcolites* stand under *Icthyosarcolites*.

# Heteromorph ammonoids (2027-01-01)

Done: atlas.yml runs 217 and 165 (merge), 33 clade entries, 287 genus drafts, the excluded synonyms of PBDB. About 115 one-line summaries written by hand from the harvested text and general knowledge of the group; the others composed from the PBDB record (group, age, countries). Every entry carries a note to check them.
The suborder Ancyloceratina is written whole, with its families that coiled up again (deshayesitids, parahoplitids, acanthohoplitids, douvilleiceratids); with it stand the uncoiled ammonoids of the Triassic and the Jurassic. Placement in docs/TREE_REVIEW.md. Volume folder: `heteromorphs`.

Open:
- **Genera outside PBDB**: *Ancylotropaeum*, *Audouliceras*, *Epitropaeum*, *Heterocarinella*, *Hoheneggericeras*, *Kutatissites*, *Laqueoceras*, *Limusoceras*, *Madagascarites*, *Phylloptychoceras*, *Proaustraliceras* and *Yezoceras* come from the family articles of Wikipedia or recent papers; their exact ages, species and localities are to be filled.
- **PBDB ranges that are too long**: *Ancyloceras*, *Baculites*, *Crioceratites*, *Scaphites* and *Nipponites* (old, wide use of the names); *Orbignyiceras* has only Callovian records, probably misplaced. A note in each entry.
- **Cirroceras and Didymoceras** may be one genus; **Bostrychoceras** is an objective synonym in PBDB (senior name not given) and valid in Wikipedia; **Jeletzkytes** is often included in *Hoploscaphites*; **Pteroscaphites** may be the small adults of other scaphitids. For the owner: keep them apart?
- **Misspellings kept by PBDB** (*Hypacanthohoplites*, *Paracanthoplites*, *Pseudohelicoceras*, *Protanclyoceras*) are in `data/census/not_written.yaml`; the first three carry occurrences that belong to the correct names.
- **Names shared with other things**: *Leptoceras* (an orchid), *Pictetia* (shrubs), *Lechites* (Slavic peoples): their articles and pictures were left out.
- **Pictures**: 420 candidates looked at; taken out: the giant *Parapuzosia* and the *Pleuroceras* and nautilus pictures that Wikipedia puts in many articles, the plesiosaur restorations of *Diplomoceras*, plates of Haeckel, maps and medieval pictures. Life restorations need the check of rule I4. 53 genera have a picture.
- The other ammonoids follow as a selection (CLAUDE.md §4.11).

# Archaeocyaths (2027-01-01)

Done: atlas.yml run 213, 41 clade entries, 320 genus drafts, excluded synonyms of PBDB, 6 misspellings of PBDB in `data/census/not_written.yaml`. Summaries of 20 genera written by hand, the others composed from the PBDB record (group, age, countries). Every entry carries a note to check them.
Placement in docs/TREE_REVIEW.md. Volume folder: `archaeocyatha`.

Open:
- **Read the revised Treatise** (Debrenne, Zhuravlev and Kruse 2012, Treatise Online 50, open access, doi:10.17161/to.v0i0.4335): the site could not be reached on 2027-01-01. It gives what PBDB lacks: the authority of 174 genera, type species, the structure of the walls for each genus and the diagnosis of each family (notes "DEF" in 23 or so clade entries).
- **Genera known only as names**: about 75 genera have no age and no locality in PBDB.
- **Suborder unknown** for 27 genera of small families: they stand in their order, with a note.
- **Pictures**: only *Archaeocyathus*, *Arimasia* and *Ethmophyllum* have one. The figures of open-access papers (Kerner and others 2011 in ZooKeys; Gibson and others 2023; Qureshi and others 2026 on *Yukonensis*) did not load from Europe PMC: try again.
- **Arimasia** (Ediacaran) may or may not be an archaeocyath; it stands in the root clade, *incertae sedis*.
- **Polythalamia** shares its name with an old group of foraminifera.
- Radiocyaths, cribricyaths and other sponge-like Cambrian fossils wait for the sponges.

# Extinct echinoderms (2027-01-01)

Done: atlas.yml runs 154 and 158, 50 clade entries, 603 genus drafts, 36 excluded names. The census of December had counted 389 genera: PBDB files the cinctans, solutans, mitrates, cornutes and several diploporite and rhombiferan groups outside the classes that carry their names, and cyclocystoids and ophiocistioids were added.
One-line summaries of 124 genera written by hand from the harvested text and general knowledge of the group; the others composed from the PBDB record. Every entry carries a note to check them. Placement in docs/TREE_REVIEW.md. Volume folder: `echinodermata1`.

Open:
- **Larger than planned**: 603 genera in one volume. For the owner: keep it whole, or split off the blastoids?
- **Genera without data**: 125 genera have no age and no locality in PBDB, and 118 lack the author or the year.
- **Homonyms**: *Blastocystis* (a gut parasite, older for most readers), *Monoblastus* (an ichneumon wasp, probably the older name), *Ceratocystis* (fungi), *Trigonocarpus* (fossil seeds), *Tetracystis* (green algae), *Krama* (a scarf). Articles and pictures of the namesakes were taken out. *Blastocystis* and *Monoblastus* may need replacement names.
- **Trigonocarpus**: its PBDB occurrences are Carboniferous plant seeds and were left out.
- **Holocene records** in PBDB for *Codiacystis*, *Deutocystites*, *Fungocystites* and *Rhombifera* are wrong or reworked and were left out. *Protocaudina* reaches the Cretaceous in PBDB: check.
- **Ophiocistioids known only from loose plates** (*Anguloserra*, *Klukovicella*, *Pararotasaccus*, *Branzoviella*) are form taxa in PBDB and left out; *Rotasaccus*, *Protocaudina* and others are kept and may be sea cucumber plates.
- **Blastoid orders** follow PBDB, which uses a classification of 2026 (Macurda and Sprinkle): read the publication.
- **Other echinoderms** brought by the Wikipedia category (crinoids, starfish, brittle stars, sea urchins) are in `data/census/not_written.yaml` and wait for their volumes.
- Early stalked echinoderms near the crinoids (*Echmatocrinus*, *Arkarua*, *Yanjiahella*) were not in the harvest.

# Graptolites and other pterobranchs (2027-01-01)

Done: atlas.yml run 156, 39 clade entries, 343 genus drafts (among them the living *Rhabdopleura* and *Cephalodiscus*), 36 excluded names. One-line summaries of 116 genera written by hand from general knowledge of the group and the harvested text, which is short; the others
composed from the PBDB record. Every entry carries a note to check them. Placement in docs/TREE_REVIEW.md. Volume folder: `graptolithina`.

Open:
- **Genera without data**: 79 genera have neither age nor locality in PBDB (many retiolitids and Chinese genera). Their summaries say so; the Treatise (Maletz and others 2023) would fill them.
- **Genera of the Treatise missing from PBDB** (*Jiangshanites*, *Eiseligraptus*, *Kirkigraptus*, *Doliograptus*, *Papiliograptus*, *Sokolovograptus*, *Sphenoecium*...), named in the family lists of English Wikipedia, have no entry: they have no article and no PBDB record. For the owner: add them from the Treatise?
- **Authorities**: many PBDB records lack the author or the year; they were taken from the genus lists of English Wikipedia (a note in each entry).
- **PBDB ranges that are too long**: old, wide use of names such as *Monograptus*, *Diplograptus*, *Climacograptus* and *Glyptograptus*.
- **Misspellings in PBDB** (*Parapetalolithis*, *Pseudoisograptus*, *Rhapdopleura*) carry occurrences that belong to the correct names: join them.
- **Names shared with other organisms**: *Dictyonema* (lichens), *Cylindrotheca* (diatoms; probably needs a replacement name).
- **Problematic fossils**: *Graptoblastus*, *Graptoblastoides*, *Acanthastus*, *Leveillites*, *Palmatophycus*, *Crinocaulis* may not be graptolites.
- **Acorn worms** (*Balanoglossus*, *Harrimania*, *Cambrobranchus*) wait for the small phyla.
- Few life restorations exist on Commons: the group is shown mostly by its fossils.

# Trilobites I — Lichida, Odontopleurida, Harpetida, Trinucleida (2027-01-01)

Done: atlas.yml runs 155 and 157, 23 clade entries, 293 genus drafts, 72 excluded names. One-line summaries of about 100 genera written by hand from the harvested text and general knowledge of the group; the others composed from the PBDB record (group, age, countries).
Every entry carries a note to check them. Placement in docs/TREE_REVIEW.md. Volume folder: `trilobita1`. The other orders of trilobites follow as a selection (CLAUDE.md §4.11).

Open:
- **Genera known only as names**: 35 genera have no age and no locality in PBDB (*Clustinia*, *Colossaspis*, *Gaspelichas*, *Craspedarges*...): look for the publications.
- **Globoharpes** is a synonym of *Eskoharpes* in PBDB and kept with doubt by Wikipedia; it has an entry. *Dipyrogotes* is left out as a misspelling of *Dipyrgotes*.
- **Orphanaspis** was named from Bohemian material, but its PBDB occurrences are Canadian.
- **Uralichas** needs a published length; it is often called one of the largest trilobites.
- **Hibbertia** and **Ceratocephala** share their names with living plants; the plant articles and pictures were taken out.
- **Images**: 196 pictures were looked at on contact sheets (statues of Hercules and Lichas, Greek jugs called oinochoe, plants, a fake *Acanthopyge* from Morocco and pre-1950 restorations taken out). Many life restorations are by one artist and need the check of rule I4.

# Eurypterida and relatives (2027-01-01)

Done: atlas.yml runs 151 and 153, 41 clade entries, 233 genus drafts, 34 excluded names. Summaries of about 150 genera written by hand from the harvested Wikipedia text, PBDB and general knowledge of the group; the others are composed from the PBDB record. Placement in docs/TREE_REVIEW.md.

Open:
- **Dolichopterus** is the sea scorpion Hall 1859; the Oligocene bird of the same name (Milne-Edwards 1867, a junior homonym without a replacement name in our sources) lost its entry in Aves I. For the owner: agree?
- **Names without any source** (*Archicarcinosoma*, *Parasetopterus*, *Selenopterus*, *Arthrogyrinus*...) are in `data/census/not_written.yaml`; *Arthrogyrinus* is probably a real euthycarcinoid of Montceau-les-Mines or Mazon Creek: look for its publication.
- **Arthropleurid names of Goldenberg** (*Branchiopus*, *Branchipusites*, *Leptozoa*, *Arthropleurion*) are valid in PBDB but probably synonyms of *Arthropleura*.
- *Eolimulus* and *Archeolimulus* are doubtful horseshoe crabs; *Gdowia*, *Sinaglaspis* and *Borchgrevingkium* have no age or species in PBDB.
- *Dolichophonus* (scorpion), *Marsupipterus* (phyllocarid) and *Elleria* (trilobite) wait for their own volumes.
- Type species marked "filled from general knowledge" and the size ranges need a check against the literature (Lamsdell and Braddy 2009 for eurypterid lengths).
- The entry of *Limulus* lists only *L. polyphemus* and *L. coffini*; PBDB still files a dozen old names under the genus.

# Ediacaran and Cambrian animals (2027-01-01)

Done: atlas.yml runs 150 and 152, 36 clade entries, 350 genus drafts. Summaries written by hand from the harvested text and general knowledge of the group; every entry carries a note to check it. Volume folder: `earlyanimals`. Placement in docs/TREE_REVIEW.md.

Open:
- **Left for other volumes**: trilobites and the other artiopods (*Sidneyia*, *Naraoia*...), bradoriids, priapulans and other worms, tommotiids and most small shelly fossils, sponges, hyoliths, Cambrian annelids (*Canadia*...) and echinoderms.
- **Ediacaran discs** (*Medusinites*, *Tirasiana*, *Kaisalia*, *Irridinitus*, *Protodipleurosoma*...) are probably holdfasts; PBDB keeps them as valid. For the owner: keep them, or move them to the excluded names?
- **Rotadiscus** shares its name with living land snails (the harvest brought 270 snails of the family Charopidae with it; they are in `data/census/not_written.yaml` and wait for the gastropods). Look for a replacement name.
- **Emmonsaspis** and **Tullimonstrum** stay in the jawless vertebrates volume, as in PBDB.
- **Yohoia**: PBDB lists only *Y. sinensis*; the entry has the type species *Y. tenuis* from Wikipedia.
- *Cambrotentacus*, *Evandavia*, *Protoconites* and *Ctenocaris* had no source in the harvest.
- Several sizes come from general knowledge (*Charnia*, *Hurdia*, *Cambroraster*, *Aegirocassis*...): check them against the literature.

# Conodonta — conodonts and paraconodonts (2026-12-30)

Done: atlas.yml runs 105 (census), 120 and 123, 40 clade entries, 436 genus drafts, 38 excluded names. One-line summaries of 141 genera written by hand from the harvested text and general knowledge of the group, the others composed from the PBDB
record; every entry carries a note to check them. Placement in docs/TREE_REVIEW.md. With it all large groups of vertebrates have their genus volumes.

Open:
- **Form genera**: many old names stand for one kind of element and belong to the apparatus of another genus (Hindeodina, Lonchodina, Trichonodella, Zygognathus...). PBDB keeps them as valid; about 40 entries carry a note. For the owner: keep them, or move them to the excluded names group by group with a revision in hand?
- **PBDB ranges that are too long**: old, wide use of the names stretches many ranges (a note in each entry); the composed summaries use the central 80 % of the occurrences.
- **Budurovignathus, Misikella and Polygnathodella** are synonyms in PBDB and valid in Wikipedia; the first two are in wide use, the third probably goes to the excluded names.
- **Spathognathodus** is mostly included in Ozarkodina today.
- **Paraconodonts** (Furnishina, Westergaardodina...) stand directly in Conodonta, *incertae sedis*; protoconodonts (Protohertzina, Phakelodus, Gapparodus, Mongolodus) are left out as relatives of arrow worms. Hertzina may be one of them.
- **Position of the group**: hangs from Vertebrata because analyses disagree (stem cyclostomes, stem jawed vertebrates, or outside).
- **Families** follow PBDB; Gondolellidae, Ellisoniidae and Bactrognathidae are placed in Prioniodinida by some authors. Pterospathodus stands in Pterospathodontidae against PBDB.
- Few images: about 25 genera have one. Look for figures in open-access papers.
- *Clarkina* and *Dvorakia* share their names with a sea cucumber and a plant genus; the plant does not matter for the zoological code.

# Jawless vertebrates — ostracoderms, lampreys, hagfishes and the first vertebrates (2026-12-30)

Done: atlas.yml runs 104 and 121 (census) and 122, 56 clade entries, 456 genus drafts, 82 excluded names (most of them old names of living lampreys and hagfishes). One-line summaries of 158 genera written by hand from the harvested text and
general knowledge of the group, the others composed from the PBDB record; every entry carries a note to check them. Present-day distribution of the living genera from GBIF. Placement in docs/TREE_REVIEW.md. Volume folder: `agnatha`.

Open:
- **Tullimonstrum** stands in Vertebrata, *incertae sedis*, as in PBDB; recent studies disagree on whether it is a vertebrate. For the owner: keep it here or move it to Bilateria?
- **Euphanerops and Endeiolepis** are probably one animal; both have entries because PBDB keeps them.
- **Hyperaspis** (galeaspid) has the same name as a living ladybird: look for a published replacement name before the beetles are written.
- **Palaeaspis** (PBDB: a heterostracan) has a turtle entry in Testudinata: another homonym.
- **Anatolepis** (Cambrian and Ordovician plates, "Anatolepsis" in PBDB) is left out: read the 2025 study that calls it an arthropod.
- **Muzaffarabadmachli** rests on one publication of 2019: check its validity (M1).
- **Names of loose scales and plates without age or authority** (Archodus, Dipnoides, Gyropeltus, Clydonaspis, Ennosviaspis, Gunaspis, Dyreaspis, Poriferaspis, Tylodus...): many are probably nomina dubia.
- **Cyathaspididae** is taken in the wide sense; the tree of Randle and colleagues (2025) divides it.
- Cambrian chordates outside the vertebrates (Cathaymyrus, Zhongxiniscus, Shankouclava...) wait for a volume of the other chordates.
- Images were looked at on contact sheets (ladybirds, a mountain and paintings named Thyestes, a trilobite, eggs, comparison charts, pre-1950 restorations taken out); drawings of living lampreys and hagfishes are filed as `life`.

# Placodermi — arthrodires, antiarchs, ptyctodontids and other armoured jawed fishes (2026-12-30)

Done: atlas.yml runs 98 (census) and 103, 45 clade entries, 379 genus drafts, 16 excluded names. One-line summaries of 183 genera written by hand from the harvested text and general knowledge of the group, the others composed from the
PBDB record (group, age, countries); every entry carries a note to check them. Placement in docs/TREE_REVIEW.md. The orders hang from Gnathostomata; Placodermi has no clade entry, because it is probably a series of branches.

Open:
- **Homonyms (for the owner)**: *Euryaspis* (an Early Devonian arthrodire; the name has a turtle entry) and *Palaeomylus* (a ptyctodontid; the name has a mammal entry in Glires I) have no entry until a published replacement name is found or the owner chooses how to tell homonyms apart (see also *Leiodon*, *Thrinacodus*, *Aulacocephalus*).
- **Acmoniodus** has an entry in Chondrichthyes I, but PBDB files it in Ptyctodontidae: check which is right.
- **PBDB spellings**: Homostius (Homosteus in many works), Heterosteus (Heterostius), Rhachiosteus (Rachiosteus), Groenlandaspis (Gronlandaspis). *Gronlandaspis* carries occurrences in PBDB that are not in the entry of Groenlandaspis: join them.
- **Kimberleyichthys**: PBDB keeps the preoccupied name Kimberia. **Melanomontanosteus** replaces Melanosteus.
- **Minjinia, Janusiscus, Ramirosuarezia** are not in PBDB or in an article of their own: type species, age and place come from general knowledge and the title of the naming article. Read the papers.
- **Phlyctaeniidae, Actinolepididae and Holonematidae** follow PBDB and are probably mixtures of early branches.
- **Names without an age** (Changyonophyton, Coelosteichthys, Cratoselache, Oestophorus, Tollichthys, Yunnanacanthus...): old names with an authority and little else; Cratoselache may be a shark.
- **Bothriolepis** lists 86 species from PBDB; about a hundred have been named.
- Images were looked at on contact sheets (beetles and plants with the same genus names, churches of the village of Radotina, coats of arms, comparison charts, pre-1950 restorations taken out); many life restorations are by one artist and need the check of rule I4.

# Chondrichthyes III — rays, skates and sawfishes (2026-12-29)

Done: atlas.yml run 101, 35 clade entries, 279 genus drafts, 66 excluded names. One-line summaries written by hand from the harvested text and general knowledge of the group (nine composed from the PBDB record); ages and countries compared with the data by script;
every entry carries a note to check them. Present-day distribution from GBIF. Placement in docs/TREE_REVIEW.md. Hangs from Neoselachii of Chondrichthyes II: merge I and II first. With it the cartilaginous fishes have their genus volumes.

Open:
- **Pteromylaeus** (for the owner): kept by the Catalogue of Life, included in Aetomylaeus by English Wikipedia; both have entries.
- **Xiphotrygon** is probably the same as Heliobatis: find the reference and move it to the excluded names.
- **Sawskates**: thirteen genera that PBDB files in Sclerorhynchidae have no family in recent work and stand in Sclerorhynchoidei, *incertae sedis*.
- **Asterodermidae** is a natural group in one analysis of 2025 and a series of branches in another.
- **Disc width**: most stingrays are measured by the width of the disc. The atlas has no field for it, so they have no size.
- PBDB ranges of Raja, Dasyatis, Rhinobatos, Pristis, Gymnura and Rhinoptera reach too far back (old, wide use of the names).
- Images were looked at on contact sheets (Greek vases and paintings of the god Hypnos, maps, egg cases, a king of the title Raja taken out); drawings of living rays are filed as `life`: check them in the triage page.

# Chondrichthyes II — hybodonts and sharks (2026-12-29)

Done: atlas.yml runs 97, 100 and 102, 64 clade entries, 477 genus drafts, 110 excluded names. One-line summaries of about 435 genera written by hand from the harvested text and general knowledge of the group, the others composed from the PBDB record;
ages and countries compared with the data by script; every entry carries a note to check them. Present-day distribution from GBIF. Placement in docs/TREE_REVIEW.md. Hangs from Elasmobranchii of Chondrichthyes I, which must be merged first.

Open:
- **For the owner, one genus or two**: *Galeolamna* (Catalogue of Life; a synonym of Carcharhinus for PBDB), *Cosmopolitodus* and Carcharodon, *Carcharomodus* and Isurus, *Megaselachus* and Otodus, *Centroselachus* and Centroscymnus.
- **PBDB ranges that are too old**: many living genera (Carcharodon, Isurus, Squalus, Squatina, Etmopterus, Hemipristis...) carry Mesozoic records from the old, wide use of the names. Each has a note.
- **"Heterodontidae" of PBDB** holds a dozen Palaeozoic and Mesozoic spines and teeth (Hoplonchus, Lepracanthus, Lispacanthus...); they stand in Euselachii, *incertae sedis*. Some may be nomina dubia.
- **Hybodont families** need a recent revision; *Hybodus*, *Lissodus* and *Polyacrodus* are collective names.
- **Protospinax, Palaeocarcharias, Paraorthacodus** and the family Orthacodontidae: studies disagree, see their placement notes.
- **Formation names that are probably one unit**: this volume brings Dakota Sandstone (beside Dakota) and Headon Beds (beside Headon Hill) from PBDB; add them to `ALIASES` in `make_formations.py` after checking.
- Images were looked at on contact sheets (maps, jaws and X-rays of living sharks, dishes, portraits taken out); drawings of living sharks are filed as `life`: check them in the triage page.

# Chondrichthyes I — acanthodians, chimaeras and Palaeozoic sharks (2026-12-29)

Done: atlas.yml runs 96 and 99, 58 clade entries, 478 genus drafts, 30 excluded names. One-line summaries of about 300 genera written by hand from the harvested text and general knowledge of the group, the others composed from the PBDB record (group, age, countries);
ages and countries of all summaries were compared with the data by script; every entry carries a note to check them. Placement in docs/TREE_REVIEW.md. The volume opens Chondrichthyes: II and III hang from it.

Open:
- **Thrinacodus** (for the owner): the Devonian shark has the same name as the living rodent entry of Rodentia II. It has no entry until the owner chooses how to tell homonyms apart (see also *Leiodon*, *Aulacocephalus*); *Thrinacoselache*, now usually included in it, has one.
- **About 115 names without an age**: old names from Jordan's and Sepkoski's lists (Apodometes, Hoplodus, Mylax, Ochlodus, Pternodus...) with an authority and nothing else. Many are nomina dubia: read the Handbook of Paleoichthyology (Stahl 1999; Ginter, Hampe and Duffin 2010).
- **Euctenius** is more likely part of an amphibian than a eugeneodont; **Palaeospondylus** stands in Gnathostomata because no study agrees with another.
- **Psammodontidae and Copodontidae**: the contents follow PBDB; recent work keeps one or two genera in each.
- **Tomodus** and **Oracanthus** (Carboniferous holocephalans) are free names now but were not in the harvest: ask for them with `extra`. Other names found in the clade articles and missing here: Teslepis, Sodolepis, Solinalepis, Heslerodoides, Hokomata.
- **Prognathodus** is a holocephalan name in PBDB (a synonym of Myriacanthus) but also a well-known mosasaur without an entry in Lepidosauria I: harvest the mosasaur.
- **Areyongalepis** waits for the volume of jawless vertebrates.
- Images were looked at on contact sheets (ferns, a city, a poem, a snail, faunal charts taken out); drawings of living chimaeras are filed as `life`: check them in the triage page.

# Teleostei XVI — snappers, sea breams, surgeonfishes, anglerfishes and pufferfishes (2026-12-29)

Done: atlas.yml runs 89, 92 and 95, 73 clade entries, 591 genus drafts, 23 excluded names. One-line summaries written by hand from general knowledge of the group and compared with the harvested text; every entry carries a note to check them. Greatest lengths
filled from the harvested text; present-day distribution from GBIF. Placement in docs/TREE_REVIEW.md. Hangs from Eupercaria, the root of Teleostei XIV; merge XIV and XV first. With it the last branch of Percomorpha has its genus volumes.

Open:
- **Leiodon** (for the owner): the living pufferfish has the same name as the mosasaur entry of Lepidosauria I. It has no entry until the owner chooses how to tell homonyms apart (see also *Aulacocephalus*, Teleostei XIV).
- **Fossils known only from the list of a family article** (Chaoia, Croatosciaena, Landinisciaena, Leptosciaena, Pontosciaena, Pebasciaena, Equetulus, Protolarimus, Frizzellithus, Xenotolithus, Carpathospinosus, Prohollardia, Caucasiganus, Lagosiganus, Eomorone, Iraniplectus, Leiognathoides, Naslavcea, Parapristigenys): authority, and the stage when given, but no species, formation or material. Read the naming works.
- **Burtinia**: PBDB files a fossil palm under the same name; the authority of the fish is missing. **Arotrolepis**: authority of the genus missing.
- **Stephanodus, Grypodon, Indotrigonodon** (isolated teeth, compared with pycnodonts) are left out: check where they belong.
- Names only GBIF or COL give are in `data/census/not_written.yaml`.
- **No distribution yet** for nine living genera missing from the GBIF harvest (Abantennarius, Acanthocepola, Arotrolepis, Callaus, Colomesus, Owstonia, Pao, Rhonciscus, Sillaginopodys): the monthly gbif.yml run fills them.
- Images were looked at on contact sheets (palms and other plants of the genera Calamus and Tydemania, the town of Puck, coats of arms, maps and charts taken out); drawings of living fishes are filed as `life`: check them in the triage page.

# Teleostei XV — wrasses, sunfishes, grunters, sweepers and stargazers (2026-12-29)

Done: atlas.yml runs 88, 91 and 94, 43 clade entries, 322 genus drafts, 14 excluded names. One-line summaries written by hand from general knowledge of the group and compared with the harvested text; every entry carries a note to check them. Greatest lengths
filled from the harvested text; present-day distribution from GBIF. Placement in docs/TREE_REVIEW.md. Hangs from Eupercaria, the root of Teleostei XIV, which must be merged first.

Open:
- **Fossils without an order**: forty fossil perch-like genera whose sources place them only in the old, wide Perciformes stand directly in Eupercaria *incertae sedis*. Some may belong outside it.
- **Crassilabrus** and **Concholabrus**, split from Cheilinus in 2025: accepted by the World Register of Marine Species, not by the Catalog of Fishes; read the study for their authority and species.
- **Smerdis** may be the same as Dapalis (Teleostei XII), an extinct glassfish: PBDB keeps both. Check the literature before moving it to the excluded names.
- **Boreocentrarchus, Eochampsodon, Plesiopercichthys, Santosius and Synagropoides** are known here only from the lists of family articles: read the naming works.
- Parodax and Priobodianus were searched for by name and not found. Bare names of PBDB (Acanthonotus, Apolectus, Callyodon, Hypacanthus, Lonchistium, Matarchia) and names only GBIF or COL give are in `data/census/not_written.yaml`.
- **Hepthocara, Merriamina** (cusk-eel relatives) and **Praegaleagra** (cardinalfish) were harvested here and written in Teleostei IX, *incertae sedis*.
- **No distribution yet** for seven living genera missing from the GBIF harvest (Caesioscorpis, Chaenobryttus, Concholabrus, Crassilabrus, Olisthops, Parajulis, Schuettea): the monthly gbif.yml run fills them.
- Images were looked at on contact sheets (birds, people, maps and dishes taken out); drawings of living fishes are filed as `life`: check them in the triage page.

# Teleostei XIV — perches, groupers, scorpionfishes, sculpins and Antarctic icefishes (2026-12-29)

Done: atlas.yml runs 87, 90 and 93, 76 clade entries, 603 genus drafts, 15 excluded names. One-line summaries written by hand from general knowledge of the group and compared with the harvested text; every entry carries a note to check them. Greatest
lengths filled from the harvested text; present-day distribution from GBIF. Placement in docs/TREE_REVIEW.md. Hangs from Percomorpha, the root of Teleostei IX, and opens Eupercaria: Teleostei XV and XVI hang from it.

Open:
- **Aulacocephalus** (for the owner): the living goldribbon soapfish has the same name as the dicynodont entry of the Synapsida volume, and an entry name is unique in the atlas. It has no entry until the owner chooses how to tell homonyms apart. The same happens with the pufferfish *Leiodon* and the mosasaur (Teleostei XVI).
- **Cryodraco or Pagetodes** (for the owner): the Catalogue of Life uses *Pagetodes*, English Wikipedia *Cryodraco*; the entry is under *Cryodraco*.
- **Fossils known only from the list of a family article**: Agnevichthys, Palaeopholis, Kerocottus, Paraophiodon, Proeleginops, Mesetaichthys, Eopterois, Hemitripterella and Vixperca have authority and stage but no species, formation or material: read the naming works.
- **Dinogunellus** is kept apart from Stichaeus as in the Catalog of Fishes; FishBase unites them.
- Anthias and Caracanthus still list species without an authority year, probably placed in other genera today.
- Burtinia: PBDB files a fossil palm under the name; the authority of the fish is missing.
- Names only GBIF gives (Currupiscis, Stigmatonotus, Nannapogon, Schistoperca, Cretaserranus, Edentoliparis, Japonopsychrolutes) are in `data/census/not_written.yaml`.
- Images were looked at on contact sheets (birds, people, maps, larvae and dishes taken out); drawings of living fishes are filed as `life`: check them in the triage page.

# Teleostei XIII — cichlids, silversides, flyingfishes, killifishes and livebearers (2026-12-28)

Done: atlas.yml runs 83 and 86, 60 clade entries, 555 genus drafts, 17 excluded names. One-line summaries written by hand from general knowledge of the group and compared with the harvested text; every entry carries a note to check them. Greatest lengths
filled from the harvested text; present-day distribution from GBIF. Placement in docs/TREE_REVIEW.md. Hangs from Ovalentaria, the root of Teleostei XII, which must be merged first.

Open:
- **Missing fossils**: Mahengechromis (Eocene, Tanzania) and Baringochromis (Miocene, Kenya) are named in the harvested texts but neither PBDB, GBIF nor a Wikipedia article gave them to the census. Harvest them with `extra`, together with a search for other African fossil cichlids.
- **Lake Victoria cichlids**: the genera split from Haplochromis are written only when the Catalogue of Life or Wikipedia recognises them (Pundamilia, Yssichromis, Gaurochromis...); Harpagochromis, Lipochromis, Prognathochromis, Ptyochromis and others went to the excluded names on the word of GBIF. For the owner: one large genus, or all of them?
- **Cypholebias** (excluded, GBIF) has the same status as Acantholebias, Argolebias and Gymnolebias, which the Catalogue of Life accepts: check the revision of 2023.
- Lebias, Prolebias, Paralebias and Parafundulus need a recent revision of the fossil killifishes.
- Hemilampronites (Cretaceous scales), Rogenites, Zelosis, Scomberessus and Gephyrura may be nomina dubia.
- Bare names without a description in the harvest: Allochromis, Ptenonotus, Hiatirhaphis, Nasutoryzias, Eremodon, Jabarichromis, Shuja, Raddaella.
- **No distribution yet** for 16 living genera missing from the GBIF harvest (Alepidomus, Aphaniops, Bleheratherina, Craterocephalus, Doboatherina, Garmanella, Herotilapia, Heterotilapia, Hubbsina, Hypoatherina, Microdontochromis, Neetroplus, Nosferatu, Sashatherina, Teramulus, Trigonectes): the monthly gbif.yml run fills them.
- Most genera still lack holotype, material and biology. The images were looked at on contact sheets (stills of the film Nosferatu, the god Tlaloc, coats of arms of Quintana, insects of Kiunga, maps and plates of many species taken out); drawings of living fishes are filed as `life`: check them in the triage page.
- **Next volumes**: Eupercaria, the last branch of the percomorphs (wrasses, perches, sea breams, sculpins, pufferfishes, anglerfishes...), more than a thousand genera: propose a division before the harvest.

# Teleostei XII — mullets, damselfishes, dottybacks, clingfishes and blennies (2026-12-28)

Done: atlas.yml runs 82 and 85, 29 clade entries, 349 genus drafts. One-line summaries written by hand from the harvested text and general knowledge of the group; every entry carries a note to check them. Greatest lengths filled from
the harvested text; present-day distribution from GBIF. Placement in docs/TREE_REVIEW.md. Hangs from Percomorpha, the root of Teleostei IX. Opens Ovalentaria: Teleostei XIII hangs from it.

Open:
- **Gobiesocidae** (55 genera) needs its subfamilies: read the revision of 2020 (Conway and colleagues) for their genera.
- Validity (M1): Moolgarda (a disputed name, used by the most recent work), Liza, Premnas (often in Amphiprion), Pseudoambassis, Hypocritichthys, Minimugil. Damalichthys went to the excluded names on the word of GBIF: PBDB keeps it.
- **Unguitrema** and **Valamugil** are accepted only by GBIF and were not written; Unguitrema may be valid.
- **Paranarrhichas** (Eocene, Namibia) is a doubtful blenny.
- Pseudoplesiops occasus and P. rubiceps lack a usable authority in the harvest.
- Most genera still lack holotype, material and biology. The images were looked at on contact sheets (the country of Oman, plants and butterflies under Gouania, a monument at Los Arcos, X-rays and plates of many species taken out); drawings of living fishes are filed as `life`: check them in the triage page.

# Teleostei XI — swamp eels, gouramis, snakeheads, jacks, billfishes and flatfishes (2026-12-28)

Done: atlas.yml runs 81 and 84, 51 clade entries, 305 genus drafts, 9 excluded names. One-line summaries written by hand from the harvested text and general knowledge of the group; every entry carries a note to check them. Greatest lengths
filled from the harvested text; present-day distribution from GBIF. Placement in docs/TREE_REVIEW.md. Hangs from Percomorpha, the root of Teleostei IX.

Open:
- Validity (M1): the trevallies split from Carangoides (Carangichthys, Ferdauia, Turrum, Kaiwarinus...), Scyris, Myzopsetta, Ophichthys and Typhlosynbranchus are recognised by English Wikipedia, while GBIF sinks them (note in each entry).
- **Hypsopsetta, Kareius, Perissias and Tanakius** are accepted only by GBIF and were not written; Perissias is probably valid.
- **Rhombus**: PBDB files Miocene soles of Croatia under this old name of Scophthalmus; find where these species belong now.
- **Nardoichthys**, **Quasimullus**, **Exellia** and **Cyclopoma** have no settled place in Percomorpha.
- Hemirhabdorhynchus, Embalorhynchus, Rotundorhynchus and Thalattorhynchus rest on pieces of the bill; some may be nomina dubia.
- Most genera still lack holotype, material and biology. The images were looked at on contact sheets (milk-cap mushrooms named Lactarius, a band called Samaris, snake eels under Ophichthys, portraits, plates and jars taken out); drawings of living fishes are filed as `life`: check them in the triage page.

# Teleostei X — seahorses, gurnards, goatfishes, dragonets, mackerels and tunas (2026-12-28)

Done: atlas.yml runs 77 and 80, 34 clade entries, 299 genus drafts, 24 excluded names. One-line summaries written by hand from the harvested text and general knowledge of the group; every entry carries a note to check them. Greatest lengths
filled from the harvested text; present-day distribution from GBIF. Placement in docs/TREE_REVIEW.md. Hangs from Percomorpha, the root of Teleostei IX, which must be merged first.

Open:
- **Bare names**: Cariniceps, Eucynodus, Toxopoma (Owen 1854), Scomberodon, Trichiurichthys, Pinulothunnus and Xestias are little-studied fossils; some may be nomina dubia.
- **Eutrichiurides**: PBDB gives a wider range than the text; ear stones reach up to the Pleistocene.
- **Uylyakushlyukia** (Bannikov 2026) has no age or species in the harvested sources.
- Agarcia and Petrodavia are only tentatively medusafishes; Gasterorhamphosus is read as the oldest syngnathiform.
- Most genera still lack holotype, material and biology. The images were looked at on contact sheets; drawings of living fishes are filed as `life`: check them in the triage page.
- **Next volumes**: the other percomorphs: Anabantaria and Carangaria, Ovalentaria, Eupercaria (propose a division).

# Teleostei IX — cusk-eels, toadfishes, cardinalfishes, sleepers and gobies (2026-12-28)

Done: atlas.yml runs 76 and 79, 33 clade entries, 574 genus drafts. One-line summaries written by hand from the harvested text and general knowledge of the group; every entry carries a note to check them. Greatest lengths filled from
the harvested text; present-day distribution from GBIF. Placement in docs/TREE_REVIEW.md. Hangs from Acanthopterygii, a clade of Teleostei VIII, which must be merged first.

Open:
- Validity (M1): Amoya, Coranthus, Ego, Enypnias, Kimberleyeleotris, Pennatuleviota, Pseudorhinogobius, Pycnomma, Tukugobius and Zosterisessor are accepted by the Catalogue of Life, but English Wikipedia files them under another genus (note in each entry). Tauredophidium and Xyelacyba went to the excluded names as synonyms of Acanthonus on the word of Wikipedia alone: find the revision.
- **Apogonoides** Arambourg 1927 (fossil, Oran): GBIF lists the name as a synonym of the living Cercamia; probably a homonym.
- **Paralates**: a 2025 study calls it a stem freshwater sleeper, a 2026 study disputes this; it stands in Gobioidei *incertae sedis*. **Kreyenhagenius** has no clear place and stands in Percomorpha.
- Asra, Apocryptichthys, Hoplobrotuloides, Paragobiopsis, Xiphiurus and a few others are bare names: no description was harvested.
- Many fossil cusk-eels, brotulas and gobies are known only from ear stones; they are kept when PBDB or another source treats them as valid.
- Most genera still lack holotype, material and biology. The images were looked at on contact sheets (a shop called Aruma, graffiti "Ego", yoga classes, the island of Rotuma, egg drawings, maps and charts taken out); drawings of living fishes are filed as `life`: check them in the triage page.

# Teleostei VIII — cods, dories, opahs, squirrelfishes, whalefishes and other early spiny-rayed fishes (2026-12-28)

Done: atlas.yml runs 75 and 78, 54 clade entries, 350 genus drafts. One-line summaries written by hand from the harvested text and general knowledge of the group; every entry carries a note to check them. Greatest lengths filled from
the harvested text; present-day distribution from GBIF. Placement in docs/TREE_REVIEW.md. Hangs from Neoteleostei, a clade of Teleostei VII.

Open:
- Validity (M1): Ataxolepis, Cetomimoides, Eutaeniophorus, Megalomycter, Mirapinna, Parataeniophorus and Vitiaziella rest on larvae or males of whalefishes; Strinsia has no species in the Catalogue of Life; Arnoldites, Inocentrus, Paratichthys and Rankinian are bare PBDB names.
- **No description harvested**: Aspesaipichthys, Freigichthys, Iratusichthys and Trichophanes; find their naming papers.
- **Protobrotula** (PBDB: Phycidae; older works: a brotula) stands in Gadoidei *incertae sedis*.
- **Gondwanacanthus** (Barremian–Aptian of Brazil) would be the oldest acanthomorph: read the naming paper.
- Genera known only from fossil scales (David 1956) or ear stones are kept when PBDB or another source treats them as valid.
- The ranges of fossil genera that PBDB flags as living (Berycopsis, Hoplopteryx, Caproberyx…) were corrected by hand.
- Most genera still lack holotype, material and biology. The images were looked at on contact sheets (the town of Mora, people at Sio, maps, charts and plates taken out); drawings of living fishes are filed as `life`: check them in the triage page.

# Teleostei VII — salmons, pikes, smelts, dragonfishes, lizardfishes and lanternfishes (2026-12-27)

Done: atlas.yml runs 69 and 72, 42 clade entries, 343 genus drafts. One-line summaries written by hand from the harvested text and general knowledge of the group; every entry carries a note to check them. Greatest lengths and
present-day distribution filled from the harvested data. Placement in docs/TREE_REVIEW.md. Hangs from Teleostei, like Teleostei I and II.

Open:
- Validity (M1): Empo (perhaps Cimolichthys), Smilodonichthys and Rhabdofario (usually in Oncorhynchus), Nannobrachium (perhaps Lampanyctus), Planesox.
- **Ages to check**: the PBDB ranges of Enchodus, Bathylagus and Saurorhamphus include doubtful records.
- **Ginsburgia** replaces *Humbertia*, a name already in use; PBDB still files the genus under the old one (`pbdb_name`).
- **Leptosomus** (a synonym of Sardinioides) is not in the excluded names, because the same name belongs to a living bird with an entry (rule G1). Same question as *Cynodon* and *Orthodon*.
- Genera known only from ear stones are kept when a source treats them as valid; collective otolith names are left out (`data/census/not_written.yaml`).
- Most genera still lack holotype, material and biology. The images were looked at on contact sheets; drawings of living fishes are filed as `life`: check them in the triage page.
- **Next volume**: Acanthomorpha (spiny-rayed fishes), by far the largest group of fishes: propose a division before the harvest.
# Teleostei VI — catfishes of the suborder Siluroidei (2026-12-27)

Done: atlas.yml runs 68, 71, 73 and 74, 34 clade entries, 378 genus drafts. One-line summaries written by hand from the harvested text and general knowledge of the group; every entry carries a note to check them. Greatest lengths and
present-day distribution filled from the harvested data. Placement in docs/TREE_REVIEW.md. Hangs from Siluriformes, a clade of Teleostei V, which must be merged first.

Open:
- Validity (M1): Selenaspis, Aspistor, Amissidens, Pelteobagrus, Coreobagrus, Chandramara, Euchiloglanis, Perrunichthys and Cephalosilurus are kept by PBDB or the Catalogue of Life but sunk by English Wikipedia; each has a note.
- **Batrochoglanis**: the length in the Wikipedia article (80 cm) looks like a slip for 8 cm.
- Most genera still lack holotype, material and biology. The images were looked at on contact sheets (plants under Andersonia and Ariopsis, portraits under Arius, food, markets, eggs, maps and buildings taken out); drawings of
  living fishes are filed as `life`: check them in the triage page.
- Fossils with no agreed family stand in Siluroidei *incertae sedis*; some lack species, formations or exact ages.
- **Hito**, **Balroglanis** and **Gnathobagrus** are accepted by the Catalogue of Life but doubtful or synonyms in GBIF: decide (M1). Hildadoras, Brachysynodontis, Hemisynodontis, Liauchenoglanis and Neotropius went to the excluded names.
- The subfamilies of Heptapteridae and Ariidae are not used yet.
- Clades marked DEF need a primary diagnosis.

# Teleostei V — armoured, pencil and South American primitive catfishes (2026-12-27)

Done: atlas.yml runs 67 and 70, 19 clade entries, 191 genus drafts. One-line summaries written by hand from the harvested text and general knowledge of the group; every entry carries a note to check them. Greatest lengths and
present-day distribution filled from the harvested data. Placement in docs/TREE_REVIEW.md. Hangs from Otophysi, a clade of Teleostei II.

Open:
- **Macrotocinclus** and **Pseudocambeva** have no species list yet; the genera separated from *Trichomycterus* in 2026 (Mauri, Eremoglanis, Pericambeva, Pseudocambeva, Parascleronema) stand in Trichomycteridae *incertae sedis* until their papers are read.
- Most genera still lack holotype, material and biology. The images were looked at on contact sheets; drawings of living fishes are filed as `life`: check them in the triage page.
- **Stenolicmus**: the length in the Wikipedia article (29.5 cm) looks like a slip for millimetres.
- Three clipped PNG pictures (Dianema, Hoplosternum, Scleromystax) could not be downloaded and were left out.
- Clades marked DEF need a primary diagnosis.

# Teleostei IV — characins and Neotropical knifefishes (2026-12-26)

Done: atlas.yml runs 62 and 64, 45 clade entries, 356 genus drafts. One-line summaries written by hand from the harvested text and general knowledge of the group; every entry carries a note to check them. Greatest lengths and
present-day distribution filled from the harvested data. Placement in docs/TREE_REVIEW.md. Hangs from Otophysi, a clade of Teleostei II, which must be merged first.

Open:
- **Cynodon** (dogtooth characins, a valid living genus) has no entry: the same name stands in the excluded names of another volume as a junior synonym of a mammal, and rule G1 forbids both. For the owner: decide how a valid genus
  and an excluded homonym can stand side by side.
- Most genera still lack holotype, material and biology. The images were looked at on contact sheets (photographs of the Akawaio people, landscapes of Bario, statues of Astyanax, plates of many species and tooth scans taken out);
  drawings of living fishes are filed as `life`: check them in the triage page.
- Living genera placed directly in Acestrorhamphidae and Stevardiidae: the subfamilies of Melo and colleagues (2024) are still to be added.
- Validity (M1): Amblystilbe, Brachyalestes, Holoshesthes, Holopristis, Paramyloplus, Bramocharax (often in Astyanax), Piabucina (often in Lebiasina), Hemistichodus and Monostichodus.
- Fossils known only from the lists of the cited clade revisions (Alestoides, Arabocharax, Bunocharax, Eurocharax, Sindacharax, Mahengecharax, Eotexachara, Primuluchara, Tiupampichthys, Paleotetra, Bryconetes, Plesiocurimata):
  species, formations and exact ages to add from the naming papers.
- **Arhinolemur** takes in Megaleporinus (Panzeri 2026): the living leporins of that genus stand under the older name.
- **Next volume**: Siluriformes (catfishes), about 500 genera: propose a division before the harvest.
- Clades marked DEF need a primary diagnosis.
# Teleostei III — carps, minnows, loaches and suckers (2026-12-26)

Done: atlas.yml runs 61 and 66, 31 clade entries, 601 genus drafts. One-line summaries written by hand from the harvested text and general knowledge of the group; every entry carries a note to check them. Greatest lengths and
present-day distribution filled from the harvested data. Placement in docs/TREE_REVIEW.md. Hangs from Otophysi, a clade of Teleostei II, which must be merged first.

Open:
- **Orthodon** (the Sacramento blackfish, a valid living genus) has no entry: the same name stands in the excluded names of another volume, and rule G1 forbids both (same case as *Cynodon* in Teleostei IV). For the owner.
- **Salmostoma / Salmophasia**: written as Salmostoma (Wikipedia); the Catalogue of Life uses Salmophasia.
- Most genera still lack holotype, material and biology. The images were looked at on contact sheets (maps, landscapes, people, jars, fin and tooth plates taken out); drawings of living fishes are filed as `life`: check them in the triage page.
- The subfamilies of Cyprinidae and the tribes of Labeoninae and Smiliogastrinae move between recent studies; genera listed only in Cyprinidae are *incertae sedis*.
- Validity (M1): genera named or raised again since 2022 (stone loaches, shiners split from Notropis, gudgeons, labeonines) rest on the Catalog of Fishes lists quoted by Wikipedia; GBIF often still has them as synonyms.
- Fossils known only from the lists of the cited clade revisions (Plesiomyxocyprinus, Vasnetzovia, Wilsonium, Dezaoia, Eoctenopharyngodon, Eoxenocypris, Ikiculter, Palaeogobio, Yucypris, Tianshanicus, Mystocheilus, Hsianwenia,
  Paleoschizothorax, Plesioschizothorax, Tchunglinius, Pauciuncus, Eosytchevskia, Hadromos): species, formations and exact ages to add from the naming papers.
- **Genera the Catalogue of Life accepts but Wikipedia sinks** (Acrocheilus and Moapa in Gila; Chuanchia, Gymnocypris, Herzensteinia and Platypharodon in Schizopygopsis; Iksookimia, Kichulchoia and Niwaella in Cobitis; Akrokolioplax, Anematichthys, Discolabeo,
  Heminoemacheilus, Huigobio, Paramisgurnus, Parasqualidus): written, each with a note; decide their validity (M1).
- Alisodon, Aphelichthys, Diastichus, Hexapsephus, and Idadon have no dated occurrence in PBDB: ages pending.

# Teleostei II — herrings, anchovies, slickheads, milkfish and the first otophysans (2026-12-25)

Done: atlas.yml runs 60 and 63, 35 clade entries, 246 genus drafts. One-line summaries written by hand from the harvested text and general knowledge of the group; every entry carries a note to check them.
Placement in docs/TREE_REVIEW.md. Built on top of Teleostei I, which must be merged first.

Open:
- Most genera still lack size, holotype, material and biology. The images were looked at on contact sheets (sumacs under Searsia, food dishes, charts, album pages, larva plates and multi-species plates taken out); drawings of living
  fishes are filed as `life`: check them in the triage page.
- **Fossil clupeoids**: many genera once in Clupeidae stand directly in Clupeoidei, *incertae sedis*, after Marramà and Carnevale (2026). Next step: read that paper and place them.
- Genera without an article, known only from the lists of the cited clade revisions (Aijaichthys, Ancashichthys, Apulichthys, Caboellimma, Cynoclupea, Garganoclupea, Italoclupea, Karaganops, Kwangoclupea, Lecceclupea...): find the
  naming papers, ages and formations.
- Validity (M1): Thrissina (often sunk in Thryssa), Hakeliosomus (perhaps Ramallichthys), Pseudohilsa, Xenophanis, Azalois. Eucoelogaster replaces Coelogaster, a name already in use.
- **Next volumes**: Teleostei III (Cypriniformes), Teleostei IV (Characiformes and Gymnotiformes); Siluriformes (catfishes) come after them.
- Clades marked DEF need a primary diagnosis.

# Teleostei I — tarpons, bonefishes, eels and bonytongues (2026-12-25)

Done: atlas.yml runs 56 and 58, 49 clade entries, 389 genus drafts (206 living), one-line summaries written by hand from the harvested text or, where there is no article, from the PBDB record or the Catalogue of Life.
Placement in docs/TREE_REVIEW.md. Built on top of Actinopterygii II, which must be merged first.

Open:
- Most genera still lack size, holotype, material and biology; 104 are *incertae sedis*. The primary literature has to be read, above all for the fossils without a Wikipedia article.
- **Pictures**: at most four candidates per living genus were looked at; the triage page holds several hundred more photographs of morays, snake eels and elephantfishes.
- **Genera known only from ear stones** (Pollerspoeckia, Protanago, Tonganago, Notoconger, Maxwelliella...) are written because PBDB lists them as valid; check their material and relatives.
- **Living names the Catalogue of Life does not have**: Congermuraena, Rhechias, Pseudoxenomystax, Lemkea, Parbatmya and Heterenchelys are probably synonyms (M1). They are kept as fossil names until checked.
- Validity (M1): Eohiodon beside Hiodon; Dapedoglossus and Phareoides beside Phareodus. Gymnothorax is not a natural group.
- **Albula** and **Echidna** share their names with a snail and a mammal in PBDB: authority and species come from the Catalogue of Life; check the fossil occurrences of Albula.
- Tanichthys Jin 1991 (Early Cretaceous, Shandong) has the name of a living minnow: find its replacement name before writing it.
- Genera known only from the lists of the cited clade revisions have no age or formation (Eoenchelys, Histialosa, Laminospondylus, Parasyllaemus, Albulelops, Phosphonatator, Thrissipteroides, Chetungichthys, Yanbiania, Plesiolycoptera,
  Brychaetoides, Furichthys, Magnigena, Phareodusichthys, Sinoglossus).
- **Next volume**: Clupeocephala (herrings, carps, catfishes, characins...), to be cut at its large natural divisions.
- Clades marked DEF need a primary diagnosis.

# Actinopterygii II — gars, bowfins, pycnodonts and the stem teleosts (2026-12-25)

Done: atlas.yml runs 55, 57 and 59, 60 clade entries, 487 genus drafts (3 living), 52 excluded names. One-line summaries written by hand from the harvested text or, for genera without an article, from the PBDB record.
Placement in docs/TREE_REVIEW.md.

Open:
- About half of the genera have no Wikipedia article, and 282 have no picture: their primary literature has to be read. Most genera still lack size, holotype, material and biology.
- 136 genera are *incertae sedis*, most of them directly in Teleostei or Pycnodontiformes. Next step: read a recent phylogeny of the stem teleosts.
- **Old wastebasket genera** whose PBDB species list and age range have to be cleaned: Pholidophorus, Leptolepis, Lepidotes, Semionotus, Pycnodus, Gyronchus.
- Validity (M1): Liodesmus, Raphiosaurus, Kankatodus, Paralepidosteus, Polypsephis; Conosaurus has a Miocene age in PBDB, far too young for its supposed relatives.
- Uydenia (early Permian, Kazakhstan) belongs to Actinopterygii I and still has to be written there. Names left for later teleost volumes are in data/census/not_written.yaml.
- Clades marked DEF need a primary diagnosis.

# Actinopterygii I — bichirs, sturgeons, paddlefishes and the early ray-finned fishes (2026-12-25)

Done: atlas.yml runs 46, 48, 49, 53 and 54, 27 clade entries, 463 genus drafts (8 of them with living species), one-line summaries written by hand from the harvested text or, for the many genera without an article, from
the PBDB record. Placement in docs/TREE_REVIEW.md. Built on top of Sarcopterygii, which must be merged first.

Open:
- Most genera still lack size, holotype, material and biology, and about 290 have no Wikipedia article: their primary literature has to be read. The images were looked at on contact sheets (plants, coats of arms, maps, a butterfly
  and comparison plates taken out): check them in the triage page.
- **"Palaeonisciformes"** is a grade: about 260 genera stand directly in Actinopterygii, *incertae sedis*. Next step: read a recent phylogeny of the Palaeozoic forms (eurynotiforms, haplolepids, eurynotoidiforms,
  discordichthyiforms, Rhadinichthyidae...) and add the groups it supports.
- **Sturgeon genera** follow the revision of 2025 (Huso and Sinosturio in a wide sense). PBDB, the Catalogue of Life and GBIF still use Acipenser, so Huso and Sinosturio have no distribution map, and the map of Acipenser counts all three.
- **Next volume**: gars, bowfins and their extinct relatives (Holostei, Pycnodontiformes, stem teleosts). Names left for it are in data/census/not_written.yaml (Angolaichthys, Guizhoubrachysomus, Eurypoma, Kankatodus, Tahnaichthys...).
- Validity (M1): Chirodus beside Amphicentrum; Tatarstanichthys, Franchessella and Stephaniella (2026) known only through Wikipedia lists; Ameghinichthys, Asarotus and Aethocephalichthys (no agreed relatives).
- Genera known only from the lists of the cited clade revisions have no age or formation (Denwoodichthys, Endemichthys, Geitonichthys, Hiascoactinus, Molybdichthys, Phlyctaenichthys, Schizurichthys, Duwaichthys, Shuniscus,
  Triassodus, Turgoniscus, Xingshikous and the fossil bichir relatives named in 1996 and 1997).
- Ages to check: Helichthys (one species from Namibia is far older than the others), Procheirichthys (named from Australia by Wade, but PBDB has only a Moroccan record).
- Clades marked DEF need a primary diagnosis.

# Sarcopterygii — coelacanths, lungfishes and the fish-like relatives of tetrapods (2026-12-25)

Done: atlas.yml runs 45, 47 and 50, 30 clade entries, 298 genus drafts (4 living), one-line summaries written by hand from the harvested text. Placement in docs/TREE_REVIEW.md.

Open:
- Most genera still lack size, holotype, material and biology. The images were looked at on contact sheets (plants called Chrysolepis and Cryptolepis, moths, the town of Canowindra, Mount Pelion, a bichir
  under Ligulalepis, comparison plates, maps and flipped copies taken out): check them in the triage page.
- **Onychodontida**: one analysis (Mondéjar-Fernández 2020) finds a grade, not a natural group. For the owner: keep the clade or dissolve it.
- **Whiteiidae**: recovered by Ferrante and Cavin (2025), not by Toriño and colleagues (2021).
- **Devonian lungfishes** stand directly in Dipnoi, *incertae sedis*, except Dipnorhynchidae: read a recent phylogeny to place them.
- Validity (M1): Dumfregia (Rhabdoderma?), Grossipterus (Dipterus?), Jarvikina (Eusthenopteron?), Sunwapta (sunk in Chirodipterus by PBDB), Synthetodus. Spelling: Sauripterus or Sauripteris, Lupaceradotus or Lupaceratodus.
- Fishes known only from the revision of Borgen and Nakrem (2016) or from old names have no age or formation (Geptolepis, Lamprotolepis, Lohsania, Megapomus, Peregrina, Shirolepis, Thysanolepis, Viluichthys...).
- Old names with a PBDB record and nothing else are in data/census/not_written.yaml (Apedodus, Coelosteus, Diplopterus, Glyptolaemus, Peplorhina...).
- Palaeophichthys: the census finds it both among the lungfishes and the ray-finned fishes; it is written here as a lungfish.
- Clades marked DEF need a primary diagnosis.

# Neobatrachia II — Ranoidea: true frogs, narrow-mouthed frogs, reed frogs and relatives (2026-12-25)

Done: atlas.yml runs 40 to 42, 29 clade entries, 202 genus drafts, one-line summaries written by hand from the harvested text. Placement in docs/TREE_REVIEW.md. Australobatrachus came with this harvest and
stands in Neobatrachia I.

Open:
- Most genera still lack size, holotype, material and biology. Images: check them in the triage page.
- To confirm: the nine genera split from Hylarana (docs/DECISIONS.md).
- Genera without a species list: Rohanixalus, Pterorana, Phrynoderma, Thaumastosaurus, Ericabatrachus, Wijayarana, Sylvirana. Phrynoderma has no genus article and rests on one paper.
- Fossil frogs named "Rana" and other old names in PBDB were not revised. Indorana and Thaumastosaurus: read the recent descriptions.
- Clades marked DEF need a primary diagnosis.

# Neobatrachia I — modern frogs and toads outside Ranoidea (2026-12-25)

Done: atlas.yml runs 39, 43 and 44 (run 39 stopped at the time limit of the workflow, after the data and before the contact sheets), 45 clade entries, 299 genus drafts, one-line summaries written by hand from
the harvested text. Placement in docs/TREE_REVIEW.md.

Open:
- Most genera still lack size, holotype, material and biology. The images were looked at on contact sheets (plates with many species, distribution maps, call diagrams, drawings, tadpoles and other animals taken out):
  check them in the triage page.
- Frogs are measured without the legs (snout to vent), so a length is given only when a source states it for the genus.
- Clades marked DEF need a primary diagnosis, above all the families known only by molecular data. Hylini: check its content against Faivovich and colleagues (2005, 2018).
- **Pelodryadidae**: the 35 genera of 2025 are new; some have no species list yet (Colleeneremia, Drymomantis, Dryopsophus, Mahonabatrachus, Mosleyia, Pengilleyia, Rawlinsonia, Sandyrana, Saganura, Coggerdonia).
- Validity (M1): Julianus (often sunk in Scinax); Atopophrynus and Geobatrachus (no agreed family); Gigantobatrachus beside Calyptocephalella; Wawelia; Etnabatrachus (doubtful in GBIF).
- Fossils without a recent analysis read: Eophractus, Eorubeta, Estesiella, Neoprocoela, Uberabatrachus, Wawelia. Eorubeta and Neoprocoela have recent redescriptions (named in the harvested articles).
- Genera without a picture: see the registry. The free pictures of Nyctimystes on Commons show species that now stand in other genera.
- **Older volumes**: articles of single-species genera were not read before 2026-12-25 (docs/DECISIONS.md). A `wiki_retry` run would add their text to the thin drafts.

# Lissamphibia I — salamanders, caecilians, albanerpetontids and frogs outside Neobatrachia (2026-12-24)

Done: atlas.yml run 35 (Wikipedia categories, Catalogue of Life) and run 37 (five genera the first run missed), 42 clade entries, 307 genus drafts (131 living),
one-line summaries written by hand from the harvested text. Placement in docs/TREE_REVIEW.md. Built on top of Tetrapoda I, which must be merged first.

Open:
- Most genera still lack size, holotype, material and biology. The images were looked at on contact sheets; check them in the triage page.
- Frogs are measured without a tail (body length), so a length is given only when a source states it.
- **Nevobatrachus** Mahony 2019 is the replacement name of the Cretaceous frog Cordicephalus Nevo 1968 (name already in use). PBDB keeps the old name (`pbdb_name`).
- Ages still missing for fossils without PBDB occurrences: Lutetiobatrachus, Messelobatrachus, Miopelobates, Orthophyia, Opisthocoelellus, Wolterstorffiella and others.
- Neighbours in Megophryidae (Atympanophrys, Boulenophrys, Brachytarsophrys, Ophryophryne, Pelobatrachus, Xenophrys...): the Catalogue of Life splits what other lists keep in
  Megophrys. All are written as valid genera; for the owner to confirm.

# Tetrapoda I — four-limbed vertebrates outside the amniotes and the living amphibians (2026-12-24)

Done: atlas.yml run 34 (Wikipedia categories) and run 38 (Devonian and burrowing genera the first run missed), 59 clade entries, 489 genus drafts, all extinct,
with one-line summaries written by hand from the harvested text and then searched for claims it does not support. Placement in docs/TREE_REVIEW.md.
Built on top of the Fordonia fix, which must be merged first.

Open:
- Most genera still lack holotype, material and biology, and many lack a size. For the recumbirostrans PBDB places inside Amniota the harvest has only the
  Wikipedia article: species, formations and occurrences are pending (Batropetes, Brachydectes, Cardiocephalus, Euryodus, Pariotichus, Sparodus and others).
- The images were looked at on contact sheets (size charts, limb-comparison plates, old engravings, a garden statue, an airline hangar and a pope taken out);
  check them in the triage page.
- **"Microsaurs"** outside Recumbirostra (Microbrachis, Hyloplesion, Tuditanus, Crinodon, Boii...) stand in Reptiliomorpha *incertae sedis*. To be placed one by one from
  a recent analysis (Pardo et al. 2017 and later work on Recumbirostra).
- PBDB files Recumbirostra inside Amniota; other analyses keep it outside. Here it stands in Reptiliomorpha. For the owner: move it if the amniote position wins.
- Validity (M1): Cricotus (its type species is a nomen dubium in one view) beside Archeria; Papposaurus; Heptasaurus; Glaukerpeton; Ferganobatrachus; Llistrofus;
  Peronedon, which PBDB sinks in Diplocaulus and the cited revision keeps.
- Names with a PBDB record and nothing else (Eosauravus, Smilerpeton, Trigonosternum...) and Nagini are in data/census/not_written.yaml until a source is read.
- Fish-like relatives (Tiktaalik, Panderichthys, Elpistostege) belong to a later volume. Asaphestera stays in Synapsida, Hylonomus and Brouffia in Sauropsida.

# Lepidosauria VII — colubrid snakes (2026-12-24)

Done: atlas.yml run 30 (Wikipedia categories of `sources.yaml`) and run 33 (Leptomicrurus, Uromacerina, Wallophis), 10 clade entries from the cited Wikipedia
revisions and PBDB, 289 genus drafts with summaries written by hand from the harvested text and then searched for claims it does not support. Placement in
docs/TREE_REVIEW.md. Built on top of Lepidosauria VI, which must be merged first. Leptomicrurus (Elapidae) went into Lepidosauria VI.

Open:
- Most genera still lack size, holotype, material and biology. The images were looked at on contact sheets (plants of the namesakes Grayia and Salvadora, places
  called Sonora and Arizona, maps, old plates, jars and collages taken out): check them in the triage page.
- **Dipsadinae and Xenodontinae**: which genera are xenodontines comes from general knowledge of Zaher et al. (2009) and Grazziotin et al. (2012), not from the
  papers themselves. Check it against them, or keep every such genus in Dipsadinae. Xenodontinae hangs from Dipsadinae here, so nothing is misplaced at the higher level.
- Clades marked DEF need a primary diagnosis.
- No source read yet: Wallophis and Uromacerina (not_written.yaml), both living and valid; Liparophis; the old names Abastor, Cyclophis, Lodia and Tropidonotus.
- Chotaophis, Gansophis and Sivaophis (Siwalik Group, Pakistan): age and formation to be read in Head 2005. Paraxenophis and Periergophis (Maramena, Greece):
  locality and beds in Georgalis et al. 2019.
- Validity (M1): Seminatrix (Liodytes in Wikipedia and GBIF); Rhinechis, sunk in Zamenis, leaves the fossil Rhinechis agassizii without a genus entry; Mesotes,
  Blythia, Xyelodontophis and Dryophylax, which the Catalogue of Life harvest does not list.
- Fossils with no subfamily agreed stand directly in Colubridae *incertae sedis* (placement notes in the entries).
- Dromophis (Psammophiidae, Lepidosauria VI) and Eridiphas (Dipsadinae) were not collected: accepted by one source, doubtful in another.

# Lepidosauria VI — file snakes, vipers, mud snakes, cobras and other elapoids (2026-12-24)

Done: atlas.yml run 29 (Wikipedia categories of `sources.yaml`) and run 31 (Psammodynastes, Alopecion and Renenutet, missed by the first), 20 clade entries
from the cited Wikipedia revisions and PBDB (data/raw/tree/clade_sources_2026-12-24_lepidosauria6.json), 212 genus drafts with summaries written by hand
from the harvested text and then searched for claims it does not support. Placement in docs/TREE_REVIEW.md.

Open:
- Most genera still lack size, holotype, material and biology. The images were looked at on a contact sheet (vases and engravings of Cerberus, the town of
  Cantoria, trees of Bofa in Tanzania, a book by Polemon, maps, old plates, jars and dissections taken out): check them in the triage page. Bofa, Cantoria and
  Cerberus are left without a picture, and Toxicocalamus with one.
- Clades marked DEF need a primary diagnosis: Caenophidia, Xenodermidae, Colubriformes, Pareidae, Homalopsidae, Elapoidea and most of its families, Hydrophiinae.
- Placement to check: Causus in Viperinae; Buhoma, Brachyophis, Poecilopholis and Montaspis; the Eocene and Cretaceous fossils directly in Caenophidia and
  Colubroides (Anomalophis, Russellophis, Krebsophis, Headonophis, Vectophis, Procerophis, Renenutet, Protagras).
- Validity (M1): Rhagerhis (kept in Malpolon); Polyodontognathus, Chitulia and Disteira (type species to check against Hydrophis); Protagras; Mehelya beside
  Gonionotophis and Limaformosa.
- Krebsophis: PBDB dates the Wadi Milk beds to the Campanian–Maastrichtian, the naming paper to the Cenomanian.

# Lepidosauria V — early snakes, blind snakes, pipe snakes, boas and pythons (2026-12-24)

Done: atlas.yml run 27 (Wikipedia categories of `sources.yaml`), 29 clade entries from the cited Wikipedia revisions and PBDB
(data/raw/tree/clade_sources_2026-12-23_lepidosauria5.json), 186 genus drafts with summaries written by hand from the harvested text or the PBDB record.
The four parviraptorids (Parviraptor, Diablophis, Eophis, Portugalophis) went into Lepidosauria I. Built on top of Lepidosauria IV, which must be merged first.

Open:
- Most genera still lack size, holotype, material and biology. The images were looked at on a contact sheet (soldiers and a town called Rena, buildings of the
  city of Morelia, Egyptian reliefs of Renenutet, engravings and collages taken out): check them in the triage page.
- Clades marked DEF need a primary diagnosis, above all Ophidia, Simoliophiidae, Alethinophidia, Amerophidia, Afrophidia and the superfamilies.
- Placement to check: the stem or crown position of Najash, Dinilysia, Simoliophiidae and Madtsoiidae; the fossils named from vertebrae (Tropidophiidae of
  Europe, the European "boines" Palaeopython, Paleryx and Bavarioboa, the many fossils directly in Alethinophidia).
- Validity (M1): Coniophis (nomen dubium in PBDB), Paleoboa, Trachyboa (nested in Tropidophis; COL sinks it), Cathetorhinus.
- Missing: Phosphoroboa (Georgalis, Rabi and Smith 2021) and Pouitella are named in the harvested articles but no source of the census lists them; Katrinus only
  in GBIF. Harvest them with `extra`.
- Next: Caenophidia, about 500 genera, in two volumes. Its genera are still in the tree outline, under Afrophidia. The census also found Brachyophis, Brygophis,
  Dromophis, Liophis, Lystrophis, Micrelaps, Psammodynastes, Pseustes and Xyelodontophis; Renenutet waits in not_written.yaml.

# Lepidosauria IV — monitors, beaded lizards, slow worms, alligator lizards and other anguimorphs (2026-12-24)

Done: atlas.yml run 26 (Wikipedia categories of `sources.yaml`) and run 28 (six names the first run missed), 17 clade entries from the cited Wikipedia
revisions and PBDB (data/raw/tree/clade_sources_2026-12-23_lepidosauria4.json), 117 genus drafts. Each summary was written by hand from the harvested text
or, for the genera without an article, from the PBDB record; the other fields come from the data. Placement in docs/TREE_REVIEW.md.

Open:
- Most genera still lack size, holotype, material and biology. The images were looked at on a contact sheet (plants of the namesake Abronia, maps, old
  engravings and photographs of other genera taken out): check them in the triage page.
- Clades marked DEF need a primary diagnosis: Anguimorpha, Paleoanguimorpha, Shinisauria, Varanoidea, Neoanguimorpha, Diploglossa, Anguioidea,
  Gerrhonotinae and Palaeovaranidae.
- Placement to check: the fossil monstersaurians (Estesia, Gobiderma, Primaderma, Paraderma…), the Cretaceous genera PBDB files in Necrosauridae and
  Platynota, Dorsetisauridae, Dalinghosaurus, and the Cretaceous Mongolian varanids.
- Celestus and its relatives follow Schools & Hedges (2021), as in the cited revisions; the Catalogue of Life still keeps the older, wide Celestus.
- Validity (M1): Eoglyptosaurus, Sullivania and Ophipseudopus have no species in PBDB; Coloptychon and Desertum are doubtful in GBIF.
- Range to correct: Peltosaurus (its Miocene bones are now a skink). PBDB also dates Varanus from the Eocene.
- New gecko for Lepidosauria II, found by the census: Bauerius (Catalogue of Life, Gekkonidae).
- Nordenosaurus is a small crocodilian: decide in Pseudosuchia.

# Lepidosauria III — skinks, girdled lizards, wall lizards, tegus and worm lizards (2026-12-22)

Done: genus list from the census of Lepidosauria, atlas.yml run 22 (448 names) and run 25 (genera only the second census showed), 35 clade entries from the
cited Wikipedia revisions and PBDB (data/raw/tree/clade_sources_2026-12-22_lepidosauria3.json), 440 genus drafts from the data alone, placed by the genus
lists of the cited revisions, else by PBDB family (docs/TREE_REVIEW.md). Built on top of Lepidosauria II, which must be merged first.

Open:
- Every genus is a thin draft (summary, size, holotype, material, biology pending). Images were chosen automatically and looked at once on a contact sheet
  (maps, drawings, coats of arms, restaurant dishes and other pictures of namesakes taken out): check them in the triage page.
- The skink subfamilies, Teiinae, Tupinambinae and the lacertid tribes are marked DEF: the harvested sources give their content but no
  defining features. Hedges 2014 (skinks) and Arnold et al. 2007 (lacertids) are cited but were not read: use them for the diagnoses.
- Left out for lack of defining features or of a source: the subfamilies of Gymnophthalmidae, Cordylidae, Gerrhosauridae and Xantusiidae, Contogeniidae,
  Eoxantidae, Slavoiidae, Oligodontosauridae, Polyodontobaenidae and Crythiosauridae.
- Placement to check: living skinks without a subfamily in the harvested sources (Neopalaia, Protoblepharus, Suppressascincus), fossils that PBDB files directly
  in Scincidae, Lacertidae or Scincoidea.
- Missing: Electroscincus (mid-Cretaceous amber of Myanmar), called the oldest skink by the cited Skink revision; no source of the census lists it. Harvest it with `extra`.
- Validity (M1): the shovel-snouted rhineurids revised by Hembree (2007), who sinks many names; Cernaycerta.

# Lepidosauria II — geckos, blind skinks, iguanas, agamas and chameleons (2026-12-22)

Done: genus list from the census of Lepidosauria, atlas.yml run 21 (394 names; Wikipedia categories of `sources.yaml`) and run 23 (genera only
the second census showed), 35 clade entries from the cited Wikipedia revisions and PBDB
(data/raw/tree/clade_sources_2026-12-22_lepidosauria2.json), 359 genus drafts from the data alone, placed by the genus lists and cladograms of
the cited revisions, else by PBDB family (docs/TREE_REVIEW.md). Sixteen fossils of the groups of Lepidosauria I were written into that volume.

Open:
- Every genus is a thin draft (summary, size, holotype, material, biology pending). Images were chosen automatically and looked at once on
  a contact sheet (maps, drawings, coins, mushrooms and other pictures of namesakes taken out): check them in the triage page.
- Clades marked DEF rest on content, range or definition: Pygopodoidea, Sphaerodactylidae, Iguanomorpha, Priscagamidae, Gobiguania, Agaminae, Amphibolurinae,
  Draconinae, Uromastycinae, Chamaeleoninae, Arretosauridae, Hoplocercidae, Leiosauridae and Polychrotidae need a primary diagnosis.
- Left out for lack of defining features: Gekkoninae, Uroplatinae, Lialisinae, Pygopodinae, Changjiangosauridae (its genera sit in Acrodonta).
- Placement to check: the fossils of PBDB's wide Iguanidae (Pleurodonta *incertae sedis*), Hoplocercidae in Mongolia, and the fossil lizards directly in
  Squamata (Araeosaurus, Oxia, Teilhardosaurus, Moqisaurus, Anqingosaurus, Cuencasaurus, Indrasaurus…).
- Validity (M1): Uquiasaurus (contested in 2023); Anisolepis (absent from the Catalogue of Life); Anolis is kept whole, not split into eight genera;
  Tinosaurus, a tooth-based genus with many species.
- Left for the volume of Anguimorpha (about 110 genera, listed by the census): Anguidae, Varanidae, Helodermatidae, Xenosauridae, Shinisauridae, Dorsetisauridae and kin.

# Synapsida: the genera left between volumes (2026-12-22)

Done: the coverage check of the whole clade (data/raw/coverage/synapsida/coverage_2026-12-22.md) found 8,092 of 8,169 valid genera with an
entry (99.1 %). atlas.yml run 18 (`data/raw/synapsida3`) collected the 77 missing names that are real genera and the ones that one volume had
parked in not_written.yaml for another. 90 were drafted from the data alone into the volumes that hold their clades (rule G2, as Aves IX), plus
Pediolagus (the Chacoan mara) and Paralonchothrix in Rodentia II; Mixodectidae is a new clade of the volume Euarchonta. Built on top of
Lepidosauria I.

Open:
- Every genus is a thin draft; sixteen have no age or authority in the harvested sources.
- Not written, on purpose: Arrhinolemur (a fish), Pleurodon (a bivalve in PBDB), Macropoda (a beetle), Nyala (vernacular), Strepsiceros,
  Diplostoma and Pseudostoma (old names of living genera), Gerbua, and the seven obsolete marsupial names already listed in not_written.yaml.
- The check ran without the Wikipedia categories, which are slow for so large a clade; genera known only from Wikipedia may still be missing.
- Placement to check: Arctostylopidae (12 genera in Eutheria), Quettacyonidae, Phenacolophidae, the Mammalia *incertae sedis* of Ameghino and Roth.
- Tikitherium may be a Neogene shrew; Tingamarra may not be a placental.

# Lepidosauria I — tuatara relatives, early squamates, mosasaurs (2026-12-22)

Done: a census-only run sized all of Lepidosauria (1,919 valid genera, 1,211 living; 1,907 in the full run), atlas.yml run 15 (PBDB
`Rhynchocephalia,Sphenodontia,Squamata`, since PBDB hangs Sphenodontia beside Rhynchocephalia; Wikipedia categories of
`sources.yaml`; only the genera of this volume collected) and run 17 (Garamaudo, Harranasaurus, Capelliniosuchus, Acrosaurus and
Ischnosaurus, missed by the first list), 29 clade entries from the cited Wikipedia revisions and PBDB
(data/raw/tree/clade_sources_2026-12-22_lepidosauria1.json), 224 genus drafts from the data alone, placed by the genus lists and
cladograms of the cited revisions, else by PBDB (docs/TREE_REVIEW.md). Eifelosaurus and Elachistosuchus, which PBDB files under
Rhynchocephalia, are archosauromorphs in the cited revisions and were written into that volume. Built on top of Rodentia V.

Open:
- Every genus is a thin draft (summary, size, holotype, material, biology pending). Images were chosen automatically and looked at
  once on a contact sheet (maps, charts, an engraving and a museum model taken out): review the life restorations in the triage page.
- Placement to check: about forty early squamates sit directly in Squamata (ardeosaurids, Eichstaettisaurus, Yabeinosaurus,
  Huehuecuetzpalli…); Megachirella and Bharatagama in Lepidosauria; Cryptovaranoides (squamate or archosauromorph); Tetrapodophis
  (snake or dolichosaurid); Colobops; Scharschengia (too old for its PBDB family).
- Clades left out: Clevosauridae and Aigialosauridae (contents unstable), Russellosaurina, Opisthodontia, Gilmoreteiidae, Ardeosauridae
  and Gekkonomorpha (no defining features in the harvested sources, or disputed).
- Validity (M1): Acrosaurus (perhaps Pleurosaurus), Ischnosaurus, Glevosaurus (perhaps Clevosaurus), Kaikaifilusaurus and Priosphenodon, Leiodon,
  Polygonodon and Compressidens (old mosasaur names), Hainosaurus (perhaps Tylosaurus), Capelliniosuchus.
- Leiodon: the English Wikipedia article is about a pufferfish and was not used.
- Next volumes of Lepidosauria, still to be sized one by one: snakes (their fossils and many living genera already stand in the outline
  node Ophidia), Iguania, Gekkota, Scincoidea, Lacertoidea with amphisbaenians, Anguimorpha. Seventeen fossil lizards collected here
  wait for them in not_written.yaml ("other volume").

# Rodentia V — Muridae: Old World rats and mice, gerbils, spiny mice, crested rat (2026-12-22)

Done: a census-only run (215 valid genera), atlas.yml run 13 (PBDB, GBIF and COL `Muridae`, Wikipedia categories of `sources.yaml`;
it also released Desmodillus, Protatera and Lophiomys, parked by Rodentia IV) and run 16 (Chingawaemys, Montemys, Serengetimys,
Baletemys, Hooijeromys and Saharamys, which only the cited revisions list), 12 clade entries from the cited Wikipedia revisions
and PBDB (data/raw/tree/clade_sources_2026-12-22_rodentia5.json), 212 genus drafts from the data alone, placed by the tribe lists of
the cited revisions, else by PBDB subfamily (docs/TREE_REVIEW.md). Six fossil genera that PBDB files under Muridae are spalacids and
were written into Rodentia III (Debruijnia, Pliospalax, Vetusspalax, Ayakozomys, Eumysodon, Tachyoryctoides). Every rodent family of
the census now has its volume.

Open:
- Every genus is a thin draft (summary, size, holotype, material, biology pending). Images were chosen automatically and looked at
  once on a contact sheet (maps, drawings, a karyotype and pictures of other animals taken out): check them in the triage page.
- Clades left out for lack of defining features in the harvested sources: Millardini (Cremnomys, Diomys, Madromys, Millardia,
  Pithecheir, Pithecheirops sit in Murinae) and the gerbil tribes. The tribe diagnoses of Denys et al. 2017 and Lecompte et al. 2008
  are cited but were not read: use them to rewrite the diagnoses of the murine tribes.
- Placement to check: 14 fossil genera that PBDB lists directly in Muridae (Castillomys, Occitanomys, Paraethomys, Mikrotia…), most
  of them probably murines; the myocricetodontines Boltimys, Dakkamys and Mellalomys, while Myocricetodon itself sits in Cricetidae
  (Rodentia IV): decide on one place; Afrocricetodon; Karnimata and Progonomys; Tachyoryctoidinae in Spalacidae.
- Validity (M1): Myotomys (now in Otomys according to the cited Murinae revision); Mastacomys and Pseudomys; Typomys (a genus in the cited
  revision, a synonym of Hybomys in GBIF) was not collected.
- Coryphomys, Malpaisomys, Milimonggamys and Spelaeomys are extinct in the cited revision but living in the Catalogue of Life:
  written as extinct in the Holocene, dates pending.
- Hansdebruijnia, Yunomys and Protatera rest on GBIF, Hooijeromys and Saharamys on a list in a cited revision: find the original papers.
- Only in GBIF, not collected: Hattomys, Pseudoberylmys, Brachymelis (and Paramicrotoscoptes, an arvicoline relative).

# Rodentia IV — Cricetidae: voles, lemmings, hamsters, New World rats and mice (2026-12-21)

Done: a census-only run (324 valid genera) and atlas.yml runs 11–12 (PBDB, GBIF and COL `Cricetidae`, Wikipedia categories of
`sources.yaml`; run 12 added ten genera that the cited revisions list, such as Nothocricetulus, Mictomicrotus and Democricetodon),
22 clade entries from the cited Wikipedia revisions and PBDB (data/raw/tree/clade_sources_2026-12-21_rodentia4.json), 333 genus
drafts (149 living) from the data alone, placed by the genus lists of the cited revisions, else by PBDB subfamily or tribe
(docs/TREE_REVIEW.md). Kanisamys (PBDB: Cricetidae) was written into Rodentia III. Built on top of Rodentia III: Cricetidae hangs
from its clade Eumuroida, so Rodentia III must be merged first. Images, silhouettes and palaeo-positions come from
media-fetch.yml; GBIF distribution from the harvest and gbif.yml.

Open:
- Every genus is a thin draft (summary, size, holotype, material, biology pending); images were chosen automatically (maps, old
  engravings and pictures named after other genera taken out) and are unreviewed: check them in the triage page.
- About 110 fossil genera sit directly in Cricetidae, with the PBDB subfamily in their placement note: Cricetodontinae,
  Eucricetodontinae, Pseudocricetodontinae, Paracricetodontinae, Pappocricetodontinae, Cricetopinae, Democricetodontinae,
  Eumyarioninae, Melissiodontinae and Baranomyinae need a primary diagnosis before they become clades. The same holds for the tribes
  Neotomini, Reithrodontomyini, Pliomyini, Prometheomyini and Wiedomyini.
- Myodes: the cited revision replaces it by Clethrionomys and Craseomys, PBDB and COL keep it. It went to excluded.yaml, so the fossil
  occurrences PBDB files under Myodes are not in Clethrionomys yet.
- Democricetodon is kept as valid, against PBDB, which sinks it into Copemys: the cited revision names a subfamily after it.
- Validity (M1): Mirabella / Mirrabella; Allocricetus and Cricetinus (synonyms of Cricetulus in GBIF); Pliopotamys and Neondatra (of
  Ondatra); Lagurodon and Prolagurus (of Lagurus); Daptomys (of Neusticomys in PBDB and GBIF, a genus in the cited revision);
  Ogmodontomys (PBDB lists one species under it, probably not the type).
- Placement to check: 70 genera *incertae sedis*; Prospalax, Pterospalax and Allospalax may be anomalomyids (Muroidea) rather than
  cricetids; Paralomys, Antillomys and Tretomys have no tribe in the harvested sources.
- Antillomys, Pennatomys and Rhinocerodon rest on GBIF (Pennatomys also on the cited Oryzomyini revision): cite the original papers.
- Vallaris: the English Wikipedia article is about a plant and was not used.
- Not written (Muridae, next rodent volume): Desmodillus, Protatera, Lophiomys.

# Rodentia III — early rodents, jerboas, birch mice, mole-rats and nesomyids (2026-12-21)

Done: three census-only runs sized what was left of the rodents (stem rodents and small myomorph families 243 valid genera,
Cricetidae 324, Muridae 215); atlas.yml runs 11–13 (PBDB `Rodentia` minus Muridae, Cricetidae and the clades of Rodentia I and II;
GBIF and COL through the families; Wikipedia categories of `sources.yaml`; run 13 added Saccostomus, Spalax and Steatomys, which
PBDB files under Muridae), 26 clade entries from the cited Wikipedia revisions and PBDB
(data/raw/tree/clade_sources_2026-12-21_rodentia3.json), 224 genus drafts (48 living) from the data alone, placed by the cited
revisions, else by PBDB family (docs/TREE_REVIEW.md). Seven of them rest only on a list in a cited revision (Breviforamen,
Yakamys, Namaparamys, Dekamyarion, Siberosiphneus, Episiphneus, Pliosiphneus). The same census found 30 genera that belong to clades of
the published volumes: 12 were written into Rodentia I (entoptychids, zegdoumyids, Nonanomalurus, Plioselevinia) and 18 into
Rodentia II (African thryonomyoids, Dolosimus, Zorania, three Echinomyidae). Images, silhouettes and palaeo-positions come from
media-fetch.yml; GBIF distribution from the harvest.

Open:
- Every genus is a thin draft (summary, size, holotype, material, biology pending); images were chosen automatically (maps, old
  engravings and pictures named after other genera taken out) and are unreviewed: check them in the triage page.
- Clades left out for lack of defining features in the cited sources: the jerboa subfamilies (Allactaginae, Cardiocraniinae,
  Dipodinae, Euchoreutinae), Theridomyidae and Pseudosciuridae, Sciuravidae, Zelomyidae, Anomalomyidae, Simimyidae,
  Pipestoneomyidae, Protoptychidae, Laredomyidae, Zegdoumyidae. Add them once a primary diagnosis is read.
- Placement to check: 54 genera *incertae sedis*; Masillamys, Hartenbergeromys, Pantrogna and Sparnacomys (ischyromyids or
  theridomorphs); Bohlinosminthus, Litodonomys, Onjosminthus, Omoiosicista and Sinodonomys (which dipodoid family); Dakhlamys and
  the other zegdoumyids (anomalure relatives).
- Validity (M1): Taeniodus and Toeniodus look like one name; Schaubeumys, Shamosminthus and Gobiosminthus are synonyms of
  Plesiosminthus in GBIF; Paralactaga and Proalactaga of Allactaga; Brachyrhizomys of Rhizomys; Episiphneus of Myospalax.
- Adelomys and Mysops rest on GBIF (Mysops also on the cited Cylindrodontidae list): find the original descriptions.
- Not written: Orientallactaga (subgenus of Allactaga). Conilurus and Pseudomys, listed by PBDB without a family, are Australian
  murids and wait for the Muridae volume; Hesperomys, Bothriomys and Tretomys are handled in Rodentia IV.
- Next rodent volume: **Muridae** (215 valid genera, 167 living), already sized on the branch data/rodentia5.

# Rodentia II — gundis, porcupines, mole-rats, cavies, chinchillas and spiny rats (2026-12-21)

Done: atlas.yml runs 2–3 (census PBDB `Hystricomorpha,Hystricognathi,Ctenodactyloidea,Ctenodactylidae,Diatomyidae,
Chapattimyidae,Yuomyidae,Tamquammyidae,Tsaganomyidae,Cocomyidae`, GBIF and COL through the families; run 2 ran without the
Wikipedia categories of `sources.yaml`, which were then added, and run 3 collected the ten genera the sizing census had found
through Wikipedia and COL but the full run missed), 33 clade entries from the cited Wikipedia revisions and PBDB
(data/raw/tree/clade_sources_2026-12-21_rodentia2.json), 420 genus drafts from the data alone (73 living), placed by PBDB family
and the cited revisions (docs/TREE_REVIEW.md), PBDB junior synonyms and four living names that GBIF treats as synonyms
(Agouti, Viscaccia, Coelogenus, Spygurus) to excluded.yaml. Built on top of Rodentia I: Hystricomorpha hangs from its volume
clade Rodentia, so Rodentia I must be merged first. Images, silhouettes and palaeo-positions come from media-fetch.yml; GBIF
distribution of the living genera from gbif.yml.

Open:
- Every genus is a thin draft (summary, size, holotype, material, biology pending).
- Images were chosen automatically by draft_genera.py fill and are unreviewed: check them in the triage page.
- Boromys: rewritten by hand as the Cuban spiny rat (PBDB merges it with the Eocene ctenodactyloid now called Euboromys); its
  original description is still to cite.
- Validity (M1): Acritophiomys is a Wikipedia genus that PBDB sinks into Phiomys (kept); Thrinacodus, Isostylomys, Carlesia,
  Diaphoromys, Protomegamys, Rusconia and Pseudoplataeomys are valid in PBDB but synonyms in GBIF (kept, conflict in their notes).
- Placement to check: 19 genera *incertae sedis* (Elmerimys, Phiocricetomys and Qatranimys without a family; Protophiomys;
  Gaudeamus; the stem erethizontoids; Distylomyidae, Gobiomyidae and Zetamyidae genera; Atalayamys; Pseudoneoreomys); the arboreal
  spiny rats of tribe Echimyini not named in the cited Echimyinae revision sit directly in Echimyidae; Zazamys (PBDB
  Isolobodontinae) in Echimyidae, not in the hutia list.
- Doubtful, not collected: Dolosimus (diatomyid, 2010), Paralonchothrix (echimyid, 2021), Talahphiomys (phiomyid, 2010), Lomomys,
  Hydrochoeris, Coendow; Pediolagus (Chacoan mara, resurrected in 2020) was not collected either and should be added.
- Not written: Acouchi and Paca (Wikipedia titles of Myoprocta and Cuniculus), Guiara (no source), Zetamys (Rodentia I).

# Rodentia I — squirrels, dormice, beavers, pocket gophers and anomalures (2026-12-21)

Done: census-only runs sized the rodent suborders (Sciuromorpha 214 valid genera, Castorimorpha + Anomaluromorpha about 170,
Hystricomorpha 372); atlas.yml runs 2–4 (census PBDB `Sciuromorpha,…,Castorimorpha,Geomyoidea,Eomyidae,Anomaluromorpha`, GBIF
and COL through the families, Wikipedia categories of `sources.yaml`; run 3 added eight genera that only GBIF accepts but the
cited revisions list — Diplolophus, Floresomys, Jimomys, Texomys, Kabirmys, Moissenetia, Simplomys, Zetamys; run 4 added
Geosciurus, an outline genus listed in the cited Xerinae revision), 29 clade entries from the cited Wikipedia revisions and
PBDB (data/raw/tree/clade_sources_2026-12-21_rodentia1.json), 388 genus drafts from the data alone (90 living), placed by PBDB
tribe or family and the cited revisions (docs/TREE_REVIEW.md), PBDB junior synonyms and Liomys (absorbed into Heteromys) to
excluded.yaml. Rodentia is now a volume clade: Myomorpha, Hystricomorpha and Ischyromyidae hang from it. Range maps and
pictures named after other genera were taken out of the automatic image choice. Images, silhouettes and palaeo-positions come
from media-fetch.yml; GBIF distribution of the living genera from gbif.yml.

Open:
- Every genus is a thin draft (summary, size, holotype, material, biology pending).
- Images were chosen automatically by draft_genera.py fill and are unreviewed: check them in the triage page (old engravings
  and lithographs were kept as `photo` by the automatic choice and need re-typing or removal).
- Validity (M1): Citellus, Sciuropterus, Glirurus and Uintaparamys are valid in PBDB but synonyms in GBIF (Spermophilus,
  Pteromys, Glirulus, Tapomys); kept, with the conflict in their notes. The eight GBIF-only genera above rest on a GBIF record
  and a list in a Wikipedia revision: check their original descriptions.
- Placement to check: fossil squirrels without subfamily sit directly in Sciuridae (Eopetes and Junggarisciurus are called
  "sciurine" by Wikipedia); PBDB's Glirinae and Dryomyinae fossils sit directly in Gliridae; Mojavemys and Phelosaccomys
  (Mojavemyinae) in Geomyoidea *incertae sedis*; Rhizospalax (Rhizospalacidae) directly in Castorimorpha.
- Doubtful, not collected: Entoptychus, Gregorymys, Ziamys, Lignimus, Tenudomys (entoptychine pocket gophers, GBIF only; the
  Castorimorpha revision lists a family Entoptychidae), Mattimys, Sabara, Notosciurus, Daimonelix, Alezichnos,
  Drenwmys, Glaucomas, Penognathus.
- Left for later rodent volumes: the ischyromyids and other stem rodents (Asiomys, Lophiparamys in not_written.yaml), Myomorpha.

# Glires I — lagomorphs, eurymylids, mimotonids and anagaloids (2026-12-21)

Done: atlas.yml runs 1–4 (census PBDB `Lagomorpha,Mimotonidae,Eurymylidae,Anagalidae,Pseudictopidae`, COL Lagomorpha,
Wikipedia categories of `sources.yaml`; run 2 replaced the automatic categories, run 3 added the anagaloids and dropped the
category Glires, which brought in rodents, parasites and viruses; run 4 added Decipomys, Eomylus, Hanomys and Kazygurtia,
listed as eurymylids by the cited Eurymylidae revision but found by the census only in GBIF), 8 clade entries from the cited
Wikipedia revisions and PBDB (data/raw/tree/clade_sources_2026-12-21_glires1.json), 122 genus drafts from the data alone
(12 living), PBDB junior synonyms to excluded.yaml. Rodentia (tree outline) now hangs from the volume clade Simplicidentata.
Images, silhouettes and palaeo-positions come from media-fetch.yml; GBIF distribution of the living genera from gbif.yml.

Open:
- Every genus is a thin draft (summary, size, holotype, material, biology pending).
- Images were chosen automatically by draft_genera.py fill and are unreviewed: check them in the triage page.
- Families not used as clades: Palaeolagidae (PBDB puts palaeolagines in Leporidae), Prolagidae (kept in Ochotonidae, as most
  taxonomists do), Strenulagidae, Mimolagidae, Anagalidae and Pseudictopidae (no defining features in the cited revisions),
  "Rhombomylidae".
- Placement to check: Anagaloidea beside Glires in Euarchontoglires (inside or outside Glires?); the five mimolagids (Amar,
  Anatolimys, Gomphos, Mimolagus, Mina) in Glires incertae sedis (Amar is a eurymylid in the cited Eurymylidae revision);
  eight lagomorphs without a PBDB family and Aktashmys (Strenulagidae) in Lagomorpha incertae sedis.
- Names: Mina is reported preoccupied (replacement name Chowa, 2026): check and rename. Cuniculus was kept out of excluded.yaml
  although PBDB lists a lagomorph Cuniculus as a synonym of Oryctolagus: the name belongs to the pacas (a valid rodent genus).
  Coelogenys (Illiger's name for the pacas, misfiled by PBDB under Leporidae) went to not_written.yaml for the rodent volumes;
  Hare, Pika and Lagovirus (Wikipedia titles, not genera) too.
- Doubtful, not collected: Asiaparamys (GBIF only, not in the cited Eurymylidae list), Erenlagus.
- Living genera: Wikipedia articles under vernacular titles (rabbits, hares, pikas) were not used as genus sources; add them by
  hand.

# Placentalia I — mesonychians, periptychids, dinoceratans and other archaic ungulates (2026-12-21)

Done: atlas.yml runs 1–3 (census PBDB `Arctocyonidae,Mesonychia,Triisodontidae,Periptychidae,Hyopsodontidae,Mioclaenidae,
Apheliscidae,Louisinidae,Pleuraspidotheriidae,Dinocerata`, GBIF through the mesonychian and dinoceratan families, Wikipedia
categories of `sources.yaml`; run 2 released the 44 genera that Afrotheria, Perissodactyla, Mammalia I and Euarchonta had
parked in not_written.yaml for a later placental volume; run 3 moved the anagaloids to Glires I), 6 clade entries from the cited
Wikipedia revisions and PBDB (data/raw/tree/clade_sources_2026-12-21_placentalia1.json), 135 genus drafts from the data alone,
42 PBDB junior synonyms to excluded.yaml. All genera are extinct. Images, silhouettes and palaeo-positions come from
media-fetch.yml.

Open:
- Every genus is a thin draft (summary, size, holotype, material, biology pending).
- Images were chosen automatically by draft_genera.py fill and are unreviewed: check them in the triage page (an 1886
  restoration of Uintatherium was already removed, §4.4).
- Families not used as clades (cited revisions: polyphyletic, paraphyletic or possibly a wastebasket): Arctocyonidae,
  Triisodontidae, Hyopsodontidae (with "Mioclaenidae"), Apheliscidae, Louisinidae, Pleuraspidotheriidae, "Prodinoceratidae".
  Their 82 genera sit in Eutheria incertae sedis, with the PBDB family in the placement note. The volume attaches to Eutheria
  because the cited studies disagree on whether these lineages are placentals near the ungulates (Pan-Euungulata,
  Laurasiatheria) or outside the crown; revisit with a recent phylogeny (Halliday et al. 2017; Solé et al. 2023).
- Apheliscids and louisinids: PBDB puts them in Macroscelidea; the cited Hyopsodontidae revision keeps them with the
  "condylarths". Decide with a recent analysis.
- Validity (M1): Hyaenodictis (PBDB and GBIF synonym of Dissacus; revived by Solé et al. 2023); Anisonchanus, Carsioptychus,
  Mondegodon and Shimenotherium come from Wikipedia only. Prothryptacodon (GBIF only) not collected.
- Placement to check: Yuodon (PBDB Hyopsodontidae; listed with a query among the anagalids by Wikipedia); Probathyopsis
  (Prodinoceratidae or Uintatheriidae); Shimenotherium and Wyolestes (mesonychians without family); Mondegodon
  (intermediate between triisodontids and mesonychians).
- Left out: the mixodectids (Mixodectes in the tree outline, Dracontolestes in not_written.yaml) are euarchontans in the cited
  Mixodectidae revision and wait for a merge into the Euarchonta volume. Tingamarra stays in not_written.yaml.

# Euarchonta — primates, plesiadapiforms, colugos and treeshrews (2026-12-18)

Done: atlas.yml runs 1–4 (census PBDB `Primates,Plesiadapiformes,Dermoptera,Scandentia`, COL Primates, Dermoptera and Scandentia,
Wikipedia; run 3 added Teilhardina, blocked by a perissodactyl homonym in perissodactyla/excluded.yaml that was removed, and
Nakalipithecus, Junzi and Sawecolobus, which the census had only from GBIF; run 4 added Xanthonycticebus and Cebupithecia, outline
genera the census missed), 57 clade entries from the cited Wikipedia revisions and PBDB
(data/raw/tree/clade_sources_2026-12-18_euarchonta.json), 471 genus drafts from the data alone, placed by PBDB family and the
cited revisions (docs/TREE_REVIEW.md), PBDB junior synonyms and four Wikipedia-only obsolete names (Sinanthropus, Pithecanthropus,
Anthropopithecus, Urogale) to excluded.yaml. 17 harvested names that are not primate genera (vernacular article titles such as
Ape, Douc, Tamarin; the parasites Allobosca, Oesophagostomum, Pedicinus, Entopolypoides; the mixodectid Dracontolestes) went to
not_written.yaml. Images, silhouettes and palaeo-positions come from media-fetch.yml; GBIF distribution of the living genera
from gbif.yml.

Open:
- Every genus is a thin draft (summary, size, holotype, material, biology pending).
- Living genera whose Wikipedia article has a vernacular title (Howler monkey, Sifaka, Baboon…) were harvested without a
  Wikipedia source: add those revisions by hand.
- Validity (M1): Jacchus (PBDB valid living callitrichine, not in COL or Wikipedia); Praeanthropus, Simonsius and Anomalopithecus
  (PBDB valid; Wikipedia redirects them to Australopithecus, Parapithecus and the striped hyena); Cebupithecia (PBDB form-taxon
  flag); Pseudopotto.
- Placement to check: the Miocene hominids in Hominidae incertae sedis (dryopithecines, Danuvius, Lufengpithecus, Oreopithecus,
  Pierolapithecus, Buronius, Nakalipithecus); adapiforms without family; Azibiidae and Ekgmowechashalidae; Archicebus;
  Homunculidae; Krishnapithecus.
- Left in other volumes by the triage: Mabokopithecus and Microsus (Artiodactyla), Sivatupaia (Eulipotyphla); check each.
- Mixodectes (outline, Euarchontoglires) and Dracontolestes wait for a volume with the mixodectids.

# Ferae II — pangolins and palaeanodonts, hyaenodonts, oxyaenids, pantolestids and paroxyclaenids (2026-12-18)

Done: atlas.yml runs 1–4 (census PBDB `Pholidota,Palaeanodonta,Hyaenodonta,Oxyaenidae,Pantolesta,Pantolestidae`, COL Pholidota,
Wikipedia; run 2 merged the 24 pantolestids that the Eulipotyphla volume had parked in not_written.yaml; run 3 failed on a
rebase conflict and run 4 merged the paroxyclaenids), 19 clade entries from the cited Wikipedia revisions and PBDB
(data/raw/tree/clade_sources_2026-12-18_ferae2.json, …_ferae2b.json), 166 genus drafts from the data alone, placed by PBDB family
and the cited revisions (docs/TREE_REVIEW.md), 28 PBDB junior synonyms to excluded.yaml. Three living genera (Manis, Phataginus,
Smutsia). Images, silhouettes and palaeo-positions come from media-fetch.yml; GBIF distribution of the living genera from gbif.yml.

Open:
- Every genus is a thin draft (summary, size, holotype, material, biology pending).
- Validity (M1): English Wikipedia redirects Leptomanis to Necromanis, Neohyaenodon to Hyaenodon and Proviverroides to Sinopa
  without discussing them; PBDB treats all three as valid. Protopsalis is a GBIF synonym of Patriofelis.
- Placement to check: the 31 hyaenodonts in Hyaenodonta incertae sedis (PBDB "Hyaenodontidae" without subfamily, Afro-Arabian
  koholiines and indohyaenodontines, Hyainailouroidea without family, the revision's list of uncertain genera); Bastetodon and
  Sekhmetops (Wikipedia only; Jebel Qatrani hyaenodonts, likely hyainailourids); Eurotamandua and Euromanis.
- Pentacodontids: Pentacodon is written here (Pantolesta), but Amaramnis, Aphronorus and Bisonalveus stay in Eutheria I;
  decide whether to move them into Pantolesta. Welcommoides (Paroxyclaenidae revision) was not found by the census.
- Coriphagus (Pantolestidae, only GBIF) not collected.
- Living pangolins: Wikipedia articles under vernacular titles were not used as genus sources; add them by hand.

# Perissodactyla — horses, rhinoceroses, tapirs, brontotheres, chalicotheres and stem relatives (2026-12-13)

Done: atlas.yml runs 1–2 (census PBDB `Perissodactyla,Phenacodontidae,Anthracobunidae,Desmostylia,Didolodontidae`, COL
Perissodactyla, Wikipedia; run 2 merged the vernacular Wikipedia categories of `sources.yaml` and the genera the triage had
rejected: Merychippus, PBDB form-taxon flag; Palaeosyops, PBDB synonym with no senior name; Kalimantsia, Hesperotherium and
Nesorhinus, GBIF only), 17 clade entries from the cited Wikipedia revisions and PBDB
(data/raw/tree/clade_sources_2026-12-13_perissodactyla.json), 405 genus drafts from the data alone, placed by PBDB family and
the cited revisions (docs/TREE_REVIEW.md), 117 PBDB junior synonyms to excluded.yaml. The seven desmostylians and Phenacolophus
that Afrotheria had parked in not_written.yaml are written here; 23 names run 2 brought in through the Wikipedia
"Condylarths" and rhinoceros categories went to not_written.yaml (arctocyonids, periptychids, pleuraspidotheriids, Hyopsodus,
Molinodus, Tingamarra; Victorlemoinea for the SANU volume; the botfly Gyrostigma; Asinus, Dolichohippus and Tapir, which are
not genera). Images, silhouettes and palaeo-positions come from media-fetch.yml; GBIF distribution of the living genera from
gbif.yml.

Open:
- Every genus is a thin draft (summary, size, holotype, material, biology pending).
- Families not used as clades (paraphyletic, of unsettled place, or without defining features in the cited revisions):
  Hyracodontidae, Eggysodontidae, Hyrachyidae (in Rhinocerotoidea); Helaletidae, Lophialetidae, Deperetellidae (in Tapiroidea);
  Lophiodontidae (in Ancylopoda); Eomoropidae (in Chalicotherioidea); 'Pachynolophinae' (in Equoidea); Isectolophidae and
  Indolophidae (Perissodactyla incertae sedis); Desmostylidae and Paleoparadoxiidae (Behemotops changes family between
  classifications); Didolodontidae and Cambaytheriidae (Panperissodactyla incertae sedis). Hippomorpha, Tapiromorpha and
  Ceratomorpha are not used either.
- Placement to check: Phenacodontidae, Anthracobunidae and Desmostylia attached to Panperissodactyla beside the order (stem
  perissodactyls in some analyses; desmostylians equally close to paenungulates in another); the 28 genera in Perissodactyla
  incertae sedis (PBDB Perissodactyla, Ceratomorpha, Tapiromorpha or Lophodontomorpha without a family); Meninatherium
  (Wikipedia: rhinocerotid; PBDB: Hyracodontidae); Tongxinotherium and Megacanodon (Wikipedia only).
- Validity (M1): Haringtonhippus and Acrocodia are PBDB synonyms (of Equus and Tapirus) kept as Wikipedia-recognised genera;
  their PBDB ages were those of the senior genus and are not used. Eridanosaurus rests on one rhinoceros vertebra. Paraceratherium,
  Epiaceratherium (and Ankylorhiza in Cetacea) came flagged as living from the harvest: corrected to extinct.
- Brontotherium and Brontops are PBDB synonyms of Megacerops (excluded.yaml); Brontotheriidae therefore holds no genus of its
  own name (T2 warning).
- Paraelasmotherium, a genus node of the tree outline, was a misspelling of Parelasmotherium (which has an entry): node
  removed 2026-12-15. Eozara (outline) was a misspelling of Eoazara and Palaeoparadoxia of Paleoparadoxia.
- Hyopsodus stays in the tree outline under Panperissodactyla, with the arctocyonids and periptychids, for a later placental
  volume.

# South American native ungulates — notoungulates, litopterns, astrapotheres, pyrotheres, xenungulates (2026-12-13)

Done: atlas.yml runs 1–2 (census PBDB `Notoungulata,Litopterna,Astrapotheria,Pyrotheria,Xenungulata`, Wikipedia; the 273 names
Afrotheria had parked in not_written.yaml released; run 2 added Diadiaphorus and Miocochilius), 13 clade entries from the cited
Wikipedia revisions and PBDB (data/raw/tree/clade_sources_2026-12-13_sanu.json), 360 genus drafts from the data alone, placed by
PBDB family and by the cited revisions (docs/TREE_REVIEW.md), 99 PBDB junior synonyms to excluded.yaml. Images, silhouettes and
palaeo-positions come from media-fetch.yml. All genera are extinct.

Open:
- Every genus is a thin draft (summary, size, holotype, material, biology pending).
- Families without clade entries (no defining features in the cited revisions, or paraphyletic): Leontiniidae, Homalodotheriidae,
  Isotemnidae, Notohippidae (in Toxodontia); Interatheriidae, Archaeohyracidae, Archaeopithecidae, Campanorcidae,
  Oldfieldthomasiidae (in Typotheria); Henricosborniidae, Notostylopidae (in Notoungulata); Protolipternidae, Notonychopidae,
  Sparnotheriodontidae (in Litopterna); Astrapotheriidae, Trigonostylopidae, Eoastrapostylopidae (in Astrapotheria);
  Pyrotheriidae, Carodniidae. Leontiniidae, Homalodotheriidae and Interatheriidae are monophyletic (Billet 2011): add them with
  diagnoses from the literature.
- Placement to check: genera in PBDB families the cited revisions do not describe (Haplodontheriidae, Notopithecidae,
  Protypotheriidae, Xotodontidae, Mesorhinidae, Perutheriidae) and genera without a family, in Notoungulata or Litopterna
  incertae sedis unless their own revision names the group.
- Validity (M1): Diadiaphorus (PBDB synonym of Proterotherium; valid per its revisions); Miocochilius (PBDB flags it as a form
  taxon). Hulatherium, an outline genus with no source found, parked in not_written.yaml.
- Didolodus (Didolodontidae, a South American "condylarth") stays in the tree outline under Panperissodactyla.

# Cetacea — whales, dolphins and porpoises (2026-12-13)

Done: atlas.yml runs 1–2 (census PBDB `Cetacea`, COL Cetacea, Wikipedia; run 2 merged the vernacular Wikipedia categories of
`sources.yaml`, adding Acrodelphis, Aethalodelphis, Flandriacetus, Mesocetus, Parasqualodon and Plesiocetus), 21 clade entries
from the cited Wikipedia revisions and PBDB (data/raw/tree/clade_sources_2026-12-13_cetacea.json), 456 genus drafts from the
data alone (44 living), placed by PBDB family and the cited revisions (docs/TREE_REVIEW.md), 141 PBDB junior synonyms to
excluded.yaml. Images, silhouettes and palaeo-positions come from media-fetch.yml; GBIF distribution of the living genera from
gbif.yml.

Open:
- Every genus is a thin draft (summary, size, holotype, material, biology pending).
- Not used as clades: the archaeocetes, Protocetidae, Basilosauridae (paraphyletic: their genera sit directly in Cetacea);
  Neoceti, Pelagiceti, Chaeomysticeti, Balaenopteroidea, Delphinida, Delphinoidea, Inioidea, Platanistoidea (no separate
  description in the cited revisions, or not needed to place genera); Aetiocetidae (monophyly uncertain), Eschrichtiidae (nested
  in Balaenopteridae by some studies), Kentriodontidae (paraphyletic in some analyses), Squalodontidae (monophyly uncertain),
  Physeteridae (described only inside Physeteroidea), Eurhinodelphinidae, Pontoporiidae, Lipotidae, Allodelphinidae,
  Waipatiidae and the small families of single genera: their genera sit in the nearest clade (Mysticeti, Odontoceti,
  Physeteroidea).
- Placement to check: 102 genera incertae sedis (PBDB places them in a superfamily or suborder without a family); Mesocetus
  (PBDB: Physeteridae; Wikipedia: a baleen whale near the tranatocetids, followed); Kekenodontidae (late archaeocete-grade,
  Cetacea incertae sedis).
- Aethalodelphis (2025, for the Pacific white-sided and dusky dolphins): species and authorities pending; Lagenorhynchus still
  lists L. obscurus from PBDB and COL, and Sagmatias (PBDB) overlaps the same species: settle the three genera together (M3).
- Ankylorhiza came flagged as living from the harvest: corrected to extinct. Epiodon (PBDB valid, GBIF synonym of Ziphius) and
  Parasqualodon (possibly a nomen dubium per its Wikipedia revision) to check for validity (M1).
- Several Holocene seafloor finds of beaked whales (Khoikhoicetus, Izikoziphius, Xhosacetus, Africanacetus, Pterocetus) carry PBDB
  ages that end at 0: check their real stratigraphic ages.
- Raoellidae (Indohyus, Khirtharia) moved out of Cetacea to Whippomorpha in the tree outline; it waits for the Artiodactyla volumes.

# Xenarthra — armadillos, glyptodonts, pampatheres, anteaters and sloths (2026-12-13)

Done: atlas.yml runs 1–3 (census PBDB `Xenarthra`, COL Cingulata and Pilosa, Wikipedia; 311 valid genera, 15 living), 25 clade
entries from the cited Wikipedia revisions and PBDB (data/raw/tree/clade_sources_2026-12-13_xenarthra.json), 311 genus drafts from
the data alone, placed by PBDB family and by the cited revisions (docs/TREE_REVIEW.md), 54 PBDB junior synonyms to excluded.yaml.
Images, silhouettes and palaeo-positions come from media-fetch.yml; GBIF distribution of the living genera from gbif.yml.

Open:
- Every genus is a thin draft (summary, size, holotype, material, biology pending).
- Entelops (PBDB order Bruta, an old grouping of xenarthrans and pangolins) was released for a merge run (run 3), but the run found
  no PBDB record under the xenarthran bases: it stays parked in not_written.yaml. Stenotephanos is a notoungulate (South American
  ungulates volume), not a xenarthran.
- Placement to check: the 25 genera PBDB lists only as Dasypodidae in its old wide sense, Pachyarmatheriidae and Palaeopeltidae
  (Cingulata incertae sedis); Ortotheridae, Rathymotheriidae and PBDB "Phyllophaga" (Folivora incertae sedis); Megatherioidea
  without family; Asiabradypus (Ernanodontidae, linked to pangolins by some studies); Adiastaltus, Anathitus, Argyromanis,
  Orthoarthrus and Nabondasypus (Xenarthra incertae sedis); the Miocene South American genera PBDB keeps in Megalonychidae.
- Caribbean sloths placed in Megalocnidae from their Antillean occurrences or revisions (PBDB keeps them in Megalonychidae): check
  Imagocnus and Mesocnus.
- Pampatheriidae kept in Cingulata (ear anatomy links pampatheres to glyptodonts inside Chlamyphoridae).

# Afrotheria — elephants, sea cows, hyraxes, aardvarks, sengis, tenrecs and golden moles (2026-12-11)

Done: atlas.yml runs 1–3 (census PBDB `Afrotheria`, COL living orders, Wikipedia; merges added Kelba, Cleopatrodon, Rukwasengi,
Oligorhynchocyon and Galegeeska), 27 clade entries from the cited Wikipedia revisions and PBDB
(data/raw/tree/clade_sources_2026-12-11_afrotheria.json), 245 genus drafts from the data alone (Galegeeska corrected by hand from its
revision), 109 PBDB junior synonyms and dubious names (Halitherium among them) to excluded.yaml, 319 names to not_written.yaml (273 South American native
ungulates, 32 Paleogene "macroscelideans" of disputed placement, 7 desmostylians, Phenacolophus, the plant genus Proboscidea, the
vernacular pages Mammoth and Manatee, the misspellings Soqdohyrax, Eritreaum and Palaeomasia). Images, silhouettes and
palaeo-positions come from media-fetch.yml; GBIF distribution of the 39 living genera from gbif.yml.

Open:
- Every genus is a thin draft (summary, size, holotype, material, biology pending).
- Validity to check (M1): Hyrax, Mastodon and Stegoloxodon (Wikipedia genus articles; PBDB synonyms of Procavia, Mammut and Elephas);
  Calcochloris, Huetia and Nesogale (living genera COL accepts; PBDB synonyms of Amblysomus and Microgale); Neodesmostylus,
  Cryptomastodon, Masthodon and Mastotherium (old PBDB names with few or no occurrences); Dasogale and Parageogale (GBIF synonyms).
- Doubtful names to check and add with an `extra` run: Archaeorycteropus and Palaeorycteropus (orycteropodids only GBIF accepts).
- Placement to check: Embrithopoda (Paenungulatomorpha or Tethytheria); Phosphatherium, Daouitherium, Arcanotherium (numidotheres in the
  cited revisions; Numidotheriidae is not a clade yet); the gomphotheres, amebelodonts and choerolophodonts in Elephantida; Khamsaconus
  (Afrotheria incertae sedis); Afrohypselodontus (Macroscelidea incertae sedis).
- Families not used as clades (M6 or no defining features in the harvested revisions): Gomphotheriidae, Amebelodontidae,
  Choerolophodontidae, Palaeomastodontidae, Numidotheriidae, Barytheriidae, Moeritheriidae, Phosphatheriidae, Protosirenidae,
  Geniohyidae, Titanohyracidae, Pliohyracidae, Saghatheriidae, Rhynchocyonidae, Myohyracidae, Palaeoamasiidae, Ptolemaiida.
- Galegeeska rufescens left out of its species list until its authority is sourced.
# Eutheria I — eutherians outside Placentalia (2026-12-12)

Done: atlas.yml runs 1–2 (run 1 timed out on the living placentals; run 2 collected the 235 PBDB genera outside Metatheria and
Placentalia and seven Wikipedia-only stem eutherians), 14 clade entries from the cited Wikipedia revisions and PBDB
(data/raw/tree/clade_sources_2026-12-12_eutheria1.json), 235 genus drafts from the data alone, 39 PBDB synonyms and dubious names to
excluded.yaml, 8 names to not_written.yaml (seven cladotheres for Mammalia I; Protoungulatum, a misspelling). Images, silhouettes and
palaeo-positions come from media-fetch.yml.

Open:
- Every genus is a thin draft (summary, size, holotype, material, biology pending); 85 sit in Eutheria, most incertae sedis.
- To add with a merge run: Paranyctoides (listed in Eutheria by the Eutheria revision; parked in not_written.yaml by Metatheria I),
  Durlstodon, Durlstotherium, Montanalestes, Indoclemensia, Acristatherium, Hovurlestes (listed in the Eutheria revision; check whether
  the census found them); Holoclemensia stays parked (often a basal metatherian).
- Placement to check: Juramaia (eutherian or stem therian); Apatemyidae (placental per its revision); Horolodectidae (perhaps within
  Placentalia); Protungulatum (possibly one of the earliest placentals); the leptictids, cimolestids, pentacodontids, sarcodontids and
  todralestids in Eutheria incertae sedis; Didymoconidae (linked to mesonychids).
- The placental groups still in the tree outline under Eutheria (Dinocerata, Arctocyonidae, Mesonychia, Periptychidae, Triisodontidae,
  Pantolesta, Anagaloidea) wait for the placental volumes; Cimolesta may be revisited when a phylogeny defines it.

# Metatheria I — metatherians outside Australidelphia (2026-12-10)

Done: atlas.yml runs 1–2 (census PBDB `Metatheria^Australidelphia`, COL Didelphimorphia and Paucituberculata, Wikipedia; run 2
added four genera PBDB flags as form taxa: Antawallathentes, Hondadelphys, Kasserinotherium, Rumiodon), 16 clade entries from the
cited Wikipedia revisions and PBDB (data/raw/tree/clade_sources_2026-12-10_metatheria1.json), 279 genus drafts (run 3 added Wirunodon and Sororyctes, which Mammalia I had parked) from the data
alone, 48 PBDB synonyms to excluded.yaml, 91 names to not_written.yaml (85 Australidelphian genera that the broad Wikipedia
category brought in, written in Metatheria II; Holoclemensia and Paranyctoides for the Theria volumes; two misspellings; Micoureus
and Peracyon). Image candidates: maps, charts, diagrams and museum models removed by name; the rest are unreviewed (triage page).

Open:
- Families without a Wikipedia article in the harvest are not clades yet (TREE_REVIEW.md); harvest their sources and add the
  ones with consensus (Hathliacynidae, Argyrolagidae, Palaeothentidae, Abderitidae, Pediomyidae, Alphadontidae…).
- Position to check: Deltatheroida (stem metatherians or crown marsupials, 2022 study); Glasbiidae and Asiatherium (PBDB
  Marsupialiformes); Cocatherium and Dimartinia incertae sedis; Kasserinotherium (PBDB Marsupialia, Tunisia).
- Validity to check (M1): Marsasia (PBDB valid Asiatheriidae; the Deltatheroida revision lists it as a synonym of Sulestes);
  Hydotherium (PBDB spelling; the Deltatheroida revision spells the species Hyotheridium dobsoni); Micoureus and Peracyon (PBDB
  living genera that the Catalogue of Life does not accept).
- Groeberia and Patagonia stay in Mammalia I (gondwanathere or metatherian); Klohnia, Epiklohnia and Praedens, which the
  Groeberiidae revision links to Groeberia, are here in Polydolopimorphia (Polydolopimorphia revision): check together.
- Eutemnodus acutidens left out of the species list (PBDB authority without a year).
# Metatheria II — Australidelphia (2026-12-10)

Done: atlas.yml runs 1–5 (census PBDB `Australidelphia`, COL Microbiotheria, Dasyuromorphia, Peramelemorphia, Notoryctemorphia
and Diprotodontia, Wikipedia; merges added Djarthia, Naraboryctes and Yalkaparidon, which PBDB flags as form taxa, the
pilkipildrids, and Hulitherium), 31 clade entries from the cited Wikipedia revisions and PBDB
(data/raw/tree/clade_sources_2026-12-10_metatheria2.json), 236 genus drafts from the data alone (Tous, Dactylonax, Hulitherium
and Galanarla corrected by hand from their revisions), 16 PBDB synonyms to excluded.yaml, 28 names to not_written.yaml.
Image candidates: maps, charts, skins, old plates and figures of several taxa removed by name; the rest are unreviewed.

Open:
- Living genera PBDB lists but the Catalogue of Life does not accept (Paracyon, Cercaertus, Phascolaretus, Thylacis, Schoinobates,
  Peradorcas): in not_written.yaml as "no source"; probably old names of Thylacinus, Cercartetus, Phascolarctos, Isoodon,
  Petauroides and Petrogale. Check and move them to excluded.yaml with a reference.
- Recent splits accepted by PBDB but not by COL (Murexechinus, Micromurexia, Paramurexia, Phascomurexia, Notamacropus, Osphranter,
  Dactylonax, Tous): written; check against the current mammal checklist.
- Position to check: Lagostrophus and Tjukuru (Sthenurinae or Lagostrophinae); Gaylordia and Monodelphopsis (Brazilian genera
  that PBDB puts in Australidelphia); Keeuna, Phantasmodon and the other keeunamorphians (a group not yet in the atlas); Archerus
  and Weirdodectes; Sceparnodon (PBDB Phascolomyidae).
- Families without clade entries (TREE_REVIEW.md): harvest their sources and add the ones with consensus (Thylacomyidae, Miralinidae,
  Pilkipildridae, Ektopodontidae, Malleodectidae, Phalangeroidea / Petauroidea).
- Archerium (PBDB flags it as a form taxon) was not checked; Galanarla tessellata spelling.
- The vernacular Wikipedia pages (Bettong, Dunnart, Mulgara, Pademelon, Potoroo, Quoll) came from the category "Prehistoric
  marsupials"; their text may help rewrite the drafts of Bettongia, Sminthopsis, Dasycercus, Thylogale, Potorous and Dasyurus.

# Famous genera — rewrites of thin drafts (2026-12-09)

Done (batch 1, branch entry/famous-01): 21 well-known genera rewritten from the full text of their cited Wikipedia
revisions (Tyrannosaurus, Allosaurus, Spinosaurus, Giganotosaurus, Carnotaurus, Baryonyx, Megalosaurus, Acrocanthosaurus,
Carcharodontosaurus, Deinocheirus, Gallimimus, Compsognathus, Sinosauropteryx, Yutyrannus, Albertosaurus, Daspletosaurus,
Tarbosaurus, Cryolophosaurus, Concavenator, Ceratosaurus, Herrerasaurus). Each keeps a curation note to check holotype,
material and sizes against the primary literature.

Next batches (owner's choice of famous and unusual genera): 2. marine and odd reptiles (Elasmosaurus, Plesiosaurus,
Liopleurodon, Kronosaurus, Nothosaurus, Placodus, Henodus, Atopodentatus, Ichthyosaurus, Ophthalmosaurus, Shonisaurus,
Temnodontosaurus, Tanystropheus, Sharovipteryx, Longisquama, Drepanosaurus, Hypuronector, Mesosaurus, Scutosaurus,
Archelon, Meiolania, Stupendemys); 3. synapsids and archosauriforms (Dimetrodon, Edaphosaurus, Lystrosaurus, Moschops,
Inostrancevia, Estemmenosuchus, Proterosuchus, Erythrosuchus, Lagerpeton, Scleromochlus, Hylonomus, Petrolacosaurus);
4. birds (Raphus, Dinornis, Aepyornis, Gastornis, Phorusrhacos, Kelenken, Titanis, Pelagornis, Argentavis, Dromornis,
Genyornis, Opisthocomus, Balaeniceps, Strigops, Apteryx, Struthio).

Open:
- Species lists flagged (M3): Tyrannosaurus (imperator, regina, mcraeensis, luanchuanensis), Megalosaurus (non-English
  species), Compsognathus (corallestris), Ceratosaurus (dentisulcatus, magnicornis).
- scripts/batch/pipeline.sh drops a backbone genus node whenever any excluded.yaml holds the same name: it removed the
  sabre-toothed cat Smilodon because the phytosaur homonym Smilodon is excluded in archosauriformes (restored by hand).
  The check should compare the excluded name's parent/volume, not the bare name.

# Synapsida II — cynodonts outside Mammalia (2026-12-10)

Done: atlas.yml runs 1–2 (census PBDB + Wikipedia, collection), 29 clade entries from the cited Wikipedia revisions and PBDB
(data/raw/tree/clade_sources_2026-12-09_synapsida2.json), genus drafts from the data alone, 33 PBDB synonyms to excluded.yaml,
2 names to not_written.yaml. Images, silhouettes and palaeo-positions come from media-fetch.yml.

Open:
- Every genus is a thin draft (summary, size, holotype, material, biology pending).
- Haramiyida: Late Triassic haramiyidans (Haramiyavia, Thomasia, Theroteinus…) are here, in Mammaliaformes; the Jurassic–Cretaceous
  Euharamiyida and the hahnodontids go with the multituberculates (Allotheria) in Mammalia I. Some analyses join both groups; check
  when the two volumes are reviewed together.
- Incertae sedis to check: Chronoperates (Paleocene, disputed cynodont), Cistecynodon, Madysaurus, Gornogomphodon (placed with the
  traversodontids on its teeth), Woutersia, Condorodon, Shuotherium and Pseudotribos (Mammaliaformes; shuotheriids may be crown
  mammals near the monotremes).
- Validity to check (M1): Probelesodon and Belesodon (synonyms of Chiniquodon in the Chiniquodontidae revision; PBDB keeps
  Probelesodon valid and makes Belesodon a synonym of Scalenodontoides), Proexaeretodon (PBDB: synonym of Exaeretodon) and
  Xenocretosuchus (PBDB: synonym of Stereognathus), both kept because English Wikipedia treats them as valid.
- Families not used as clades (M6): Dviniidae, Cistecynodontidae, Madysauridae, Lumkuiidae, Probainognathidae, Therioherpetidae,
  Chronoperatidae, Morganucodontidae, Megazostrodontidae, Docodontidae, Tegotheriidae, Simpsonodontidae, Haramiyidae,
  Haramiyaviidae, Theroteinidae; Abdalodontinae, Aleodontinae, Chalimininae, Traversodontinae.
- Mitredon: PBDB marks it as extant; written as extinct.

# Mammalia I — crown mammals outside Theria (2026-12-10)

Done: atlas.yml runs 1–2 (run 1 lacked the census group; run 2 is the one used), 49 clade entries from the cited Wikipedia
revisions and PBDB (data/raw/tree/clade_sources_2026-12-09_mammalia1.json), 356 genus drafts from the data alone, 37 PBDB synonyms
to excluded.yaml, 38 names to not_written.yaml. Images, silhouettes and palaeo-positions come from media-fetch.yml.

Open:
- Every genus is a thin draft (summary, size, holotype, material, biology pending).
- To add to Synapsida II (not harvested there): Tikitherium and Kalaallitkigun (atlas.yml merge run with `extra`).
- Haramiyidans: Late Triassic ones are in Synapsida II; Euharamiyida (with Hahnodontidae and the PBDB Kermackodontidae) here in
  Allotheria. Avashishta and Staffia (PBDB Haramyidae) sit in Hahnodontidae incertae sedis until checked.
- Placement to check: Adalatherium (PBDB Adalatheriidae; with the sudamericids), Groeberia (gondwanathere or metatherian),
  Magallanodon, Patagonia and Patagomaia (gondwanatheres without a family), Parvopalus (steropodontid?), Stirtodon (teinolophid?),
  Fruitafossor, Atlasodon, Gobiotheriodon, Microderson, Likhoeletherium and Mozomus (Mammalia incertae sedis).
- Validity to check (M1): Lufengoconodon (PBDB valid; English Wikipedia redirects it to Sinoconodon).
- Families not used as clades (M6): Arboroharamiyidae, Eleutherodontidae, Shenshouidae, Kermackodontidae, Lambdopsalidae,
  Sloanbaataridae, Cimolomyidae, Boffiidae, Plagiaulacidae, Arginbaataridae, Corriebaataridae, Hahnotheriidae, Zofiabaataridae,
  Jeholodentidae, Klameliidae, Amphidontidae, Thereuodontidae, Kermackiidae, Picopsidae, Vincelestidae, Bishopidae, Bondesiidae,
  Reigitheriidae, Casamiquelidae, Donodontidae, Mozomuridae, Adalatheriidae; Plagiaulacida (paraphyletic), Symmetrodonta, Zatheria,
  Tribosphenida (would hold only Theria and a few stem genera).
- PBDB therians outside its Theria (dinoceratans, ptolemaiidans, Pilkipildridae…) are listed in not_written.yaml for the Theria volumes.

# Synapsida I — early synapsids and non-cynodont therapsids (2026-12-06)

Done: atlas.yml runs 1–2 (census PBDB + Wikipedia, collection; run 2 adds Arisierpeton, Lalieudorhynchus and Tapinocaninus, which
PBDB flags as form taxa), 32 clade entries from the cited Wikipedia revisions and PBDB
(data/raw/tree/clade_sources_2026-12-05_synapsida.json), 483 genus drafts from the data alone with the placement mapped from PBDB
families onto the volume clades (docs/TREE_REVIEW.md), 106 PBDB synonyms to excluded.yaml, 8 names to not_written.yaml. Images,
silhouettes and palaeo-positions come from media-fetch.yml.

Open:
- Every genus is a thin draft; 134 lack a type species, 44 an age, 93 formations, 259 images; 39 are incertae sedis.
- 72 genera cite no Wikipedia article: for most the name redirects to another genus on Wikipedia (Arribasaurus and Diopeus to
  Ophiacodon, Cynariognathus and Crapartinella to Glanosuchus, many dicynodont names to Pristerodon, Rhachiocephalus or
  Endothiodon…). PBDB keeps them valid; each has a curation note to check validity (M1). Bathygnathus is Dimetrodon borealis on
  Wikipedia; Taurosaurus, Acratophorus and Aulacocephalus redirect to unrelated pages; Gordonia is a disambiguation page.
- The harvest missed the Wikipedia articles of some genera whose lead has a long pronunciation bracket (19 restored by hand:
  Dimetrodon, Endothiodon, Tropidostoma, Jachaleria…); `about_genus` in scripts/fetch/harvest.py could drop brackets first.
- Spellings to settle (PBDB vs Wikipedia): Pseudohipposaurus/Pseudhipposaurus, Silphictidoides/Silphoictidoides,
  Stereorachis/Stereorhachis (entries under the Wikipedia spelling; the PBDB occurrences of the last two still to add).
- Validity to check (M1), kept because Wikipedia or PBDB treats them as valid: Admetophoneus, Arctosuchus, Brithopus, Dinartamus,
  Dongusaurus, Enobius, Eosyodon, Haughtoniana, Koupia, Lamiasaurus, Pedaeosaurus, Rhigosaurus, Rubidgina, Scullya, Simorhinella,
  Taognathus (PBDB: nomina dubia or synonyms), Chlynovia, Cynariops, Eotitanosuchus, Hipposauroides, Ictidosuchoides, Ivantosaurus,
  Moschognathus, Neotrirachodon, Phthinosuchus, Scalopodon (PBDB: synonyms with their own Wikipedia articles).
- Families not used as clades (M6 or no diagnostic text in the harvested revisions): Emydopoidea, Kingoriidae, Geikiidae,
  Oudenodontidae, Lystrosauridae, Dicynodontoidea, Pylaecephalidae, Endothiodontia, Kannemeyeriidae, Stahleckeriidae,
  Shansiodontidae, Tapinocephalia, Estemmenosuchidae, Burnetiidae, Gorgonopsidae, Inostranceviinae, Baurioidea, Ericiolacertidae,
  Whaitsioidea, Hofmeyriidae and the many PBDB therocephalian families (Scaloposauridae, Ictidosuchidae…), whose genera sit in
  Eutherocephalia.
- Varanopidae: synapsids or sauropsids is still disputed (Varanopidae revision).
# Early reptiles (Sauropsida outside Lepidosauria and Archelosauria) (2026-12-06)

Done: atlas.yml runs 1–4 (run 1 discarded, see docs/DECISIONS.md), 18 clade entries (16 new from
data/raw/tree/clade_sources_2026-12-05_sauropsida.json, Eureptilia and Diapsida moved from the tree), 236 genus drafts from the data
alone, 36 names to excluded.yaml, 10 to not_written.yaml. Images, silhouettes and palaeo-positions come from media-fetch.yml.

Open:
- Every genus is a thin draft; 47 lack a type species, 14 an age, 35 formations, 124 images; 49 are incertae sedis.
- Parareptilia is not used as a clade: its monophyly is disputed (Simões et al. 2022; Jenkins et al. 2025, 2026). Nycteroleterids,
  lanthanosuchids, lanthaniscids, nyctiphruretids and Sclerosaurus sit directly in Sauropsida; revisit when a consensus appears.
- Captorhinids, "protorothyridids" and araeoscelidians may be stem amniotes or non-diapsid sauropsids (2020s analyses): kept in
  Eureptilia / Diapsida with curation notes.
- Old names to check (M1): Menodon, Orthosaurus, Metamosaurus, Embolophorus (left out: Wikipedia redirects it to Dimetrodon),
  Aporomicrodus (a tooth).
- Possible sauropterygians left out (Ischyrotherium, Apatomerus) and lizards PBDB keeps under Reptilia (Acrodontosaurus, Protolacerta,
  Glauconia): see not_written.yaml.
- The stem lepidosauromorphs are here; Lepidosauria (Rhynchocephalia, Squamata) still needs its volumes.

# Sauropterygia — placodonts, nothosaurs, plesiosaurs, with Saurosphargidae (2026-12-05)

Done: atlas.yml run (census PBDB + Wikipedia, collection), 27 clade entries written from the cited Wikipedia revisions and PBDB
(data/raw/tree/clade_sources_2026-12-04_marine.json), 241 genus drafts from the data alone with the placement chosen by hand
(docs/TREE_REVIEW.md), 25 PBDB synonyms to excluded.yaml, 3 PBDB misspellings to not_written.yaml (Callowayosaurus, Polyptchodon,
Chelyposuchus). Images, silhouettes and palaeo-positions come from media-fetch.yml.

Open:
- Every genus is a thin draft (summary, size, holotype, material, biology pending); 67 lack a type species (PBDB gives none:
  Elasmosaurus, Plesiosaurus…), 25 an age, 48 formations, 68 images.
- Names kept because PBDB or Wikipedia treats them as valid, but described as dubious in their own revisions (M1 check):
  Thaumatosaurus, Orophosaurus, Embaphias, Mauisaurus, Brimosaurus, Sinopliosaurus, Lamprosauroides, Eiectus, Goniosaurus, Polyptychodon
  (PBDB: nomen vanum), Ischyrodon, Proneusticosaurus and Silvestrosaurus (PBDB synonyms), and the many old names PBDB keeps in
  Plesiosauria without a family (Hexatarsostinus, Nothosaurops, Piptomerus, Oligosimus, Aptychodon, Crymocetus…).
- No source text: Spatulidentatus (Wikipedia-only name, article not harvested); nine PBDB-only names have no age either.
- Families not used as clades (M6, or analyses disagree): Pachypleurosauridae and Keichousauridae (genera in Pachypleurosauria),
  Weddellonectia (in Elasmosauridae), Placodontiformes (Palatodonta incertae sedis in Sauropterygia), Pliosauroidea, Cryptoclidia,
  Leptocleidia, Xenopsaria, polycotylid subfamilies.
- Sthenarosaurus: PBDB plesiosauroid, its Wikipedia article a rhomaleosaurid; incertae sedis in Plesiosauria until checked.
# Ichthyosauromorpha and Thalattosauria (2026-12-05)

Done: atlas.yml runs 1–2 (census PBDB + Wikipedia, collection; run 2 adds Chaohusaurus, which PBDB wrongly flags as a form taxon:
an "extra" name now overrides that flag), 23 clade entries from the cited Wikipedia revisions and PBDB
(data/raw/tree/clade_sources_2026-12-04_marine.json), 124 genus drafts from the data alone with the placement chosen by hand
(docs/TREE_REVIEW.md), 18 PBDB synonyms to excluded.yaml, 3 names to not_written.yaml (Nanchangasaurus and Naanchangasaurus, PBDB
misspellings of Nanchangosaurus; Svalbardosaurus, reinterpreted as an amphibian). Images, silhouettes and palaeo-positions come from media-fetch.yml.

Open:
- Every genus is a thin draft; 27 lack a type species, 3 an age, 18 formations, 35 images.
- Wikipedia pages not reached by the harvest (no text): Utatsusaurus, Parvinatator, Mikadocephalus, Merriamosaurus, Proteosaurus,
  Apatodonosaurus, Catutosaurus, Xiphodracon, Thalattosaurus, Ammonitritor, Lentamanusuchus (the last two are Wikipedia-only names:
  check them first). A harvest.yml `wiki_retry` run would fill them.
- Validity to check (M1): Grendelius, Myobradypterygius, Plutoniosaurus (PBDB: synonyms), Macropterygius, Pachygonosaurus, Pessosaurus
  (PBDB: nomina dubia), Barracudasaurus (specimens referred to Mixosaurus panxianensis), Proteosaurus (Home 1819).
- Microdontosaurus: PBDB synonym of Ophthalmosaurus, not added to excluded.yaml because the sauropodomorph nomen nudum of the same
  name is already there (homonyms).
- Families not used as clades (M6 or disputed): Grippiidae, Utatsusauridae, Parvinatatoridae, Thaisauridae, Quasianosteosauridae,
  Wimaniidae, Guanlingsauridae, Merriamosauridae, Proteosauridae, Besanosauridae, Shonisauridae, Californosauridae, Thalattosauridae;
  PBDB clades Nasorostra, Grippidia, Eoichthyosauria, Hueneosauria, Longipinnati, Euichthyosauria, Neoichthyosauria, Baracromia,
  Hauffiopterygia.

# Testudinata — turtles (2026-12-03)

Done: harvest (atlas.yml, PBDB, Wikipedia, GBIF; run 47191175959), 84 clade entries, 673 genus drafts from the data alone,
120 names to excluded.yaml, 11 to not_written.yaml. Images, silhouettes and palaeo-positions come from media-fetch.yml.

Open:
- Every genus is a thin draft: summary, size, holotype, material, completeness and biology pending (curation notes); 278 lack a
  type species, 62 an age, 80 formations, and 346 have no Wikipedia article.
- The Catalogue of Life returned 0 genera for `Testudines` (COL taxon 477), so living genera that PBDB does not list (no fossil
  record) may be missing; PBDB gave 123 living genera. Run the atlas request again with `"living"` set to the turtle families, or a
  coverage check of Testudines (coverage.yml), then write the missing genera (`merge`).
- Species lists come from PBDB as harvested and may include junior synonyms of living species (Chelonia lists 27 names).
- Placement of stem lineages (Macrobaenidae, Sinemydidae, Xinjiangchelyidae, Sandownidae, Paracryptodira, Thalassochelydia,
  Eucryptodira) is approximate: check Evers and Benson (2019) and Joyce (2017). 17 clades have no Wikipedia article and rest on PBDB.
- Genera that PBDB lists as Testudinata but the literature places outside it (Pantestudines: Odontochelys; Eunotosaurus and
  Pappochelys are not in the harvest) need a clade for stem-turtles outside Testudinata.
- Changisaurus (PBDB: Thalassemydidae, named in a paper on a "new Lacertilia") and Therezinosaurus (a spelling of a theropod) should be checked.

# Aves IX and the Aves gap harvest (2026-12-03)

Done: census of the whole of Aves (data/raw/aves9, run 47024431987), 308 genus drafts from the data alone
(aves1 79, aves2 47, aves3 53, aves4 91, aves5 2, aves6 9, aves8 1, aves9 23, avialae 3), the Aves IX volume with 5 clade entries, 31 names added to excluded.yaml
files, 54 names to not_written.yaml. Images, silhouettes and palaeo-positions come from media-fetch.yml.

Open:
- Every draft is thin (written by `draft_genera.py` from PBDB, Wikipedia and paper data): summary, holotype, material,
  completeness and biology are pending, as listed in each entry's PENDING curation note; many lack type species and ages.
- Obsolete names excluded on the owner's word, publication still to cite (and senior genus to add as `parent`):
  Marila, Erismatura, Chaulelasmus, Olar, Pelidna, Squatarola, Baza, Cyanocephalus, Cryptoglaux, Ceophloeus.
- No source in the harvest (not_written.yaml, reason "no source"); find a publication or article, then add them with `extra`:
  Aequornis, Archaealectrornis, Archaeoganga, Archaeophasianus, Blasipus, Boutersema, Camusia, Certhiops, Eobalearica, Eoeurypyga, Eopteryx, Eupterornis, Gryzaja, Guguschia, Henocitta, Hoatzi, Ioriotis, Leptoganga, Masillastur, Mioaegypius, Miopica, Mirolia, Murunkus, Neortyx, Ninoxornis, Palaeonerpes, Paleophasianus, Paracygnus, Paranavis, Parasarcoramphus, Parvulivenator, Pastushkinia, Pelargosteon, Petrosushkinia, Pirortyx, Pleotis, Proaestrelata, Proanser, Proherodius, Qiluornis, Rupelornis, Schaubortyx, Stintonornis, Umulavis, Wyomingcypselus.
- Disputed or thin validity kept as entries with notes: Eogeranoides (possible synonym of Paragrus), Geranoides (possible
  synonym of Palaeophasianus, itself in Aves I), Nesolimnas and Limosavis (GBIF: synonyms of Gallirallus and Graculavus), Minerva
  (PBDB: nomen dubium), Cathartidarum, Falconidarum, Himantopodarum, Vulturidarum (genitive-plural names: check availability).
- Living genera of this harvest (Calyptophilus, Phyllaemulor, Pityriasis, Platylophus): run gbif.yml for their distribution (D2).
- Traversia: written in Aves V as extinct (Lyall's wren); the harvested Wikipedia page is the plant homonym, so it cites PBDB only.
- Families placed as incertae sedis without a clade entry (Psittacopedidae, Sandcoleidae, Messelirrisoridae, Morsoravidae,
  Fluvioviridavidae, Nyctibiidae, Balaenicipitidae, Protostrigidae, Orthocnemidae…): clade entries need a harvest of their
  Wikipedia articles (clade sources) before they can be written.

# Aves V and Aves VI — passerine volumes (2026-12-02)

Done: census, harvest (PBDB, Catalogue of Life, Wikipedia-only genera, papers), clade sources; Aves V: 23 clade entries, 260
genus drafts; Aves VI: 44 clade entries, 166 genus drafts (thin drafts from PBDB and Catalogue of Life data, marked in
curation.notes); 5 PBDB synonyms in the Aves V excluded.yaml. Images, silhouettes and palaeo-positions come from
media-fetch.yml. GBIF distribution: run gbif.yml for these volumes once the data/gbif-wild-rule branch is merged.

Open:
- Type species (owner, 2026-12-02): 72 Aves V and 74 Aves VI genera were written without a type species; each has a curation note "Type species pending" (G5 consolidation item). Fill from the original description or a checklist (Howard and Moore).

- Type species (owner, 2026-12-02): 71 Aves V and 74 Aves VI genera were written without a type species; each has a curation note "Type species pending" (G5 consolidation item). Fill from the original description or a checklist (Howard and Moore).
- Traversia (Lyall's wren): the Catalogue of Life lists it as living and the harvested Wikipedia page is the plant homonym;
  write by hand from the bird article.
- Aves VI families with no genus yet, left out until their genera are harvested (their genera are not in the Catalogue of Life
  families requested): Dasyornithidae (Dasyornis: no type species), Pityriasidae (Pityriasis), Oreoicidae (Aleadryas,
  Ornorectes, Oreoica), Eulacestomatidae (Eulacestoma), Rhagologidae (Rhagologus). Rerun the harvest with `"extra"` or the COL
  taxa where COL keeps them.
- Living genera without a type species in the sources: the same question as for Aves I–IV (Howard and Moore checklist).
- Wikipedia-only names of Aves VI are mostly vernacular titles (Chough, Currawong, Fantail…), not genera: check before writing.

## Aves V (suboscines and New Zealand wrens): pending names
- Wikipedia-only genus (no PBDB or COL record) (16): Antpipit Becard Cacholote Canastero Crosnoornis Hornero Jamninkaornis Kingbird Pewee Plantcutter Purpletuft Spadebill Stipplethroat Tuftedcheek Umbrellabird Wieslochia.
- PBDB synonym (excluded.yaml) (6): Blacicus Hylactes Leptonyx Pachyrhynchus Tolmarchus Tyrannula.
- No year in the authority (1): Pachyplichas.
- Extinct genus listed as living by COL; Wikipedia title is a plant homonym (write by hand) (1): Traversia.

## Aves VI (songbirds outside Passerida): pending names
- No type species in the sources (74): Acanthorhynchus Aethomyias Arses Artamus Batis Bolemoreus Chenorhamphus Chlorophoneus Cissa Clytorhynchus Cnemophilus Colluricincla Coloeus Coracina Crypsirina Cyanocorax Cyanolanius Cyanopica Dasyornis Diphyllodes Epimachus Gavicalis Gerygone Glycifohia Grallina Hemipus Hylacola Hypothymis Lalage Lanius Lichenostomus Lichmera Lobotos Malaconotus Malurus Manorina Manucodia Melanocharis Melionyx Meliphaga Microptilotis Monarcha Nesoptilotis Newtonia Oriolus Paradigalla Paramythia Philemon Philentoma Phylidonyris Pica Pitohui Platysmurus Platysteira Pomatostomus Protocitta Psophodes Pteruthius Ptilotula Pycnoptilus Pycnopygius Ramsayornis Rhamphocharis Rhipidura Sphecotheres Stomiopera Strepera Sugomel Telophorus Territornis Timeliopsis Urocissa Vireo Xanthotis.

- Wikipedia-only genus (no PBDB or COL record) (28): Aeviperditus Analisoma Ceblepyris Chough Crateroscelis Currawong Edolisoma Erythrocercus Fantail Figbird Friarbird Grasswren Helmetshrike Lyrebird Manucode Minivet Miostrepera Pachysylvia Pardalote Peppershrike Pinarostola Shrikebill Shrikethrush Silktail Spinebill Todopsis Tunchiornis Woodswallow.
- PBDB synonym (excluded.yaml) (9): Atrichia Lanivireo Lawrencia Miocorax Monarcharses Myiolestes Ocypterus Oxynotus Ptilotis.
- No species with an authority in PBDB or COL (1): Cyanocephalus.
- Fossil genus without PBDB occurrence (no age) (4): Kurrartapu Longmornis Miocorvus Palaeocorax.


# Aves I–IV and Avialae — genera without a type species (2026-12-02)

Owner (2026-12-02): a missing type species no longer keeps a genus out (docs/DECISIONS.md). The genera that the 2026-11-29
write units left out only for this reason are now written as thin drafts with `type_species: ''` and a curation note starting
"Type species pending:" (Aves I 63, Aves II 23, Aves III 107, Aves IV 123, Avialae 1; living ones also have a Holocene age).
The "No type species … not written" lists below are therefore out of date for those names. Left for hand work:
- Garganoaetus (Aves IV): a Miocene eagle that PBDB marks as extant by mistake and with no occurrence record (no age).
- Names that still lack an authority with a year, a PBDB occurrence (fossils) or a clade of the volume for their lineage
  (Geranoididae, Palaeotididae, Eleutherornithidae, Ciconiiformes, Torotigidae, Scaniornithidae…): see docs/REGISTRY.md.
- Junior synonyms found on the way went to the volumes' excluded.yaml.
- Some "unnamed beds" formation entries were renamed because new genera moved the median site of their collections.

# Aves I–IV — write units (2026-11-29)

Done: 92 thin drafts (56 living genera) and 16 junior synonyms to excluded.yaml (docs/DECISIONS.md, same date). The
other 305 names stay in the NEXT units of docs/REGISTRY.md, for these reasons:
- No type species in the sources (165): Aegolius Aerodramus Alectroenas Aletornis Alexandrinus Alisterus Alopecoenas Amazilia Antigone Antrostomus Apaloderma Aptornis Apus Ara Aramides Aratinga Archaeospheniscus Archaeotrogon Ardenna Argillipes Atelornis Belgirallus Bubo Bucephala Buteogallus Cacomantis Callipepla Centropus Chaetura Charmosyna Chauna Chlamydotis Chlidonias Chloephaga Chlorostilbon Chordeiles Circus Clanga Columba Columbina Colymboides Conuropsis Copepteryx Coracopsis Coua Crinifer Cyanoramphus Cygnopterus Cygnus Ducula Dynamopterus Elanus Emeus Emuarius Eostrix Eurostopodus Euryapteryx Falco Francolinus Fregetta Gallicolumba Garganoaetus Geococcyx Geopelia Glaucidium Goura Graculavus Grallistrix Grus Gymnocrex Gyps Gypsornis Halcyon Haliaeetus Haliastur Harpactes Heterotetrax Hypotaenidia Idiornis Ketupa Latipons Leucocarbo Lewinia Limicorallus Lophoceros Manuherikia Melierax Merops Micrastur Micropsitta Milvago Miopelecanus Nautilornis Necrobyas Nectornis Nelepsittacus Neotis Nesoenas Nestor Nettapus Nettion Ninox Nupharanassa Oligocorax Oressochen Oxyura Palaeoborus Palaeocryptonyx Palaeogrus Palaeortyx Palaeotodus Palaeotringa Parabuteo Paraortyx Paraptenodytes Pardirallus Pernis Pezoporus Phalcoboenus Phaps Phodilus Phoebastria Pinpanetta Platycercus Pliogallus Podargus Poliocephalus Polytelis Precursor Primocolius Procypseloides Proictinia Promilio Prosopeia Prosybris Protostrix Pseudobulweria Psilopterus Psittacara Pulchrapollia Quercyrallus Querquedula Rollandia Sarothrura Semnornis Sphyrapicus Spilopelia Sternalara Streptopelia Strix Sula Tachybaptus Talantatos Taoperdix Tinamisornis Todiramphus Totanus Trogon Turtur Tyto Villetus Vini Zanda Zapornia Zenaida.
- No PBDB occurrence (no age) (114): Alasio Ameghinia Aminornis Anserobranta Anthropoides Archaealectrornis Archaeophasianus Ardeacites Ardeagrandis Argyrodyptes Arikarornis Asiavis Badrostes Baza Blasipus Botaurites Calohierax Cathartidarum Chaulelasmus Chenalopex Chenornis Conurus Creccoides Cryptoglaux Cygnanser Cygnavus Diatopornis Dynamopteryx Enkurosula Eortyx Erismatura Falconidarum Fulicaletornis Gaviota Gerandia Gnotornis Himantopodarum Homalopus Homopelia Hydrotherikornis Hypomorphnus Ibidorhynchus Jungornis Lagopterus Limnatornis Limosavis Liornis Lithophaps Macrorhamphus Marila Masillacolius Metapteryx Microtribonyx Milnea Miocariama Miocorax Miofulica Miogallus Miootis Namibiavis Necrastur Nesolimnas Nesophalaris Noriegavis Nyroca Oblitavis Occitaniavis Ocyplanus Olar Palaeoaramides Palaeolimnas Palaeopicus Palaeoplancus Palaetus Palescyvus Paratrogon Pediorallus Pelargodes Pelargopappus Pelargopsis Pelidna Percolinus Philohela Phoeniconotius Pirortyx Pleistoanser Pliogrus Proergilornis Protogrus Pseudapteryx Pseudolarus Pseudosterna Pseudotantalus Ptenornis Quercymegapodius Rallicrex Roveretornis Rupelrallus Schaubortyx Selenornis Similiornis Sonogrus Squatarola Sylphornis Taphetus Tapinopus Teleornis Tiliornis Tonniornis Uroaetus Veflintornis Vulturidarum Xenopsitta Xenorhynchopsis.
- No species with an authority in PBDB or COL (26): Adelalopus Anisolornis Aquifavus Arenicolumba Caccabis Ceophloeus Diatropornis Ergilornis Gaviella Kashinia Liptornis Lophopsittacus Mioglareola Neanis Neococcyx Nocturnavis Oligosylphe Oscaravis Paractitis Paracygnopterus Pediocaetes Pliopicus Valenticarbo Xenorhynchus Youngornis Zeltornis.

Open question for the owner: most living genera without a type species have one in Wikispecies or in the
Howard and Moore checklist that the Wikipedia taxoboxes cite; should the harvest read such a checklist as a source for type
species? Fossil genera without PBDB occurrences need their ages read from the original descriptions or the literature.

# Theropoda I, Avialae, Theropoda II — write units (2026-11-29)

Done: 6 entries, 5 names to excluded.yaml, 6 to not_written.yaml (docs/DECISIONS.md, same date). Images: triage page.
Open:
- Eodromaeus, Chilesaurus and Tromerosaurus have no PBDB record in the harvests: ages and formations come from Wikipedia.
- Qinornis is Paleocene: if it proves a neornithine, it moves to an Aves volume.

# Ornithischia — the four write units (2026-11-29)

Done: 10 entries, 5 names to excluded.yaml, 6 to not_written.yaml (docs/DECISIONS.md, same date). Images: triage page.
Open:
- Zhongyuansaurus (2 PBDB occurrences) and Denversaurus (16) have no occurrence rows in the harvests, so no formations;
  Koutalisaurus has no PBDB occurrence (Tremp, Spain); Minmi's Bungil Formation is new.
- Zhongyuansaurus junchangi (2025) is not in PBDB: add it with its authority from the 2025 paper.
- Iguanodon still lists the Camarillas Formation occurrences, which may belong to Paulodon galvensis.
- Paulodon is a 2025 split that paleontologists have questioned; keep an eye on it.

# Sauropodomorpha — unit write-sauropodomorpha-01 (2026-11-29)

Done: 18 genus entries, 6 names to `excluded.yaml`, 6 to `data/census/not_written.yaml` (docs/DECISIONS.md, same date).
Open:
- Images: none of the 18 has images yet; their Commons candidates are on the triage page (volume sauropodomorpha).
- Qianlong is a thin draft from PBDB and the title of Han et al. (2023); its Wikipedia page was not reached.
- Zigongosaurus has no PBDB occurrence and no formation; Dyslocosaurus's age and identity are disputed (possible chimera).
- Jichuanlong and Wudinglong: backbone nodes removed (no source), see docs/DECISIONS.md.

# Pseudosuchia — unit write-pseudosuchia-01 (2026-11-29)

Done: Dollosuchus, Ferganosuchus, Langstonia, Symptosuchus written (thin or partial, no images on Commons); 10 names to
`excluded.yaml`, 10 to `data/census/not_written.yaml` (see docs/DECISIONS.md, same date).
Open:
- Dollosuchus (Bracklesham Beds), Ferganosuchus and Symptosuchus have no PBDB occurrence and no formation; Langstonia now
  has Villavieja (Colombia) besides the uncertain Pebas record. Images for the four: triage page (volume pseudosuchia).
- Five junior synonyms rest only on Wikipedia redirects (Caimanosuchus, Eocenosuchus, Isselosaurus, Rhabdosaurus,
  Baroqueosuchus); a literature reference would make them firmer.
- Crocodileimus and Domicosuchus: backbone nodes removed (no source), see docs/DECISIONS.md.

# Next steps — Aves IV (Telluraves without Passeriformes)

Done (2026-11-29): census, harvest (PBDB, Catalogue of Life, Wikipedia-only genera, papers), clade sources; 41 clade entries; 333 genus
drafts (thin drafts from PBDB and Catalogue of Life data, marked in curation.notes), 21 of them cariamiforms harvested with Aves III
(PBDB keeps them in Gruiformes); excluded.yaml (17 PBDB synonyms); tree changes in docs/TREE_REVIEW.md. The backbone node Passeriformes
now hangs from Psittacopasserae. Images, silhouettes and palaeo-positions come from media-fetch.yml. This branch is stacked on the
Aves III branch.

Pending genera:
- No type species in the sources, not written: Actenoides Aegolius Agapornis Alexandrinus Alisterus Anodorhynchus Anthracoceros Apaloderma Ara Aratinga Astur Atelornis Aulacorhynchus Aviceda Bolborhynchus Brachygalba Brachypteracias Bubo Bucorvus Buteogallus Cacatua Caloramphus Calyptorhynchus Campethera Capito Caracara Cariama Celeus Ceyx Chalcopsitta Charmosyna Chloroceryle Chondrohierax Circus Clanga Conuropsis Coracopsis Corythornis Cyanoliseus Cyanoramphus Dacelo Dendrocoptes Dendropicos Dinopium Dryobates Dynamopterus Eclectus Elanus Electron Eos Eostrix Eubucco Eupsittula Falco Garganoaetus Glaucidium Glossopsitta Grallistrix Gymnobucco Gymnogyps Gyps Gypsornis Halcyon Haliaeetus Haliastur Harpactes Harpagus Horizocerus Idiornis Ketupa Leptodon Lophoceros Lophopsittacus Lophospiza Loriculus Megaceryle Megascops Meiglyptes Melierax Merops Micrastur Microhierax Micropsitta Microspizias Milvago Monasa Morphnus Myiopsitta Necrobyas Nelepsittacus Nestor Ninox Northiella Palaeoborus Palaeotodus Pandion Parabuteo Pardipicus Parvipsitta Pelargopsis Pernis Pezoporus Phalcoboenus Phodilus Phoeniculus Piculus Pionites Platycercus Pogoniulus Poicephalus Polihierax Polytelis Primocolius Prioniturus Pristineanis Proictinia Promilio Prosopeia Prosybris Protostrix Psephotellus Pseudastur Pseudeos Psilopsiagon Psilopterus Psittacara Psittacella Psittaculirostris Psittinus Pteroglossus Pulchrapollia Pulsatrix Pyrilia Pyrrhura Rhabdotorrhinus Rhinopomastus Rhynchopsitta Sarcoramphus Saudareos Semnornis Sphyrapicus Stactolaema Strix Surnia Talantatos Tanygnathus Tanysiptera Todiramphus Tricholaema Trogon Tyto Vini Yungipicus Zanda.
- No age in PBDB: Alasio Ameghinia Archaeopsittacus Arikarornis Avolatavis Badrostes Basityto Calohierax Cathartidarum Conurus Diatopornis Falconidarum Gigantohierax Homalopus Intulula Lagopterus Limnatornis Liornis Masillacolius Miocariama Mioglaux Neanis Necrastur Noriegavis Oblitavis Occitaniavis Palaeohierax Palaeopicus Palaeoplancus Palaeornis Palaetus Paracoracias Paratrogon Pelargopappus Protornis Selenornis Similiornis Sylphornis Taphetus Tapinopus Ueekenkcoracias Uroaetus Vulturidarum Xenopsitta.
- No species with an authority in PBDB or COL: Aquifavus Baza Ceophloeus Cryptoglaux Diatropornis Hypomorphnus Nocturnavis Oligosylphe Oscaravis Pliopicus Speotyto.
- Wikipedia-only genera (census), not yet written: Aizenogyps Brasilogyps Eschatornis Gobicathartes Jacamatia Khwenena Masillaraptor
  Masillatrogon Messelirrisor Mioaetus Miocoracias Namapsitta Pleistovultur Psilopterus Ukugyps Yarquen Ypresicolius, and living
  genera without a type species in the sources (Actenoides, Capito, Monasa, Pulsatrix, Tricholaema…).
- Badiostes and Thegornis: authority taken from the PBDB primary reference (Ameghino 1894), to check.
- Wikipedia categories that do not exist (census): Telluraves, Leptosomiformes.

Open questions for the owner:
- Halcyornithidae and the messelasturids sit in Psittacopasserae (PBDB: Psittaciformes), as the cited revision treats them as close to
  both parrots and passerines.

To do: rewrite the summaries, holotype, material and biology from the sources (batches of 20–30 per clade); triage page for aves4.

# Next steps — Aves III (pigeons, cuckoos, nightbirds, rails and relatives)

Done (2026-11-29): census, harvest (PBDB, Catalogue of Life, Wikipedia-only genera, papers), clade sources; 30 clade entries; 296 genus
drafts (thin drafts from PBDB and Catalogue of Life data, marked in curation.notes; living genera list the COL living species plus the
PBDB fossil species); excluded.yaml (PBDB synonyms); tree changes in docs/TREE_REVIEW.md. Images, silhouettes and palaeo-positions
come from media-fetch.yml. The volume has seven top clades placed directly in Neoaves (`root` is a list, docs/DECISIONS.md).

Pending genera:
- No type species in the sources (taxobox missing or naming a species COL does not list in the genus), not written: Aegotheles Aerodramus Aeronautes Alectroenas Aletornis Alopecoenas Amazilia Anthocephala Anthracothorax Anthropoides Antigone Antrostomus Aptornis Apus Aramides Aramus Archaeotrogon Archilochus Augastes Balearica Basilinna Belgirallus Cacomantis Calliphlox Caloenas Calothorax Campylopterus Centropus Chaetura Chalcites Chalcophaps Chlamydotis Chlorestes Chlorostilbon Chordeiles Coccycua Colibri Columba Columbina Coua Crinifer Cypsiurus Didunculus Doryfera Dryolimnas Ducula Elliotomyia Eriocnemis Eudynamys Eulampis Eupodotis Eurostopodus Florisuga Gallicolumba Gallinula Gallirallus Geococcyx Geopelia Geotrygon Glaucis Goura Grus Gymnocrex Heliomaster Hemiprocne Heterotetrax Hirundapus Hydropsalis Hypotaenidia Latipons Lesbia Leucolia Leucosarcia Lewinia Ludiortyx Lurocalis Menelikornis Mentocrex Metallura Musophaga Mustelirallus Neotis Nesoenas Nesophlox Nyctidromus Ocreatus Oreotrochilus Oxypogon Palaeogrus Pampa Pampusana Paraclaravis Pardirallus Phaethornis Phapitreron Phaps Podargus Podilymbus Poliocephalus Polytmus Procypseloides Quercyrallus Reinwardtoena Rollandia Rufirallus Sarothrura Saucerottia Sephanoides Spilopelia Stephanoxis Streptopelia Systellura Tachybaptus Thalurania Threnetes Topaza Turtur Urosticte Zapornia Zenaida Zentrygon.
- No age in PBDB (fossil genera with no dated occurrence): Arenicolumba Asiavis Capellirallus Creccoides Didus Dynamopteryx Fulicaletornis Gerandia Gnotornis Homopelia Itardiornis Jungornis Lithophaps Microtribonyx Miofulica Miootis Namibiavis Necrornis Nesolimnas Nesophalaris Palaeoaramides Palaeolimnas Palescyvus Pediorallus Phoeniconotius Pliogrus Primophaps Promusophaga Protogrus Quipollornis Rallicrex Rupelrallus Scaniacypselus Sonogrus Tiliornis Veflintornis Xenorhynchopsis.
- No species with an authority in PBDB or COL: Adelalopus Anisolornis Atlantisia Neococcyx Youngornis.
- Wikipedia-only genera (census), not yet written (need manual age and species): Baselrallus Chambicuculus Diargyria Hunucornis
  Leakeyornis Litorallus Macrodipteryx Minggangia Miodytes Nahmavis Palaeogeranos Papulavis Priscaweka Ramosomyia Shargaotis Songzia
  Tongoenas, and living genera such as Calothorax, Coccycua, Hydropsalis, Lurocalis, Nyctidromus (COL/Wikipedia without type species).
- Geranoididae (Geranoides, Paragrus, Palaeophasianus…) and Eonessa, left out of Aves I, are still not in any volume.
- Wikipedia categories that do not exist (census): Pterocliformes (Pteroclidiformes), Mesitornithiformes, Strisores, Trochilidae
  (Hummingbirds), Eurypygiformes — fix in data/census/sources.yaml before the next census.

To do: rewrite the summaries, holotype, material and biology from the Wikipedia revisions and the literature (batches of 20–30 per
clade); run the triage page for aves3 (images were chosen from file names).

# Next steps — Aves II (waterbirds and shorebirds)

Done (2026-11-28): census, harvest, clade sources; 28 clade entries; 277 genus drafts. Because of the size of the volume, every genus
summary is a thin first draft written from PBDB data (family, age, countries): the cited Wikipedia revision (kept as a source when it is
about the genus) has not yet been read for the text, holotype and biology say "Not given in the sources used", and images were chosen
from Commons file names. excluded.yaml: PBDB synonyms.

Pending genera:
- Added 2026-11-28 with the Catalogue of Life supplement (living genera, COL authority/species, iNaturalist photos): Balaeniceps
  Calherodius Calonectris Eudocimus Fregata Hoploxypterus Hydrophasianus Ichthyaetus Leucophaeus Microcarbo Onychoprion Oroanassa
  Phaetusa Rhinoptilus Thalasseus. Type species of Calonectris, Eudocimus, Fregata, Microcarbo, Onychoprion, Rhinoptilus, Thalasseus,
  Leucophaeus and Ichthyaetus were filled from general knowledge (curation notes): check them.
- Still no type species in the sources (COL gives authority and species, not the type species), not written: Archaeospheniscus Ardenna
  Arthrodytes Belonopterus Blasipus Chlidonias Coenocorypha Colymboides Copepteryx Esacus Fregetta Heteroscelus Hydrobates Ibidorhynchus
  Kashinia Leucocarbo Limicorallus Macrorhamphus Miopelecanus Nambashag Nautilornis Nectornis Nupharanassa Oceanodroma Oligocorax
  Paractitis Paraptenodytes Pelidna Phalaropus Philohela Phoebastria Precursor Pseudobulweria Sternalara Sula Telmatornis Totanus
  Tryngites Villetus Xenorhynchus.
- No PBDB occurrence or family outside the volume: see the pending list of work/mkbatch.py output (Ardeacites, Botaurites, Empeirodytes,
  Mioglareola, Scopus, Stercorarius…).
- Living genera without a fossil record: now harvested from the Catalogue of Life (col_living.json); most still to be written.

To do: rewrite the summaries, holotype, material and biology of each genus from its Wikipedia revision and the literature (batches of
20–30 per clade); check the type species filled from general knowledge.

# Next steps — Aves I (Palaeognathae and Galloanserae)

Done (2026-11-28): census, harvest, clade sources; 27 clade entries; 226 genus drafts (living genera with `extant: true`; thin drafts from
PBDB alone for genera without a Wikipedia page, marked in curation.notes); excluded.yaml (40 synonyms); tree changes in
docs/TREE_REVIEW.md. Images, silhouettes and palaeo-positions come from media-fetch.yml.

Pending genera:
- No type species found in the sources (or no authority), not written: Argillipes Bambusicola Bucephala Caccabis Callipepla Callonetta Chaulelasmus Chauna Chloephaga Crypturellus Cyanochen Cygnopterus Cygnus Dendrocygna Emeus Emuarius Eoneornis Erismatura Euryanas Euryapteryx Eutelornis Francolinus Loxornis Manuherikia Marila Nettapus Nettion Nothocercus Nyroca Odontophorus Olar Oressochen Ortalis Oxyura Palaeocryptonyx Palaeortyx Paracygnopterus Paraortyx Parapavo Pediocaetes Pinpanetta Pliogallus Pternistis Querquedula Syrmaticus Tachyeres Taoperdix Tinamisornis.
- No PBDB occurrence (fossil genera): Ameripodius, Aminornis, Anserobranta, Archaealectrornis, Archaeophasianus, Chenornis, Cygnanser,
  Cygnavus, Ergilornis, Metapteryx, Miogallus, Percolinus, Pirortyx, Pleistoanser, Proceriavis, Pseudapteryx, Ptenornis, Quercymegapodius,
  Roveretornis, Schaubortyx, Teleornis, Tirarinetta.
- Wikipedia-only genera (46, census): Asteriornis, Garganornis, Centuriavis, Agelastes, Arborophila, Guttera… — need manual age and
  species data.
- Living genera that PBDB does not list (no fossil record) are not in the harvest at all: a source for the full list of living genera
  (e.g. the IOC World Bird List) has to be chosen by the owner.

Open questions for the owner:
- The volume is the root of the crown group (Aves); Neoaves volumes will attach to Neognathae.
- Many type species are filled from general knowledge (type_species_note says so): check.

# Next steps — Avialae (Mesozoic birds outside the crown)

Done (2026-11-27): census, scope (one volume, no crown birds, no form taxa), harvest, clade sources; 21 clade entries; 200 genus
entries (drafts, `origin: ai-draft`, images chosen automatically from file names); `excluded.yaml` (22 names: 17 synonyms, 4 PBDB
nomina dubia, Archaeoraptor); tree changes in docs/TREE_REVIEW.md. Images, silhouettes and palaeo-positions come from media-fetch.yml.

Pending genera (not written):
- No usable source in the harvest: Crateropteryx, Platanavis (no Wikipedia page), Proornis (page redirects to the Sinuiju Formation).
- Crown or probable crown birds, for the Aves volumes: see docs/TREE_REVIEW.md (2026-11-27).
- Qianshanornis and Qinornis (Paleocene) are outside the volume; Camptodontus is the preoccupied name of Camptodontornis (not listed).

Open questions for the owner:
- Possible synonyms kept as entries: Wellnhoferia (Archaeopteryx?), Boluochia (Longipteryx?), Cuspirostrisornis (Cathayornis?),
  Vescornis/Jibeinia, Omnivoropteryx (Sapeornis?); Cerebavis and the feather taxa Ilerdopteryx, Praeornis, Cretaaviculus as nomina dubia?
- Archaeopteryx species: only A. lithographica and A. albersdoerferi kept (PBDB also lists bavarica, macrura, oweni).
- Many entries say "Not given in the sources used" or "number in <original paper>": they need the primary paper (papers.json).
- Run the triage page for avialae: images were picked from file names without a visual check.

# Next steps — Theropoda II

Done (2026-11-27): census (3 runs, base `Maniraptora^Aves^Avialae,Alvarezsauroidea,Therizinosauria`); harvest with scientific
articles (`papers.json`, `oa_figures.json`) and a Wikipedia retry; volume skeleton; 15 clade entries; 193 genus entries (drafts,
`origin: ai-draft`); `excluded.yaml` (Epidendrosaurus, Geminiraptor); 93 backbone genus nodes replaced; docs (TREE_REVIEW, DECISIONS).

Pending genera (not in the PBDB harvest base, or no usable source):
- In the backbone without an entry: Aorun, Infernogallus, Aurornis, Norellraptor.
- Found by the census only on Wikipedia, non-avian, to be checked and harvested by name: Dinevenator, Kank, Manipulonyx (2025–2026),
  Fujianvenator, Shishugounykus, Ojoraptorsaurus, Dalianraptor, Koparion, Kakuru, Bradycneme, Heptasteornis, Ornithodesmus.
  `harvest.py` only harvests PBDB names: a `--names` option for extra genera would be the next step.
- Tiantaisaurus: PBDB valid, but its English Wikipedia entry is the list of informally named dinosaurs; no other source harvested.
- Not entries: Ingenia and Nemegtia (PBDB lists them without species; preoccupied names replaced by Ajancingenia/Heyuannia and
  Nemegtomaia), Shuuvuia (misspelling of Shuvuuia).

Open questions for the owner:
- Tooth taxa kept as incertae sedis with a curation note (Paronychodon, Zapsalis, Richardoestesia, Pectinodon): keep or move to
  `excluded.yaml` as nomina dubia?
- Possible synonyms kept as separate entries: Eosinopteryx and Serikornis (Anchiornis?), Neuquenraptor (Unenlagia?), Balaur
  (Elopteryx?), Stenonychosaurus/Latenivenatrix/Troodon.
- Falcarius suarezarum (ex Geminiraptor) is not yet in the PBDB species list of Falcarius.
- Images were chosen from file names and descriptions without a contact-sheet check: run the triage page for theropoda2.
- Many entries say "Not given in the sources used" or carry a "check" note: they need the primary paper (now listed in papers.json).

# Next steps — Theropoda I (earlier)

Done: volume skeleton; 36 clade entries; 254 genus entries (drafts, `origin: ai-draft`); `excluded.yaml` (29 names: 9 chosen by hand, 20 PBDB
synonyms); backbone cleaned; docs. Images for the entries are fetched by `media-fetch.yml` (see the PR).

Pending genera (no usable source in the harvest, to be checked by hand): Altispinax (PBDB has no species or occurrence), Teihivenator
(its English Wikipedia page is the list of informally named dinosaurs), Lepidocheirosaurus (harvested page is Kulindadromeus),
Ornithomimidorum (no page, no occurrence). Kol and Ngexisaurus are in `excluded.yaml` for the same reason and can be revisited.

Open questions for the owner:
- Should the harvest also download scientific papers (Europe PMC, Crossref, OpenAlex → `data/raw/<volume>/papers.json`)? Proposal: a
  `--papers` option in `scripts/fetch/harvest.py`, as a separate commit.
- Genera whose validity is doubtful and may belong in `excluded.yaml`: Saurophaganax (chimeric), Protathlitis, Shuangbaisaurus (possible
  synonym of Sinosaurus), Sigilmassasaurus, Nanotyrannus (debated).
- Images were chosen from the harvest suggestions without a contact-sheet check for most genera; run the triage page on them.
- Many entries have "Not given in the sources used" in holotype, material or biology: they need the primary paper.

## Added 2026-11-27 (Wikipedia-recognised genera)
Written: Infernogallus, Aorun, Norellraptor, Dinevenator, Kank, Manipulonyx, Fujianvenator, Shishugounykus, Koparion, Bradycneme, Ornithodesmus.
Excluded: Aurornis (synonym of Anchiornis), Heptasteornis, Ojoraptorsaurus, Dalianraptor, Kakuru, Tiantaisaurus.
Open: no images yet (triage page); Shishugounykus holotype/material/biology from Qin et al. 2019; Chure 1994 for Koparion; Nanyuan and Sânpetru
formations need entries (Fujianvenator, Bradycneme have none); Bradycneme may be a synonym of Elopteryx (Stoicescu et al. 2024); check Xenovenator for robustus.

## Added 2026-12-04 (Archosauromorpha, Archosauriformes, Avemetatarsalia I and Herrerasauria volumes)
Written from the harvest `data/raw/archosauromorpha` (census of 2026-12-03); the 674 turtle genera of the same harvest are the Testudinata volume (its own pull request).
All 227 non-turtle genera have an entry; most prose fields (holotype, material, biology, size) are pending and carry PENDING curation notes.
Open for the owner:
- Asilisaurus, Sacisaurus (Silesauridae) and Mystriosuchus, Protome (Parasuchidae) written on 2026-12-05 from the merge run 2 of
  atlas.yml. PBDB keeps them outside the harvest base, so their ages, species and formations come from the cited Wikipedia revisions:
  check them against PBDB; Mystriosuchus has no formation yet.
- Eunotosaurus (requested 2026-12-05 for Pantestudines) was not written: the cited revision (1388163941) reports several studies
  that place it among millerettid stem-reptiles rather than with turtles (its affinities are disputed), so it does not belong in this
  volume. It waits for a volume or backbone node outside Archosauromorpha (Parareptilia / stem reptiles).
- Genera of uncertain position sit directly in Archosauromorpha, Archosauriformes and Avemetatarsalia as incertae sedis (the three working
  groups were removed on 2026-12-04, rule T1); move each into a clade as a recent phylogeny places it (Ezcurra 2016, Nesbitt et al. 2015,
  Kammerer et al. 2015 are the studies the cited Wikipedia revisions follow).
- Doubtful genera written because Wikipedia recognises them while PBDB calls them nomina dubia: Gwyneddosaurus, Picrodon, Tsylmosuchus, Wangisuchus, Gamosaurus, Jaikosuchus
  (the last two are PBDB synonyms of Chasmatosuchus); check each against recent literature (M1).
- Ancistrodon (age Ypresian in PBDB, no Wikipedia text), Soumyasaurus and Rewasaurus (no Wikipedia text): placement and age are pending.
- Clade texts were written from the cited Wikipedia revisions; Teraterpetidae has no article and needs a literature source.

## Data quality, nightly pass of 2026-12-14

Done: map images removed from the genus entries; unrelated pictures, homonym silhouettes and wrong English Wikipedia citations
removed where found.

Still open:
- **Homonym pictures.** Genera whose name is also a plant, person, place or thing (mostly living birds) took pictures from the
  Commons category of that other subject. The pass found them by file type and by wrong article; photographs filed as JPEG in
  other entries were not all looked at. Check living genera whose image file names mention neither the genus nor a species.
- **Silhouettes.** Only silhouettes whose `depicts` differs from the genus name were checked; one of the same name can still be a
  homonym. The harvest scripts should reject matches outside the genus's class.
- **Harvest.** `harvest.py` accepts disambiguation pages and homonym articles; it should verify the page is about the genus.
- **Calliope (aves7), Triglyphus (synapsida2).** The only cited source was the wrong article: find a source or move the name out.
- **Caccabis (aves1).** Not written: PBDB lists it, but it is commonly treated as a synonym of *Alectoris*; no source for that
  was verified.
- **Abelisaurids.** Majungasaurinae (Tortosa 2014) has no clade entry; its genera sit directly in Abelisauridae.
- **Theropoda I.** Kurupi, Niebla and Thanos: the harvested Wikipedia page is another subject; rewrite from the naming papers.
  Quilmesaurus may be a nomen dubium (M1).
- **Maps.** Removed: every map found among files named as maps or ranges and among PNG/SVG/GIF `photo` and `fossil` images.
  Not checked: JPEG maps with neutral file names, and PNG images of kind `life` or `skeletal`.

## Carnivora volume (2026-12-16, overnight)

- 728 genus entries written **from the data alone** (`draft_genera.py fill`): authority, ages, species, formations, sources, up
  to six suggested images (unreviewed) and silhouettes; summary, size, holotype, material and biology are PENDING. Next:
  rewrite the famous and unusual genera first (registry NEXT), and run gbif.yml for the distribution of the 151 living genera.
- Scope: crown Carnivora with the stem carnivoramorphs (viverravids, "miacids"); hyaenodonts and oxyaenids stay in the tree
  outline under Pan-Carnivora. PBDB junior synonyms whose senior genus has an entry are in `excluded.yaml` (185).
- Doubtful (GBIF only; check and add with `"extra"`): Aecnocyon, Bestiopeda, Borocyon, Cams, Dormaalocyon, Neovulpavus,
  Pararctotherium, Paratriisodon, Protictoides, Remiculus. *Dormaalocyon* stays as a tree-outline node in Carnivoramorpha.
- Placement: subfamilies of Felidae, Canidae, Ursidae and Nimravidae from PBDB tribes and subfamilies; *Panthera* and
  *Neofelis* in Pantherinae; other genera with only a family stay at family level. "Miacids" in Carnivoramorpha incertae
  sedis; PBDB Aeluroidea/Feloidea genera without family in Feliformia incertae sedis; Mustelida genera without family in
  Arctoidea incertae sedis; Subparictidae and Palaeogalidae genera incertae sedis. Barbourofelines are a subfamily of
  Nimravidae (PBDB: family); amphicyonids a caniform family (PBDB: a subfamily of Canidae).
- PBDB species without an authority year left out: *Felis youngi* Pei (curation note).

## Nightly pass of 2026-12-15

- **Maps.** 23 more removed (JPEG and PNG of the two newest volumes, range maps filed as life restorations). The check used
  file names and colour-filtered contact sheets, so a black-and-white map with a neutral name could remain.
- **Morenocetus_001** (cross-section and site photographs, no specimen): not a map, left in; owner to decide.
- **Kayentavenator.** Ezcurra (2012, 2017) treats it as Megapnosaurus kayentakatae: move to excluded.yaml? (owner).
- **Still thin in theropoda1-01:** Kurupi, Niebla, Thanos (wrong harvested page), Becklespinax, Pandoravenator, Saurophaganax
  (validity doubtful). Symptosuchus has no further source in the raw data.
- **Spotlight:** 684 genera still to score (Perissodactyla and Cetacea).

## Artiodactyla volume (2026-12-16, overnight)

- 888 genus entries written **from the data alone** (`draft_genera.py fill`): authority, ages, species, formations, sources, up
  to six suggested images (unreviewed) and silhouettes; summary, size, holotype, material and biology are PENDING. Next:
  rewrite the famous and unusual genera first (registry NEXT), and run gbif.yml for the distribution of the 114 living genera.
- Not written: *Babirusa* (vernacular spelling of *Babyrousa*) and *Blastoceros* (spelling of *Blastocerus*), in
  `data/census/not_written.yaml`. PBDB junior synonyms whose senior genus has an entry are in `excluded.yaml`.
- Doubtful (GBIF only; check and add with `"extra"`): Andrewsarchus, Eostyloceros, Harana, Jamous, Lophiochoerus,
  Nemorhaedus, Scontromeryx. *Andrewsarchus* and six other old backbone genus nodes (Bothriogenys — flagged as a form taxon
  by PBDB —, Shansitherium, Passalites, Andinocervus, Duboisia, Nilgiritragus) stay as tree-outline nodes in the volume clades.
- Placement: genera with only a family in PBDB stay at family level (many bovids and cervids); subfamilies of Bovidae
  follow PBDB's broad Antilopinae (hartebeests, reedbucks, duikers, impala inside it) and Caprinae. Families not used as
  clades (Homacodontidae, Leptochoeridae, Tapirulidae, Robiacinidae, Gelocidae, Lophiomerycidae, Praetragulidae,
  Bachitheriidae, Andegamerycidae, Hypisodontidae, Lagomerycidae, Hoplitomerycidae) sit in the nearest clade incertae sedis;
  anthracotheres sit directly in Whippomorpha. Open question: Protoceratidae and Dromomerycidae kept at their broad level.
- The Cetacea volume now attaches to the volume clade Whippomorpha (was the backbone node `artiodactyla__whippomorpha`).

## Vernacular and non-taxon names removed (2026-12-16, owner)

- Wikipedia-only names written by the Artiodactyla and Carnivora fills that are not genera: vernacular titles (Camel,
  Gazelle, Reedbuck, Warthog, Wildebeest, Genet, Marten, Tayra, Weasel), tribe/subtribe names (Tragelaphini, Bubalina),
  medical or parasite articles (Candidiasis, Thelaziasis, Dictyocaulus), a subgenus (Adenota) and two names with no
  readable page (Garobunodon, Palaeopanthera): in `data/census/not_written.yaml`.
- Junior synonyms moved to `excluded.yaml`: Catoblepas (Connochaetes), Lyncus (Lynx), Putorius (Mustela; authority not in
  the harvested data — to fill), and in Afrotheria Mastodon (Mammut) and Hyrax (Procavia), whose Wikipedia articles are
  about the vernacular names.
- Kept after checking: Anthracohyus (synonymy with Anthracotherium rejected by Lihoreau and Ducrocq 2007), Cephalophorus
  (recognised by Burgin et al. 2025), Pudella and Subulo (recent revisions of the brocket deer and pudus).
- Check of the other volumes: only Mastodon and Hyrax were vernacular among their Wikipedia-only genera.

## Chiroptera volume (2026-12-17, overnight)

- 335 genus entries (240 living, 95 extinct) written **from the data alone** (`draft_genera.py fill`): authority, ages,
  species, formations, sources, up to six suggested images (unreviewed) and silhouettes; summary, size, holotype, material and
  biology are PENDING. Next: rewrite the famous and unusual genera first (registry NEXT), and run gbif.yml for the
  distribution of the living genera. 149 suggested images that were range maps (file name or Commons description) were
  dropped before writing.
- Scope: all bats, one volume; 33 clades. Yinpterochiroptera (Pteropodidae, Rhinolophoidea) and Yangochiroptera
  (Emballonuroidea, Noctilionoidea, Vespertilionoidea); the Eocene stem families (Onychonycteridae, Icaronycteridae,
  Archaeonycteridae, Palaeochiropterygidae) and Philisidae directly in Chiroptera; Myzopodidae directly in Yangochiroptera
  (superfamily disputed). Mormoopidae in Noctilionoidea and Miniopteridae in Vespertilionoidea (literature; PBDB puts both
  directly in Yangochiroptera). Rhinonycteridae as a family (Cloeotis, Triaenops, Paratriaenops, Rhinonicteris and the
  fossil genera PBDB files as subtribe Rhinonycterina of Hipposideridae). Families of one or two fossil genera without a
  PBDB record or a Wikipedia article (Hassianycterididae, Tanzanycterididae, Aegyptonycteridae, Necromantidae) are not
  clades: their genera sit in Chiroptera incertae sedis (14 genera in all). Phyllostomid, pteropodid and vespertilionid
  subfamilies are not used yet (PBDB gives only the family for most genera).
- Not written: nine parasite genera picked up from bat categories of Wikipedia (mites, bat flies, apicomplexans) and
  *Rhinonycteris* (spelling of *Rhinonicteris*; its one Miocene PBDB occurrence should move to *Rhinonicteris*), in
  `data/census/not_written.yaml`. PBDB junior synonyms whose senior genus has an entry are in `excluded.yaml` (10).
- *Myotis*: PBDB gives no family and the harvested Wikipedia page was empty; placed in Vespertilionidae (check, add the
  Wikipedia revision).
- Doubtful (GBIF only; check and add with `"extra"`): Phasmatonycteris, Propotto, Pseudorhinolophus, Quinetia,
  Rhyneptesicus, Speonycteris (the other six are misspellings). *Baerus*, an old backbone genus node, stays as a
  tree-outline node in Chiroptera.
- Wikipedia: 16 vernacular category names did not exist (Category:Horseshoe bats, Vesper bats…); 265 genus articles were
  still found through the others. Fix `sources.yaml` before a census re-run.

## Eulipotyphla volume (2026-12-17, overnight)

- 324 genus entries (60 living, 264 extinct) written **from the data alone** (`draft_genera.py fill`): authority, ages,
  species, formations, sources, up to six suggested images (unreviewed) and silhouettes; summary, size, holotype, material and
  biology are PENDING. Next: rewrite the famous and unusual genera first (registry NEXT), and run gbif.yml for the
  distribution of the living genera. 100 suggested range-map images were dropped.
- Scope: hedgehogs and gymnures, shrews, moles and desmans, solenodons, nesophontids and the extinct families PBDB keeps in
  the order; 27 clades. Soricomorpha (paraphyletic) and Erinaceomorpha (merged into the order) are not used. Subfamilies
  from PBDB subfamilies and tribes: Erinaceinae, Galericinae (PBDB Hylomyinae genera stay at family level), Brachyericinae;
  Soricinae, Crocidurinae, Heterosoricinae, Crocidosoricinae, Limnoecinae (Allosoricini, Oligosoricini, Scutisoricini and
  Soricolestinae genera at family level); Talpinae (with the desmans, following the cited revision; PBDB: Desmaninae) and
  Uropsilinae; New World moles (Scalopini, Condylurini) at family level until Scalopinae gets an entry.
- Families without an entry (Changlelestidae, Vastanidae, Chambelestidae, PBDB "Erinaceoidae") and genera with no family:
  Eulipotyphla incertae sedis (22 genera). Nyctitheriidae and the apternodontid–geolabidid families sit directly in the
  order; their affinities are debated.
- **Amphilemurids** (PBDB: Macroscelidea; Hooker and Russell 2012) were held in `not_written.yaml` by the Afrotheria volume
  for a later placental volume; the cited Amphilemuridae revision puts them at the base of Eulipotyphla, so ten genera were
  released and harvested here (merge run 3). Adapisorex and the louisinids/apheliscids stay in not_written (Afrotheria).
- **Pantolestids** (24 genera): PBDB lists them under Eulipotyphla, but they belong to the order Pantolesta; in
  `not_written.yaml` (other volume) for a later volume with the rest of Ferae (pangolins, palaeanodonts, hyaenodonts,
  oxyaenids).
- Corrected flags: *Macrocranion* (living in the data; an Eocene genus) and *Nesophontes* (historically extinct) are not
  living.
- PBDB junior synonyms whose senior genus has an entry are in `excluded.yaml` (87, *Desman* included). Living genera that
  PBDB sinks but the Catalogue of Life and Wikipedia accept (Atopogale, Congosorex, Euroscaptor, Neohylomys, Neotetracus,
  Paraechinus) are written, with the disagreement in their notes.
- GBIF has no backbone taxon Eulipotyphla (doubtful names were not checked against GBIF); 18 Wikipedia category names did
  not exist. Fix `sources.yaml` (families or orders as clades) before a census re-run.

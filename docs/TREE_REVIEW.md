# Tree review — 2026-11-16

Review of `data/tree/backbone.json` against current taxonomy (owner request). Method: every tree name was looked up in the
Paleobiology Database (`data/raw/tree/pbdb_lineage_2026-11-16.json`: accepted name, rank and full parent chain) and its
PBDB placement compared with the tree. Where PBDB and the tree disagree, the change was made only when PBDB agrees with
recent literature (Wikipedia revisions cited in the clade entries and their references); otherwise the tree was kept and
the case is listed under "Kept against PBDB". Informal groupings ("Basal X", "Uncertain position", "Unidentified") and
nodes pooling several families ("X and Y", "X and relatives") were removed: their members now sit directly in the real
clade above, genera from "uncertain position" groups carry the note *incertae sedis within X*, and genera whose PBDB
family was missing from the tree went into that family (added when at least two genera share it). Rule **T1** of the
validator keeps such groupings from coming back.

Result: 4,046 → 3,965 backbone nodes; 99 groupings removed, 21 families added.

## Groupings dissolved (99)

<details><summary>Show all</summary>

- Uncertain position removed — in Eurylaimides; informal grouping
- Basal felids removed — in Felidae; informal grouping
- Ursavini and relatives removed — in Ursidae; informal grouping
- Basal Pinnipedimorpha removed — in Pinnipedimorpha; informal grouping
- Basal arctoids removed — in Caniformia; informal grouping
- Basal Cervidae removed — in Cervidae; informal grouping
- Giant rodents (Dinomyidae and Neoepiblemidae) removed — in Caviomorpha; informal grouping
- Cuniculidae and Dasyproctidae removed — in Caviomorpha; grouping of several families, not a clade
- Toothed mysticetes removed — in Mysticeti; informal grouping
- Basal Chaeomysticeti removed — in Mysticeti; informal grouping
- Cetotheriidae and relatives removed — in Mysticeti; informal grouping
- Basal odontocetes removed — in Odontoceti; informal grouping
- Hyracodontidae and Paraceratheriidae removed — in Rhinocerotoidea; grouping of several families, not a clade
- Basal hominoids removed — in Catarrhini; informal grouping
- Petromuridae and Thryonomyidae removed — in Hystricomorpha; grouping of several families, not a clade
- Basal Oviraptorosauria removed — in Oviraptorosauria; informal grouping
- Basal Carnivoramorpha removed — in Pan-Carnivora; informal grouping
- Basal Tapiromorpha removed — in Perissodactyla; informal grouping
- Basal ruminants removed — in Ruminantia; informal grouping
- Basal Simiiformes removed — in Haplorhini; informal grouping
- Basal rodents removed — in Rodentia; informal grouping
- Basal coelurosaurs removed — in Compsognathidae; informal grouping
- Basal ornithomimosaurs removed — in Ornithomimosauria; informal grouping
- Intermediate tyrannosauroids removed — in Tyrannosauroidea; informal grouping
- Basal maniraptorans removed — in Maniraptora; informal grouping
- Gomphotheres and amebelodonts removed — in Elephantiformes; informal grouping
- Anthracobunidae and Cambaytheriidae removed — in Panperissodactyla; grouping of several families, not a clade
- Basal artiodactyls removed — in Artiodactyla; informal grouping
- Anoplotherioidea and relatives removed — in Artiodactyla; informal grouping
- Entelodontidae and relatives removed — in Artiodactyla; informal grouping
- Eocene bats removed — in Chiroptera; informal grouping
- Unidentified removed — in Chiroptera; informal grouping
- Fossil eulipotyphlans removed — in Eulipotyphla; informal grouping
- Zalambdalestidae and Anagalidae removed — in Anagaloidea; grouping of several families, not a clade
- Basal Crocodyloidea removed — in Crocodyloidea; informal grouping
- Basal Alligatoroidea removed — in Alligatoroidea; informal grouping
- Uncertain position removed — in Megalosauroidea; informal grouping
- Uncertain position removed — in Carnosauria; informal grouping
- Basal proboscideans removed — in Proboscidea; informal grouping
- Basal Paenungulata removed — in Paenungulata; informal grouping
- Uncertain position removed — in Cingulata; informal grouping
- Basal Megatherioidea removed — in Folivora; informal grouping
- Mesonychia, Arctocyonia and Periptychidae removed — in Eutheria; grouping of several families, not a clade
- Pantolesta and Pantodonta removed — in Eutheria; grouping of several families, not a clade
- Tillodontia and Taeniodonta removed — in Eutheria; grouping of several families, not a clade
- Anagaloidea and Leptictida removed — in Eutheria; grouping of several families, not a clade
- Basal ceratopsians removed — in Ceratopsia; informal grouping
- Basal Neoceratopsia removed — in Ceratopsia; informal grouping
- Basal Ceratopsoidea removed — in Ceratopsia; informal grouping
- Basal diplodocoids removed — in Diplodocoidea; informal grouping
- Basal camarasauromorphs removed — in Macronaria; informal grouping
- Basal Somphospondyli removed — in Macronaria; informal grouping
- Archaic eutherians (uncertain position) removed — in Eutheria; informal grouping
- Basal Metriorhynchoidea removed — in Metriorhynchoidea; informal grouping
- Basal eusuchians removed — in Eusuchia; informal grouping
- Early gavialoids removed — in Eusuchia; informal grouping
- Basal theropods (uncertain position) removed — in Neotheropoda; informal grouping
- Dilophosauridae and relatives removed — in Neotheropoda; informal grouping
- Basal sauropods removed — in Sauropoda; informal grouping
- Basal neornithischians removed — in Ornithopoda; informal grouping
- Ankylopollexia (non-hadrosaurs) removed — in Ornithopoda; informal grouping
- Basal Hadrosauroidea removed — in Ornithopoda; informal grouping
- Basal thyreophorans (outside Ankylosauria) removed — in Ankylosauria; informal grouping
- Basal ankylosaurs removed — in Ankylosauria; informal grouping
- Basal Cladotheria removed — in Trechnotheria; informal grouping
- Basal metatherians removed — in Metatheria; informal grouping
- Herpetotheriidae and Peradectidae removed — in Metatheria; grouping of several families, not a clade
- Basal and various notosuchians removed — in Notosuchia; informal grouping
- Advanced Ziphosuchia (Notosuchidae and Sphagesauridae) removed — in Notosuchia; informal grouping
- Other neosuchians removed — in Neosuchia; informal grouping
- Uncertain position (perhaps basal theropods) removed — in Herrerasauria; informal grouping
- Basal sauropodomorphs removed — in Sauropodomorpha; informal grouping
- Thecodontosauridae and relatives removed — in Sauropodomorpha; informal grouping
- Cynodonts and mammaliaforms removed — in Theriimorpha; informal grouping
- Various basal mammals removed — in Theriimorpha; informal grouping
- Basal monotremes removed — in Monotremata; informal grouping
- Basal pseudosuchians removed — in Pseudosuchia; informal grouping
- Position to be revised (Peirosauridae, a notosuchian) removed — in Pseudosuchia; informal grouping
- Basal poposauroids removed — in Poposauroidea; informal grouping
- Poposauridae and Shuvosauridae removed — in Poposauroidea; grouping of several families, not a clade
- Uncertain position removed — in Poposauroidea; informal grouping
- Basal loricatans removed — in Rauisuchia; informal grouping
- Erpetosuchidae and Gracilisuchidae removed — in Pseudosuchia; grouping of several families, not a clade
- Basal dinosauromorphs removed — in Avemetatarsalia; informal grouping
- Basal mammaliaforms removed — in Mammaliamorpha; informal grouping
- Colubroidea (uncertain position) removed — in Caenophidia; informal grouping
- Basal phytosaurs removed — in Phytosauria; informal grouping
- Basal cynodonts removed — in Cynodontia; informal grouping
- Jurassic squamates (uncertain position) removed — in Ophidia; informal grouping
- Vancleaveidae and relatives removed — in Archosauriformes; informal grouping
- Other archosauriforms (uncertain position) removed — in Archosauriformes; informal grouping
- Uncertain position removed — in Dinocephalia; informal grouping
- Basal anomodonts removed — in Anomodontia; informal grouping
- Basal sphenacodonts removed — in Sphenacodontidae; informal grouping
- Uncertain position removed — in Diadectomorpha; informal grouping
- Devonian stem tetrapods removed — in Tetrapoda; informal grouping
- Eocene fossils removed — in Syngnathiformes; informal grouping
- Unidentified removed — in Syngnathiformes; informal grouping
- Ediacaran biota (uncertain position) removed — in Metazoa; informal grouping

</details>

## Families added (21)

- Shuvosauridae (in Poposauroidea) — PBDB family of *Effigia*, *Shuvosaurus*, *Sillosuchus*, *Sonselasuchus*, which sat in informal groupings
- Candidodontidae (in Notosuchia) — PBDB family of *Malawisuchus*, *Pakasuchus*, *Thilastikosuchus*, which sat in informal groupings
- Sphagesauridae (in Notosuchia) — PBDB family of *Adamantinasuchus*, *Yacarerani*, *Armadillosuchus*, *Caipirasuchus*, *Morrinhosuchus*, *Sphagesaurus*, which sat in informal groupings
- Hylaeochampsidae (in Eusuchia) — PBDB family of *Hylaeochampsa*, *Iharkutosuchus*, *Acynodon*, which sat in informal groupings
- Alligatoridae (in Alligatoroidea) — PBDB family of *Brachychampsa*, *Stangerochampsa*, which sat in informal groupings
- Euhelopodidae (in Macronaria) — PBDB family of *Euhelopus*, *Huabeisaurus*, which sat in informal groupings
- Thescelosauridae (in Ornithopoda) — PBDB family of *Changmiania*, *Orodromeus*, *Oryctodromeus*, *Changchunsaurus*, *Fona*, *Haya*, *Jeholosaurus*, *Parksosaurus*, *Thescelosaurus*, which sat in informal groupings
- Charassognathidae (in Cynodontia) — PBDB family of *Charassognathus*, *Abdalodon*, which sat in informal groupings
- Aetiocetidae (in Mysticeti) — PBDB family of *Aetiocetus*, *Fucaia*, which sat in informal groupings
- Eomysticetidae (in Mysticeti) — PBDB family of *Tokarahia*, *Waharoa*, which sat in informal groupings
- Xenorophidae (in Odontoceti) — PBDB family of *Xenorophus*, *Cotylocara*, *Mirocetus*, *Inermorostrum*, which sat in informal groupings
- Numidotheriidae (in Proboscidea) — PBDB family of *Daouitherium*, *Numidotherium*, which sat in informal groupings
- Gomphotheriidae (in Elephantiformes) — PBDB family of *Archaeobelodon*, *Serbelodon*, *Amebelodon*, *Eubelodon*, *Aphanobelodon*, *Platybelodon*, *Cuvieronius*, *Gomphotherium*, *Notiomastodon*, *Rhynchotherium*, *Stegomastodon*, *Anancus*, *Konobelodon*, *Tetralophodon*, *Sinomastodon*, which sat in informal groupings
- Paraceratheriidae (in Rhinocerotoidea) — PBDB family of *Paraceratherium*, *Forstercooperia*, *Dzungariotherium*, *Juxia*, *Urtinotherium*, which sat in informal groupings
- Dichobunidae (in Artiodactyla) — PBDB family of *Messelobunodon*, *Dichobune*, which sat in informal groupings
- Anoplotheriidae (in Artiodactyla) — PBDB family of *Anoplotherium*, *Diplobune*, which sat in informal groupings
- Entelodontidae (in Artiodactyla) — PBDB family of *Archaeotherium*, *Brachyhyops*, *Daeodon*, *Entelodon*, which sat in informal groupings
- Ischyromyidae (in Rodentia) — PBDB family of *Ailuravus*, *Ischyromys*, *Masillamys*, *Paramys*, which sat in informal groupings
- Neoepiblemidae (in Caviomorpha) — PBDB family of *Phoberomys*, *Neoepiblema*, which sat in informal groupings
- Amphilemuridae (in Eulipotyphla) — PBDB family of *Pholidocercus*, *Macrocranion*, which sat in informal groupings
- Deltatheridiidae (in Metatheria) — PBDB family of *Sulestes*, *Deltatheridium*, *Lotheridium*, which sat in informal groupings

## Clades moved (15)

- Amphicyonidae (bear-dogs): Canidae → Caniformia — a caniform family of its own, not part of Canidae (PBDB; Wikipedia)
- Alligatorinae: Alligatoroidea → Alligatoridae — subfamily of Alligatoridae (PBDB; Wikipedia)
- Caimaninae: Alligatoroidea → Alligatoridae — subfamily of Alligatoridae (PBDB; Wikipedia)
- Lissamphibia: Tetrapoda → Temnospondyli — majority (temnospondyl) hypothesis of lissamphibian origin, as in PBDB; a lepospondyl origin is still argued
- Cetacea: Artiodactyla → Whippomorpha — whales are the sister group of hippos within Whippomorpha (PBDB; molecular consensus)
- Archosauria: Archosauriformes → Eucrocopoda — Eucrocopoda = euparkeriids, proterochampsians and archosaurs (PBDB; Ezcurra 2016)
- Felidae: Feliformia → Feloidea — Felidae belongs to Feloidea (PBDB)
- Sauropoda: Sauropodomorpha → Sauropodiformes — Sauropodiformes includes Sauropoda (PBDB)
- Caenophidia: Ophidia → Alethinophidia — Caenophidia is a subgroup of Alethinophidia (PBDB; Wikipedia)
- Typothoracinae: Aetosauridae → Aetosaurinae — Typothoracinae is nested within Aetosaurinae (PBDB; Parker 2016)
- Planocraniidae: Eusuchia → Crocodylia — planocraniids are crocodylians (PBDB)
- Akidnognathidae: Therocephalia → Eutherocephalia — akidnognathids are eutherocephalians (PBDB)
- Avialae: Maniraptora → Paraves — Avialae is a subgroup of Paraves (PBDB; Wikipedia)
- Morganucodonta: Basal mammaliaforms → Mammaliaformes — morganucodontans are mammaliaforms (PBDB)
- Docodonta: Basal mammaliaforms → Mammaliaformes — docodonts are mammaliaforms (PBDB)

## Genera placed (135)

<details><summary>Show all</summary>

- *Effigia*: Poposauridae and Shuvosauridae → Shuvosauridae — PBDB family Shuvosauridae
- *Shuvosaurus*: Poposauridae and Shuvosauridae → Shuvosauridae — PBDB family Shuvosauridae
- *Sillosuchus*: Poposauridae and Shuvosauridae → Shuvosauridae — PBDB family Shuvosauridae
- *Sonselasuchus*: Poposauridae and Shuvosauridae → Shuvosauridae — PBDB family Shuvosauridae
- *Malawisuchus*: Basal and various notosuchians → Candidodontidae — PBDB family Candidodontidae
- *Pakasuchus*: Basal and various notosuchians → Candidodontidae — PBDB family Candidodontidae
- *Thilastikosuchus*: Basal and various notosuchians → Candidodontidae — PBDB family Candidodontidae
- *Adamantinasuchus*: Advanced Ziphosuchia → Sphagesauridae — PBDB family Sphagesauridae
- *Yacarerani*: Advanced Ziphosuchia → Sphagesauridae — PBDB family Sphagesauridae
- *Armadillosuchus*: Advanced Ziphosuchia → Sphagesauridae — PBDB family Sphagesauridae
- *Caipirasuchus*: Advanced Ziphosuchia → Sphagesauridae — PBDB family Sphagesauridae
- *Morrinhosuchus*: Advanced Ziphosuchia → Sphagesauridae — PBDB family Sphagesauridae
- *Sphagesaurus*: Advanced Ziphosuchia → Sphagesauridae — PBDB family Sphagesauridae
- *Hylaeochampsa*: Basal eusuchians → Hylaeochampsidae — PBDB family Hylaeochampsidae
- *Iharkutosuchus*: Basal eusuchians → Hylaeochampsidae — PBDB family Hylaeochampsidae
- *Acynodon*: Basal eusuchians → Hylaeochampsidae — PBDB family Hylaeochampsidae
- *Brachychampsa*: Basal Alligatoroidea → Alligatoridae — PBDB family Alligatoridae
- *Stangerochampsa*: Basal Alligatoroidea → Alligatoridae — PBDB family Alligatoridae
- *Euhelopus*: Basal Somphospondyli → Euhelopodidae — PBDB family Euhelopodidae
- *Huabeisaurus*: Basal Somphospondyli → Euhelopodidae — PBDB family Euhelopodidae
- *Changmiania*: Basal neornithischians → Thescelosauridae — PBDB family Thescelosauridae
- *Orodromeus*: Basal neornithischians → Thescelosauridae — PBDB family Thescelosauridae
- *Oryctodromeus*: Basal neornithischians → Thescelosauridae — PBDB family Thescelosauridae
- *Changchunsaurus*: Basal neornithischians → Thescelosauridae — PBDB family Thescelosauridae
- *Fona*: Basal neornithischians → Thescelosauridae — PBDB family Thescelosauridae
- *Haya*: Basal neornithischians → Thescelosauridae — PBDB family Thescelosauridae
- *Jeholosaurus*: Basal neornithischians → Thescelosauridae — PBDB family Thescelosauridae
- *Parksosaurus*: Basal neornithischians → Thescelosauridae — PBDB family Thescelosauridae
- *Thescelosaurus*: Basal neornithischians → Thescelosauridae — PBDB family Thescelosauridae
- *Charassognathus*: Basal cynodonts → Charassognathidae — PBDB family Charassognathidae
- *Abdalodon*: Basal cynodonts → Charassognathidae — PBDB family Charassognathidae
- *Aetiocetus*: Toothed mysticetes → Aetiocetidae — PBDB family Aetiocetidae
- *Fucaia*: Toothed mysticetes → Aetiocetidae — PBDB family Aetiocetidae
- *Tokarahia*: Basal Chaeomysticeti → Eomysticetidae — PBDB family Eomysticetidae
- *Waharoa*: Basal Chaeomysticeti → Eomysticetidae — PBDB family Eomysticetidae
- *Xenorophus*: Basal odontocetes → Xenorophidae — PBDB family Xenorophidae
- *Cotylocara*: Basal odontocetes → Xenorophidae — PBDB family Xenorophidae
- *Mirocetus*: Basal odontocetes → Xenorophidae — PBDB family Xenorophidae
- *Inermorostrum*: Basal odontocetes → Xenorophidae — PBDB family Xenorophidae
- *Daouitherium*: Basal proboscideans → Numidotheriidae — PBDB family Numidotheriidae
- *Numidotherium*: Basal proboscideans → Numidotheriidae — PBDB family Numidotheriidae
- *Archaeobelodon*: Gomphotheres and amebelodonts → Gomphotheriidae — PBDB family Gomphotheriidae
- *Serbelodon*: Gomphotheres and amebelodonts → Gomphotheriidae — PBDB family Gomphotheriidae
- *Amebelodon*: Gomphotheres and amebelodonts → Gomphotheriidae — PBDB family Gomphotheriidae
- *Eubelodon*: Gomphotheres and amebelodonts → Gomphotheriidae — PBDB family Gomphotheriidae
- *Aphanobelodon*: Gomphotheres and amebelodonts → Gomphotheriidae — PBDB family Gomphotheriidae
- *Platybelodon*: Gomphotheres and amebelodonts → Gomphotheriidae — PBDB family Gomphotheriidae
- *Cuvieronius*: Gomphotheres and amebelodonts → Gomphotheriidae — PBDB family Gomphotheriidae
- *Gomphotherium*: Gomphotheres and amebelodonts → Gomphotheriidae — PBDB family Gomphotheriidae
- *Notiomastodon*: Gomphotheres and amebelodonts → Gomphotheriidae — PBDB family Gomphotheriidae
- *Rhynchotherium*: Gomphotheres and amebelodonts → Gomphotheriidae — PBDB family Gomphotheriidae
- *Stegomastodon*: Gomphotheres and amebelodonts → Gomphotheriidae — PBDB family Gomphotheriidae
- *Anancus*: Gomphotheres and amebelodonts → Gomphotheriidae — PBDB family Gomphotheriidae
- *Konobelodon*: Gomphotheres and amebelodonts → Gomphotheriidae — PBDB family Gomphotheriidae
- *Tetralophodon*: Gomphotheres and amebelodonts → Gomphotheriidae — PBDB family Gomphotheriidae
- *Sinomastodon*: Gomphotheres and amebelodonts → Gomphotheriidae — PBDB family Gomphotheriidae
- *Paraceratherium*: Hyracodontidae and Paraceratheriidae → Paraceratheriidae — PBDB family Paraceratheriidae
- *Forstercooperia*: Hyracodontidae and Paraceratheriidae → Paraceratheriidae — PBDB family Paraceratheriidae
- *Dzungariotherium*: Hyracodontidae and Paraceratheriidae → Paraceratheriidae — PBDB family Paraceratheriidae
- *Juxia*: Hyracodontidae and Paraceratheriidae → Paraceratheriidae — PBDB family Paraceratheriidae
- *Urtinotherium*: Hyracodontidae and Paraceratheriidae → Paraceratheriidae — PBDB family Paraceratheriidae
- *Messelobunodon*: Basal artiodactyls → Dichobunidae — PBDB family Dichobunidae
- *Dichobune*: Basal artiodactyls → Dichobunidae — PBDB family Dichobunidae
- *Anoplotherium*: Anoplotherioidea and relatives → Anoplotheriidae — PBDB family Anoplotheriidae
- *Diplobune*: Anoplotherioidea and relatives → Anoplotheriidae — PBDB family Anoplotheriidae
- *Archaeotherium*: Entelodontidae and relatives → Entelodontidae — PBDB family Entelodontidae
- *Brachyhyops*: Entelodontidae and relatives → Entelodontidae — PBDB family Entelodontidae
- *Daeodon*: Entelodontidae and relatives → Entelodontidae — PBDB family Entelodontidae
- *Entelodon*: Entelodontidae and relatives → Entelodontidae — PBDB family Entelodontidae
- *Ailuravus*: Basal rodents → Ischyromyidae — PBDB family Ischyromyidae
- *Ischyromys*: Basal rodents → Ischyromyidae — PBDB family Ischyromyidae
- *Masillamys*: Basal rodents → Ischyromyidae — PBDB family Ischyromyidae
- *Paramys*: Basal rodents → Ischyromyidae — PBDB family Ischyromyidae
- *Phoberomys*: Giant rodents → Neoepiblemidae — PBDB family Neoepiblemidae
- *Neoepiblema*: Giant rodents → Neoepiblemidae — PBDB family Neoepiblemidae
- *Pholidocercus*: Fossil eulipotyphlans → Amphilemuridae — PBDB family Amphilemuridae
- *Macrocranion*: Fossil eulipotyphlans → Amphilemuridae — PBDB family Amphilemuridae
- *Sulestes*: Basal metatherians → Deltatheridiidae — PBDB family Deltatheridiidae
- *Deltatheridium*: Basal metatherians → Deltatheridiidae — PBDB family Deltatheridiidae
- *Lotheridium*: Basal metatherians → Deltatheridiidae — PBDB family Deltatheridiidae
- *Kaupitherium*: Sirenia → Dugongidae — PBDB places it in Dugongidae
- *Crenatosiren*: Sirenia → Dugongidae — PBDB places it in Dugongidae
- *Corystosiren*: Sirenia → Dugongidae — PBDB places it in Dugongidae
- *Nanosiren*: Sirenia → Dugongidae — PBDB places it in Dugongidae
- *Rytiodus*: Sirenia → Dugongidae — PBDB places it in Dugongidae
- *Metaxytherium*: Sirenia → Dugongidae — PBDB places it in Dugongidae
- *Dorcopsulus*: Macropodiformes → Macropodidae — PBDB places it in Macropodidae
- *Cookeroo*: Macropodiformes → Macropodidae — PBDB places it in Macropodidae
- *Protemnodon*: Macropodiformes → Macropodidae — PBDB places it in Macropodidae
- *Bohra*: Macropodiformes → Macropodidae — PBDB places it in Macropodidae
- *Eotrachodon*: Basal Hadrosauroidea → Hadrosauridae — PBDB places it in Hadrosauridae
- *Aquilarhinus*: Basal Hadrosauroidea → Hadrosauridae — PBDB places it in Hadrosauridae
- *Hadrosaurus*: Basal Hadrosauroidea → Hadrosauridae — PBDB places it in Hadrosauridae
- *Cetotherium*: Cetotheriidae and relatives → Cetotheriidae — PBDB places it in Cetotheriidae
- *Herpetocetus*: Cetotheriidae and relatives → Cetotheriidae — PBDB places it in Cetotheriidae
- *Piscobalaena*: Cetotheriidae and relatives → Cetotheriidae — PBDB places it in Cetotheriidae
- *Eumegamys*: Giant rodents → Dinomyidae — PBDB places it in Dinomyidae
- *Josephoartigasia*: Giant rodents → Dinomyidae — PBDB places it in Dinomyidae
- *Telicomys*: Giant rodents → Dinomyidae — PBDB places it in Dinomyidae
- *Sinoconodon*: Basal mammaliaforms → Mammaliaformes — PBDB places it in Mammaliaformes
- *Hadrocodium*: Basal mammaliaforms → Mammaliaformes — PBDB places it in Mammaliaformes
- *Ballusia*: Ursavini and relatives → Ursinae — PBDB places it in Ursinae
- *Ursavus*: Ursavini and relatives → Ursinae — PBDB places it in Ursinae
- *Cebupithecia*: Platyrrhini → Pitheciidae — PBDB places it in Pitheciidae
- *Caipora*: Platyrrhini → Atelidae — PBDB places it in Atelidae
- *Protopithecus*: Platyrrhini → Atelidae — PBDB places it in Atelidae
- *Phascolonus*: Vombatiformes → Vombatidae — PBDB places it in Vombatidae
- *Ramsayia*: Vombatiformes → Vombatidae — PBDB places it in Vombatidae
- *Eekaulostomus*: Eocene fossils → Aulostomoidea — PBDB places it in Aulostomoidea
- *Fistularioides*: Eocene fossils → Fistulariidae — PBDB places it in Fistulariidae
- *Ebrachosuchus*: Basal phytosaurs → Parasuchidae — PBDB places it in Parasuchidae
- *Patagosuchus*: Position to be revised → Peirosauridae — PBDB places it in Peirosauridae
- *Borealosuchus*: Basal eusuchians → Crocodylia — PBDB places it in Crocodylia
- *Portugalosuchus*: Basal eusuchians → Gavialoidea — PBDB places it in Gavialoidea
- *Argochampsa*: Early gavialoids → Gavialoidea — PBDB places it in Gavialoidea
- *Thoracosaurus*: Early gavialoids → Gavialoidea — PBDB places it in Gavialoidea
- *Purgatorius*: Eutheria → Plesiadapiformes — PBDB places it in Plesiadapiformes
- *Waipatia*: Basal odontocetes → Platanistoidea — PBDB places it in Platanistoidea
- *Aulophyseter*: Physeteroidea → Physeteridae — PBDB places it in Physeteridae
- *Pebanista*: Platanistoidea → Platanistidae — PBDB places it in Platanistidae
- *Styriofelis*: Basal felids → Felinae — PBDB places it in Felinae
- *Amphiorycteropus*: Tubulidentata → Orycteropodidae — PBDB places it in Orycteropodidae
- *Aegyptopithecus*: Basal Simiiformes → Catarrhini — PBDB places it in Catarrhini
- *Pachylemur*: Lemuriformes → Lemuridae — PBDB places it in Lemuridae
- *Leontocebus*: Platyrrhini → Callitrichidae — PBDB places it in Callitrichidae
- *Megapedetes*: Anomaluromorpha → Pedetidae — PBDB places it in Pedetidae
- *Loncheres*: Octodontoidea → Echimyidae — PBDB places it in Echimyidae
- *Silvacola*: Fossil eulipotyphlans → Erinaceidae — PBDB places it in Erinaceidae
- *Thylophorops*: Didelphimorphia → Didelphidae — PBDB places it in Didelphidae
- *Caloprymnus*: Macropodiformes → Potoroidae — PBDB places it in Potoroidae
- *Nimiokoala*: Vombatiformes → Phascolarctidae — PBDB places it in Phascolarctidae
- *Bocatherium*: Cynodonts and mammaliaforms → Tritylodontidae — PBDB places it in Tritylodontidae
- *Bienotherium*: Cynodonts and mammaliaforms → Tritylodontidae — PBDB places it in Tritylodontidae
- *Hydrodamalis*: Sirenia → Dugongidae — PBDB places it in Dugongidae
- *Eotheroides*: Sirenia → Dugongidae — PBDB places it in Dugongidae

</details>

## Duplicates merged (16)

- *Deinosuchus*: Alligatoroidea → Alligatoroidea — duplicate node merged
- *Diplocynodon*: Alligatoroidea → Alligatoroidea — duplicate node merged
- *Leidyosuchus*: Alligatoroidea → Alligatoroidea — duplicate node merged
- Alligatoroidea removed — duplicate of Alligatoroidea (crocodylia__alligatoroidea)
- *Compsognathus*: Compsognathidae → Compsognathidae — duplicate node merged
- *Huaxiagnathus*: Compsognathidae → Compsognathidae — duplicate node merged
- *Sinocalliopteryx*: Compsognathidae → Compsognathidae — duplicate node merged
- *Sinosauropteryx*: Compsognathidae → Compsognathidae — duplicate node merged
- *Juravenator*: Compsognathidae → Compsognathidae — duplicate node merged
- *Sciurumimus*: Compsognathidae → Compsognathidae — duplicate node merged
- *Ubirajara*: Compsognathidae → Compsognathidae — duplicate node merged
- *Xunmenglong*: Compsognathidae → Compsognathidae — duplicate node merged
- *Huadanosaurus*: Compsognathidae → Compsognathidae — duplicate node merged
- Compsognathidae removed — duplicate of Compsognathidae (compsognathidae)
- *Eomaia*: Eutheria → Eutheria — second "Eutheria" node merged into the real one
- Eutheria removed — informal duplicate of Eutheria

## Renamed (English) (5)

- Serpentes-tronco → Stem snakes
- Progimnospermas → Progymnosperms
- Gimnospermas → Gymnosperms
- Ostracodermes → Ostracoderms
- Condilartros → Condylarths

## Moved out of dissolved groupings (311)

<details><summary>Show all</summary>

- *Pseudocalyptomena*: Uncertain position → Eurylaimides — out of the dissolved grouping "Uncertain position"
- *Proailurus*: Basal felids → Felidae — out of the dissolved grouping "Basal felids"
- *Pseudaelurus*: Basal felids → Felidae — out of the dissolved grouping "Basal felids"
- *Hyperailurictis*: Basal felids → Felidae — out of the dissolved grouping "Basal felids"
- *Potamotherium*: Basal Pinnipedimorpha → Pinnipedimorpha — out of the dissolved grouping "Basal Pinnipedimorpha"
- *Enaliarctos*: Basal Pinnipedimorpha → Pinnipedimorpha — out of the dissolved grouping "Basal Pinnipedimorpha"
- *Puijila*: Basal Pinnipedimorpha → Pinnipedimorpha — out of the dissolved grouping "Basal Pinnipedimorpha"
- *Amphicynodon*: Basal arctoids → Caniformia — out of the dissolved grouping "Basal arctoids"
- *Dicrocerus*: Basal Cervidae → Cervidae — out of the dissolved grouping "Basal Cervidae"
- *Procervulus*: Basal Cervidae → Cervidae — out of the dissolved grouping "Basal Cervidae"
- *Lagomeryx*: Basal Cervidae → Cervidae — out of the dissolved grouping "Basal Cervidae"
- *Longirostromeryx*: Basal Cervidae → Cervidae — out of the dissolved grouping "Basal Cervidae"
- Cuniculidae: Cuniculidae and Dasyproctidae → Caviomorpha — out of the dissolved grouping "Cuniculidae and Dasyproctidae"
- Dasyproctidae: Cuniculidae and Dasyproctidae → Caviomorpha — out of the dissolved grouping "Cuniculidae and Dasyproctidae"
- *Janjucetus*: Toothed mysticetes → Mysticeti — out of the dissolved grouping "Toothed mysticetes"
- *Coronodon*: Toothed mysticetes → Mysticeti — out of the dissolved grouping "Toothed mysticetes"
- *Llanocetus*: Toothed mysticetes → Mysticeti — out of the dissolved grouping "Toothed mysticetes"
- *Mystacodon*: Toothed mysticetes → Mysticeti — out of the dissolved grouping "Toothed mysticetes"
- *Maiabalaena*: Basal Chaeomysticeti → Mysticeti — out of the dissolved grouping "Basal Chaeomysticeti"
- *Parietobalaena*: Cetotheriidae and relatives → Mysticeti — out of the dissolved grouping "Cetotheriidae and relatives"
- *Diorocetus*: Cetotheriidae and relatives → Mysticeti — out of the dissolved grouping "Cetotheriidae and relatives"
- *Simocetus*: Basal odontocetes → Odontoceti — out of the dissolved grouping "Basal odontocetes"
- *Squalodon*: Basal odontocetes → Odontoceti — out of the dissolved grouping "Basal odontocetes"
- *Ankylorhiza*: Basal odontocetes → Odontoceti — out of the dissolved grouping "Basal odontocetes"
- *Macrokentriodon*: Basal odontocetes → Odontoceti — out of the dissolved grouping "Basal odontocetes"
- *Eggysodon*: Hyracodontidae and Paraceratheriidae → Rhinocerotoidea — out of the dissolved grouping "Hyracodontidae and Paraceratheriidae"
- *Hyracodon*: Hyracodontidae and Paraceratheriidae → Rhinocerotoidea — out of the dissolved grouping "Hyracodontidae and Paraceratheriidae"
- *Pliobates*: Basal hominoids → Catarrhini — out of the dissolved grouping "Basal hominoids"
- *Proconsul*: Basal hominoids → Catarrhini — out of the dissolved grouping "Basal hominoids"
- *Dendropithecus*: Basal hominoids → Catarrhini — out of the dissolved grouping "Basal hominoids"
- *Moropithecus*: Basal hominoids → Catarrhini — out of the dissolved grouping "Basal hominoids"
- *Oreopithecus*: Basal hominoids → Catarrhini — out of the dissolved grouping "Basal hominoids"
- Petromuridae: Petromuridae and Thryonomyidae → Hystricomorpha — out of the dissolved grouping "Petromuridae and Thryonomyidae"
- Thryonomyidae: Petromuridae and Thryonomyidae → Hystricomorpha — out of the dissolved grouping "Petromuridae and Thryonomyidae"
- *Incisivosaurus*: Basal Oviraptorosauria → Oviraptorosauria — out of the dissolved grouping "Basal Oviraptorosauria"
- *Ningyuansaurus*: Basal Oviraptorosauria → Oviraptorosauria — out of the dissolved grouping "Basal Oviraptorosauria"
- *Protarchaeopteryx*: Basal Oviraptorosauria → Oviraptorosauria — out of the dissolved grouping "Basal Oviraptorosauria"
- *Yuanyanglong*: Basal Oviraptorosauria → Oviraptorosauria — out of the dissolved grouping "Basal Oviraptorosauria"
- *Caudipteryx*: Basal Oviraptorosauria → Oviraptorosauria — out of the dissolved grouping "Basal Oviraptorosauria"
- *Similicaudipteryx*: Basal Oviraptorosauria → Oviraptorosauria — out of the dissolved grouping "Basal Oviraptorosauria"
- *Avimimus*: Basal Oviraptorosauria → Oviraptorosauria — out of the dissolved grouping "Basal Oviraptorosauria"
- *Miacis*: Basal Carnivoramorpha → Pan-Carnivora — out of the dissolved grouping "Basal Carnivoramorpha"
- *Paroodectes*: Basal Carnivoramorpha → Pan-Carnivora — out of the dissolved grouping "Basal Carnivoramorpha"
- *Tapocyon*: Basal Carnivoramorpha → Pan-Carnivora — out of the dissolved grouping "Basal Carnivoramorpha"
- *Vulpavus*: Basal Carnivoramorpha → Pan-Carnivora — out of the dissolved grouping "Basal Carnivoramorpha"
- *Dormaalocyon*: Basal Carnivoramorpha → Pan-Carnivora — out of the dissolved grouping "Basal Carnivoramorpha"
- *Viverravus*: Basal Carnivoramorpha → Pan-Carnivora — out of the dissolved grouping "Basal Carnivoramorpha"
- *Lophiodon*: Basal Tapiromorpha → Perissodactyla — out of the dissolved grouping "Basal Tapiromorpha"
- *Helaletes*: Basal Tapiromorpha → Perissodactyla — out of the dissolved grouping "Basal Tapiromorpha"
- *Heptodon*: Basal Tapiromorpha → Perissodactyla — out of the dissolved grouping "Basal Tapiromorpha"
- *Hyrachyus*: Basal Tapiromorpha → Perissodactyla — out of the dissolved grouping "Basal Tapiromorpha"
- *Lophialetes*: Basal Tapiromorpha → Perissodactyla — out of the dissolved grouping "Basal Tapiromorpha"
- *Thuliadanta*: Basal Tapiromorpha → Perissodactyla — out of the dissolved grouping "Basal Tapiromorpha"
- *Paracolodon*: Basal Tapiromorpha → Perissodactyla — out of the dissolved grouping "Basal Tapiromorpha"
- *Leptomeryx*: Basal ruminants → Ruminantia — out of the dissolved grouping "Basal ruminants"
- *Hypertragulus*: Basal ruminants → Ruminantia — out of the dissolved grouping "Basal ruminants"
- *Hypisodus*: Basal ruminants → Ruminantia — out of the dissolved grouping "Basal ruminants"
- *Bachitherium*: Basal ruminants → Ruminantia — out of the dissolved grouping "Basal ruminants"
- *Gelocus*: Basal ruminants → Ruminantia — out of the dissolved grouping "Basal ruminants"
- *Eosimias*: Basal Simiiformes → Haplorhini — out of the dissolved grouping "Basal Simiiformes"
- *Apidium*: Basal Simiiformes → Haplorhini — out of the dissolved grouping "Basal Simiiformes"
- *Catopithecus*: Basal Simiiformes → Haplorhini — out of the dissolved grouping "Basal Simiiformes"
- *Coelurus*: Basal coelurosaurs → Compsognathidae — out of the dissolved grouping "Basal coelurosaurs"
- *Ornitholestes*: Basal coelurosaurs → Compsognathidae — out of the dissolved grouping "Basal coelurosaurs"
- *Tanycolagreus*: Basal coelurosaurs → Compsognathidae — out of the dissolved grouping "Basal coelurosaurs"
- *Nqwebasaurus*: Basal ornithomimosaurs → Ornithomimosauria — out of the dissolved grouping "Basal ornithomimosaurs"
- *Harpymimus*: Basal ornithomimosaurs → Ornithomimosauria — out of the dissolved grouping "Basal ornithomimosaurs"
- *Pelecanimimus*: Basal ornithomimosaurs → Ornithomimosauria — out of the dissolved grouping "Basal ornithomimosaurs"
- *Shenzhousaurus*: Basal ornithomimosaurs → Ornithomimosauria — out of the dissolved grouping "Basal ornithomimosaurs"
- *Hexing*: Basal ornithomimosaurs → Ornithomimosauria — out of the dissolved grouping "Basal ornithomimosaurs"
- *Beishanlong*: Basal ornithomimosaurs → Ornithomimosauria — out of the dissolved grouping "Basal ornithomimosaurs"
- *Dilong*: Intermediate tyrannosauroids → Tyrannosauroidea — out of the dissolved grouping "Intermediate tyrannosauroids"
- *Khankhuuluu*: Intermediate tyrannosauroids → Tyrannosauroidea — out of the dissolved grouping "Intermediate tyrannosauroids"
- *Xiongguanlong*: Intermediate tyrannosauroids → Tyrannosauroidea — out of the dissolved grouping "Intermediate tyrannosauroids"
- *Appalachiosaurus*: Intermediate tyrannosauroids → Tyrannosauroidea — out of the dissolved grouping "Intermediate tyrannosauroids"
- *Bistahieversor*: Intermediate tyrannosauroids → Tyrannosauroidea — out of the dissolved grouping "Intermediate tyrannosauroids"
- *Dryptosaurus*: Intermediate tyrannosauroids → Tyrannosauroidea — out of the dissolved grouping "Intermediate tyrannosauroids"
- *Fukuivenator*: Basal maniraptorans → Maniraptora — out of the dissolved grouping "Basal maniraptorans"
- *Choerolophodon*: Gomphotheres and amebelodonts → Elephantiformes — out of the dissolved grouping "Gomphotheres and amebelodonts"
- *Anthracobune*: Anthracobunidae and Cambaytheriidae → Panperissodactyla — out of the dissolved grouping "Anthracobunidae and Cambaytheriidae"
- *Cambaytherium*: Anthracobunidae and Cambaytheriidae → Panperissodactyla — out of the dissolved grouping "Anthracobunidae and Cambaytheriidae"
- *Diacodexis*: Basal artiodactyls → Artiodactyla — out of the dissolved grouping "Basal artiodactyls"
- *Mixtotherium*: Anoplotherioidea and relatives → Artiodactyla — out of the dissolved grouping "Anoplotherioidea and relatives"
- *Cainotherium*: Anoplotherioidea and relatives → Artiodactyla — out of the dissolved grouping "Anoplotherioidea and relatives"
- *Dacrytherium*: Anoplotherioidea and relatives → Artiodactyla — out of the dissolved grouping "Anoplotherioidea and relatives"
- *Amphimeryx*: Anoplotherioidea and relatives → Artiodactyla — out of the dissolved grouping "Anoplotherioidea and relatives"
- *Xiphodon*: Anoplotherioidea and relatives → Artiodactyla — out of the dissolved grouping "Anoplotherioidea and relatives"
- *Archaeodon*: Entelodontidae and relatives → Artiodactyla — out of the dissolved grouping "Entelodontidae and relatives"
- *Andrewsarchus*: Entelodontidae and relatives → Artiodactyla — out of the dissolved grouping "Entelodontidae and relatives"
- *Onychonycteris*: Eocene bats → Chiroptera — out of the dissolved grouping "Eocene bats"
- *Icaronycteris*: Eocene bats → Chiroptera — out of the dissolved grouping "Eocene bats"
- *Hassianycteris*: Eocene bats → Chiroptera — out of the dissolved grouping "Eocene bats"
- *Baerus*: Unidentified → Chiroptera — out of the dissolved grouping "Unidentified"
- *Batodonoides*: Fossil eulipotyphlans → Eulipotyphla — out of the dissolved grouping "Fossil eulipotyphlans"
- *Zalambdalestes*: Zalambdalestidae and Anagalidae → Anagaloidea — out of the dissolved grouping "Zalambdalestidae and Anagalidae"
- *Anagale*: Zalambdalestidae and Anagalidae → Anagaloidea — out of the dissolved grouping "Zalambdalestidae and Anagalidae"
- *Asiatosuchus*: Basal Crocodyloidea → Crocodyloidea — out of the dissolved grouping "Basal Crocodyloidea"
- *Dongnanosuchus*: Basal Crocodyloidea → Crocodyloidea — out of the dissolved grouping "Basal Crocodyloidea"
- *Jiangxisuchus*: Basal Crocodyloidea → Crocodyloidea — out of the dissolved grouping "Basal Crocodyloidea"
- *Monolophosaurus*: Uncertain position → Megalosauroidea — out of the dissolved grouping "Uncertain position"
- *Chilesaurus*: Uncertain position → Megalosauroidea — out of the dissolved grouping "Uncertain position"
- *Gualicho*: Uncertain position → Carnosauria — out of the dissolved grouping "Uncertain position"
- *Eritherium*: Basal proboscideans → Proboscidea — out of the dissolved grouping "Basal proboscideans"
- *Phosphatherium*: Basal proboscideans → Proboscidea — out of the dissolved grouping "Basal proboscideans"
- *Barytherium*: Basal proboscideans → Proboscidea — out of the dissolved grouping "Basal proboscideans"
- *Moeritherium*: Basal proboscideans → Proboscidea — out of the dissolved grouping "Basal proboscideans"
- *Ocepeia*: Basal Paenungulata → Paenungulata — out of the dissolved grouping "Basal Paenungulata"
- *Pachyarmatherium*: Uncertain position → Cingulata — out of the dissolved grouping "Uncertain position"
- *Hapalops*: Basal Megatherioidea → Folivora — out of the dissolved grouping "Basal Megatherioidea"
- *Diabolotherium*: Basal Megatherioidea → Folivora — out of the dissolved grouping "Basal Megatherioidea"
- Arctocyonidae: Mesonychia, Arctocyonia and Periptychidae → Eutheria — out of the dissolved grouping "Mesonychia, Arctocyonia and Periptychidae"
- Mesonychia: Mesonychia, Arctocyonia and Periptychidae → Eutheria — out of the dissolved grouping "Mesonychia, Arctocyonia and Periptychidae"
- Periptychidae: Mesonychia, Arctocyonia and Periptychidae → Eutheria — out of the dissolved grouping "Mesonychia, Arctocyonia and Periptychidae"
- Triisodontidae: Mesonychia, Arctocyonia and Periptychidae → Eutheria — out of the dissolved grouping "Mesonychia, Arctocyonia and Periptychidae"
- Pantolesta: Pantolesta and Pantodonta → Eutheria — out of the dissolved grouping "Pantolesta and Pantodonta"
- Pantodonta: Pantolesta and Pantodonta → Eutheria — out of the dissolved grouping "Pantolesta and Pantodonta"
- Tillodontia: Tillodontia and Taeniodonta → Eutheria — out of the dissolved grouping "Tillodontia and Taeniodonta"
- Taeniodonta: Tillodontia and Taeniodonta → Eutheria — out of the dissolved grouping "Tillodontia and Taeniodonta"
- Apatotheria: Tillodontia and Taeniodonta → Eutheria — out of the dissolved grouping "Tillodontia and Taeniodonta"
- Anagaloidea: Anagaloidea and Leptictida → Eutheria — out of the dissolved grouping "Anagaloidea and Leptictida"
- Leptictida: Anagaloidea and Leptictida → Eutheria — out of the dissolved grouping "Anagaloidea and Leptictida"
- Didymoconidae: Anagaloidea and Leptictida → Eutheria — out of the dissolved grouping "Anagaloidea and Leptictida"
- *Yinlong*: Basal ceratopsians → Ceratopsia — out of the dissolved grouping "Basal ceratopsians"
- *Chaoyangsaurus*: Basal ceratopsians → Ceratopsia — out of the dissolved grouping "Basal ceratopsians"
- *Hualianceratops*: Basal ceratopsians → Ceratopsia — out of the dissolved grouping "Basal ceratopsians"
- *Xuanhuaceratops*: Basal ceratopsians → Ceratopsia — out of the dissolved grouping "Basal ceratopsians"
- *Liaoceratops*: Basal Neoceratopsia → Ceratopsia — out of the dissolved grouping "Basal Neoceratopsia"
- *Archaeoceratops*: Basal Neoceratopsia → Ceratopsia — out of the dissolved grouping "Basal Neoceratopsia"
- *Aquilops*: Basal Neoceratopsia → Ceratopsia — out of the dissolved grouping "Basal Neoceratopsia"
- *Auroraceratops*: Basal Neoceratopsia → Ceratopsia — out of the dissolved grouping "Basal Neoceratopsia"
- *Graciliceratops*: Basal Neoceratopsia → Ceratopsia — out of the dissolved grouping "Basal Neoceratopsia"
- *Asiaceratops*: Basal Neoceratopsia → Ceratopsia — out of the dissolved grouping "Basal Neoceratopsia"
- *Mosaiceratops*: Basal Neoceratopsia → Ceratopsia — out of the dissolved grouping "Basal Neoceratopsia"
- *Yamaceratops*: Basal Neoceratopsia → Ceratopsia — out of the dissolved grouping "Basal Neoceratopsia"
- *Zuniceratops*: Basal Ceratopsoidea → Ceratopsia — out of the dissolved grouping "Basal Ceratopsoidea"
- *Turanoceratops*: Basal Ceratopsoidea → Ceratopsia — out of the dissolved grouping "Basal Ceratopsoidea"
- *Haplocanthosaurus*: Basal diplodocoids → Diplodocoidea — out of the dissolved grouping "Basal diplodocoids"
- *Abrosaurus*: Basal camarasauromorphs → Macronaria — out of the dissolved grouping "Basal camarasauromorphs"
- *Camarasaurus*: Basal camarasauromorphs → Macronaria — out of the dissolved grouping "Basal camarasauromorphs"
- *Liaoningotitan*: Basal Somphospondyli → Macronaria — out of the dissolved grouping "Basal Somphospondyli"
- *Garumbatitan*: Basal Somphospondyli → Macronaria — out of the dissolved grouping "Basal Somphospondyli"
- *Wintonotitan*: Basal Somphospondyli → Macronaria — out of the dissolved grouping "Basal Somphospondyli"
- Dinocerata: Archaic eutherians → Eutheria — out of the dissolved grouping "Archaic eutherians (uncertain position)"
- *Pelagosuchus*: Basal Metriorhynchoidea → Metriorhynchoidea — out of the dissolved grouping "Basal Metriorhynchoidea"
- *Teleidosaurus*: Basal Metriorhynchoidea → Metriorhynchoidea — out of the dissolved grouping "Basal Metriorhynchoidea"
- *Confractosuchus*: Basal eusuchians → Eusuchia — out of the dissolved grouping "Basal eusuchians"
- *Allodaposuchus*: Basal eusuchians → Eusuchia — out of the dissolved grouping "Basal eusuchians"
- *Duerosuchus*: Basal eusuchians → Eusuchia — out of the dissolved grouping "Basal eusuchians"
- *Eodromaeus*: Basal theropods → Neotheropoda — out of the dissolved grouping "Basal theropods (uncertain position)"
- *Anteavis*: Basal theropods → Neotheropoda — out of the dissolved grouping "Basal theropods (uncertain position)"
- *Cryolophosaurus*: Dilophosauridae and relatives → Neotheropoda — out of the dissolved grouping "Dilophosauridae and relatives"
- *Dilophosaurus*: Dilophosauridae and relatives → Neotheropoda — out of the dissolved grouping "Dilophosauridae and relatives"
- *Notatesseraeraptor*: Dilophosauridae and relatives → Neotheropoda — out of the dissolved grouping "Dilophosauridae and relatives"
- *Sinosaurus*: Dilophosauridae and relatives → Neotheropoda — out of the dissolved grouping "Dilophosauridae and relatives"
- *Gongxianosaurus*: Basal sauropods → Sauropoda — out of the dissolved grouping "Basal sauropods"
- *Kotasaurus*: Basal sauropods → Sauropoda — out of the dissolved grouping "Basal sauropods"
- *Barapasaurus*: Basal sauropods → Sauropoda — out of the dissolved grouping "Basal sauropods"
- *Ohmdenosaurus*: Basal sauropods → Sauropoda — out of the dissolved grouping "Basal sauropods"
- *Rhoetosaurus*: Basal sauropods → Sauropoda — out of the dissolved grouping "Basal sauropods"
- *Spinophorosaurus*: Basal sauropods → Sauropoda — out of the dissolved grouping "Basal sauropods"
- *Tazoudasaurus*: Basal sauropods → Sauropoda — out of the dissolved grouping "Basal sauropods"
- *Vulcanodon*: Basal sauropods → Sauropoda — out of the dissolved grouping "Basal sauropods"
- *Bagualia*: Basal sauropods → Sauropoda — out of the dissolved grouping "Basal sauropods"
- *Chebsaurus*: Basal sauropods → Sauropoda — out of the dissolved grouping "Basal sauropods"
- *Jobaria*: Basal sauropods → Sauropoda — out of the dissolved grouping "Basal sauropods"
- *Shunosaurus*: Basal sauropods → Sauropoda — out of the dissolved grouping "Basal sauropods"
- *Cetiosaurus*: Basal sauropods → Sauropoda — out of the dissolved grouping "Basal sauropods"
- *Patagosaurus*: Basal sauropods → Sauropoda — out of the dissolved grouping "Basal sauropods"
- *Amanzia*: Basal sauropods → Sauropoda — out of the dissolved grouping "Basal sauropods"
- *Kulindadromeus*: Basal neornithischians → Ornithopoda — out of the dissolved grouping "Basal neornithischians"
- *Nanosaurus*: Basal neornithischians → Ornithopoda — out of the dissolved grouping "Basal neornithischians"
- *Yandusaurus*: Basal neornithischians → Ornithopoda — out of the dissolved grouping "Basal neornithischians"
- *Convolosaurus*: Basal neornithischians → Ornithopoda — out of the dissolved grouping "Basal neornithischians"
- *Hypsilophodon*: Basal neornithischians → Ornithopoda — out of the dissolved grouping "Basal neornithischians"
- *Gideonmantellia*: Basal neornithischians → Ornithopoda — out of the dissolved grouping "Basal neornithischians"
- *Cumnoria*: Ankylopollexia → Ornithopoda — out of the dissolved grouping "Ankylopollexia (non-hadrosaurs)"
- *Camptosaurus*: Ankylopollexia → Ornithopoda — out of the dissolved grouping "Ankylopollexia (non-hadrosaurs)"
- *Bayannurosaurus*: Ankylopollexia → Ornithopoda — out of the dissolved grouping "Ankylopollexia (non-hadrosaurs)"
- *Fukuisaurus*: Ankylopollexia → Ornithopoda — out of the dissolved grouping "Ankylopollexia (non-hadrosaurs)"
- *Iguanacolossus*: Ankylopollexia → Ornithopoda — out of the dissolved grouping "Ankylopollexia (non-hadrosaurs)"
- *Istiorachis*: Ankylopollexia → Ornithopoda — out of the dissolved grouping "Ankylopollexia (non-hadrosaurs)"
- *Lurdusaurus*: Ankylopollexia → Ornithopoda — out of the dissolved grouping "Ankylopollexia (non-hadrosaurs)"
- *Magnamanus*: Ankylopollexia → Ornithopoda — out of the dissolved grouping "Ankylopollexia (non-hadrosaurs)"
- *Ouranosaurus*: Ankylopollexia → Ornithopoda — out of the dissolved grouping "Ankylopollexia (non-hadrosaurs)"
- *Proa*: Ankylopollexia → Ornithopoda — out of the dissolved grouping "Ankylopollexia (non-hadrosaurs)"
- *Bolong*: Ankylopollexia → Ornithopoda — out of the dissolved grouping "Ankylopollexia (non-hadrosaurs)"
- *Jinzhousaurus*: Ankylopollexia → Ornithopoda — out of the dissolved grouping "Ankylopollexia (non-hadrosaurs)"
- *Mantellisaurus*: Ankylopollexia → Ornithopoda — out of the dissolved grouping "Ankylopollexia (non-hadrosaurs)"
- *Iguanodon*: Ankylopollexia → Ornithopoda — out of the dissolved grouping "Ankylopollexia (non-hadrosaurs)"
- *Altirhinus*: Ankylopollexia → Ornithopoda — out of the dissolved grouping "Ankylopollexia (non-hadrosaurs)"
- *Choyrodon*: Ankylopollexia → Ornithopoda — out of the dissolved grouping "Ankylopollexia (non-hadrosaurs)"
- *Equijubus*: Ankylopollexia → Ornithopoda — out of the dissolved grouping "Ankylopollexia (non-hadrosaurs)"
- *Haolong*: Ankylopollexia → Ornithopoda — out of the dissolved grouping "Ankylopollexia (non-hadrosaurs)"
- *Probactrosaurus*: Ankylopollexia → Ornithopoda — out of the dissolved grouping "Ankylopollexia (non-hadrosaurs)"
- *Xuwulong*: Ankylopollexia → Ornithopoda — out of the dissolved grouping "Ankylopollexia (non-hadrosaurs)"
- *Gongshuilong*: Basal Hadrosauroidea → Ornithopoda — out of the dissolved grouping "Basal Hadrosauroidea"
- *Bactrosaurus*: Basal Hadrosauroidea → Ornithopoda — out of the dissolved grouping "Basal Hadrosauroidea"
- *Gobihadros*: Basal Hadrosauroidea → Ornithopoda — out of the dissolved grouping "Basal Hadrosauroidea"
- *Levnesovia*: Basal Hadrosauroidea → Ornithopoda — out of the dissolved grouping "Basal Hadrosauroidea"
- *Plesiohadros*: Basal Hadrosauroidea → Ornithopoda — out of the dissolved grouping "Basal Hadrosauroidea"
- *Tethyshadros*: Basal Hadrosauroidea → Ornithopoda — out of the dissolved grouping "Basal Hadrosauroidea"
- *Paludohadros*: Basal Hadrosauroidea → Ornithopoda — out of the dissolved grouping "Basal Hadrosauroidea"
- *Laquintasaura*: Basal thyreophorans → Ankylosauria — out of the dissolved grouping "Basal thyreophorans (outside Ankylosauria)"
- *Scutellosaurus*: Basal thyreophorans → Ankylosauria — out of the dissolved grouping "Basal thyreophorans (outside Ankylosauria)"
- *Jakapil*: Basal thyreophorans → Ankylosauria — out of the dissolved grouping "Basal thyreophorans (outside Ankylosauria)"
- *Scelidosaurus*: Basal thyreophorans → Ankylosauria — out of the dissolved grouping "Basal thyreophorans (outside Ankylosauria)"
- *Kunbarrasaurus*: Basal ankylosaurs → Ankylosauria — out of the dissolved grouping "Basal ankylosaurs"
- *Minmi*: Basal ankylosaurs → Ankylosauria — out of the dissolved grouping "Basal ankylosaurs"
- *Stegouros*: Basal ankylosaurs → Ankylosauria — out of the dissolved grouping "Basal ankylosaurs"
- *Spicomellus*: Basal ankylosaurs → Ankylosauria — out of the dissolved grouping "Basal ankylosaurs"
- *Liaoningosaurus*: Basal ankylosaurs → Ankylosauria — out of the dissolved grouping "Basal ankylosaurs"
- *Chuanqilong*: Basal ankylosaurs → Ankylosauria — out of the dissolved grouping "Basal ankylosaurs"
- *Vincelestes*: Basal Cladotheria → Trechnotheria — out of the dissolved grouping "Basal Cladotheria"
- *Sinodelphys*: Basal metatherians → Metatheria — out of the dissolved grouping "Basal metatherians"
- *Asiatherium*: Basal metatherians → Metatheria — out of the dissolved grouping "Basal metatherians"
- *Didelphodon*: Basal metatherians → Metatheria — out of the dissolved grouping "Basal metatherians"
- *Pucadelphys*: Basal metatherians → Metatheria — out of the dissolved grouping "Basal metatherians"
- *Anatoliadelphys*: Basal metatherians → Metatheria — out of the dissolved grouping "Basal metatherians"
- *Peratherium*: Herpetotheriidae and Peradectidae → Metatheria — out of the dissolved grouping "Herpetotheriidae and Peradectidae"
- *Herpetotherium*: Herpetotheriidae and Peradectidae → Metatheria — out of the dissolved grouping "Herpetotheriidae and Peradectidae"
- *Mimoperadectes*: Herpetotheriidae and Peradectidae → Metatheria — out of the dissolved grouping "Herpetotheriidae and Peradectidae"
- *Libycosuchus*: Basal and various notosuchians → Notosuchia — out of the dissolved grouping "Basal and various notosuchians"
- *Simosuchus*: Basal and various notosuchians → Notosuchia — out of the dissolved grouping "Basal and various notosuchians"
- *Chimaerasuchus*: Basal and various notosuchians → Notosuchia — out of the dissolved grouping "Basal and various notosuchians"
- *Comahuesuchus*: Basal and various notosuchians → Notosuchia — out of the dissolved grouping "Basal and various notosuchians"
- *Lorosuchus*: Basal and various notosuchians → Notosuchia — out of the dissolved grouping "Basal and various notosuchians"
- *Mariliasuchus*: Advanced Ziphosuchia → Notosuchia — out of the dissolved grouping "Advanced Ziphosuchia (Notosuchidae and Sphagesauridae)"
- *Notosuchus*: Advanced Ziphosuchia → Notosuchia — out of the dissolved grouping "Advanced Ziphosuchia (Notosuchidae and Sphagesauridae)"
- *Isisfordia*: Other neosuchians → Neosuchia — out of the dissolved grouping "Other neosuchians"
- *Varanosuchus*: Other neosuchians → Neosuchia — out of the dissolved grouping "Other neosuchians"
- *Daemonosaurus*: Uncertain position → Herrerasauria — out of the dissolved grouping "Uncertain position (perhaps basal theropods)"
- *Tawa*: Uncertain position → Herrerasauria — out of the dissolved grouping "Uncertain position (perhaps basal theropods)"
- *Ptychotherates*: Uncertain position → Herrerasauria — out of the dissolved grouping "Uncertain position (perhaps basal theropods)"
- *Buriolestes*: Basal sauropodomorphs → Sauropodomorpha — out of the dissolved grouping "Basal sauropodomorphs"
- *Eoraptor*: Basal sauropodomorphs → Sauropodomorpha — out of the dissolved grouping "Basal sauropodomorphs"
- *Mbiresaurus*: Basal sauropodomorphs → Sauropodomorpha — out of the dissolved grouping "Basal sauropodomorphs"
- *Guaibasaurus*: Basal sauropodomorphs → Sauropodomorpha — out of the dissolved grouping "Basal sauropodomorphs"
- *Pampadromaeus*: Basal sauropodomorphs → Sauropodomorpha — out of the dissolved grouping "Basal sauropodomorphs"
- *Panphagia*: Basal sauropodomorphs → Sauropodomorpha — out of the dissolved grouping "Basal sauropodomorphs"
- *Saturnalia*: Basal sauropodomorphs → Sauropodomorpha — out of the dissolved grouping "Basal sauropodomorphs"
- *Bagualosaurus*: Basal sauropodomorphs → Sauropodomorpha — out of the dissolved grouping "Basal sauropodomorphs"
- *Thecodontosaurus*: Thecodontosauridae and relatives → Sauropodomorpha — out of the dissolved grouping "Thecodontosauridae and relatives"
- *Pantydraco*: Thecodontosauridae and relatives → Sauropodomorpha — out of the dissolved grouping "Thecodontosauridae and relatives"
- *Asylosaurus*: Thecodontosauridae and relatives → Sauropodomorpha — out of the dissolved grouping "Thecodontosauridae and relatives"
- *Arcusaurus*: Thecodontosauridae and relatives → Sauropodomorpha — out of the dissolved grouping "Thecodontosauridae and relatives"
- *Brasilodon*: Cynodonts and mammaliaforms → Theriimorpha — out of the dissolved grouping "Cynodonts and mammaliaforms"
- *Sioconodon*: Cynodonts and mammaliaforms → Theriimorpha — out of the dissolved grouping "Cynodonts and mammaliaforms"
- *Adelobasileus*: Cynodonts and mammaliaforms → Theriimorpha — out of the dissolved grouping "Cynodonts and mammaliaforms"
- *Fruitafossor*: Various basal mammals → Theriimorpha — out of the dissolved grouping "Various basal mammals"
- *Yeotherium*: Various basal mammals → Theriimorpha — out of the dissolved grouping "Various basal mammals"
- *Fossomanus*: Various basal mammals → Theriimorpha — out of the dissolved grouping "Various basal mammals"
- *Steropodon*: Basal monotremes → Monotremata — out of the dissolved grouping "Basal monotremes"
- *Kollikodon*: Basal monotremes → Monotremata — out of the dissolved grouping "Basal monotremes"
- *Nundasuchus*: Basal pseudosuchians → Pseudosuchia — out of the dissolved grouping "Basal pseudosuchians"
- *Ticinosuchus*: Basal pseudosuchians → Pseudosuchia — out of the dissolved grouping "Basal pseudosuchians"
- *Qianosuchus*: Basal poposauroids → Poposauroidea — out of the dissolved grouping "Basal poposauroids"
- *Benggwigwishingasuchus*: Basal poposauroids → Poposauroidea — out of the dissolved grouping "Basal poposauroids"
- *Mandasuchus*: Basal poposauroids → Poposauroidea — out of the dissolved grouping "Basal poposauroids"
- *Poposaurus*: Poposauridae and Shuvosauridae → Poposauroidea — out of the dissolved grouping "Poposauridae and Shuvosauridae"
- *Smok*: Uncertain position → Poposauroidea — out of the dissolved grouping "Uncertain position"
- *Batrachotomus*: Basal loricatans → Rauisuchia — out of the dissolved grouping "Basal loricatans"
- *Decuriasuchus*: Basal loricatans → Rauisuchia — out of the dissolved grouping "Basal loricatans"
- *Heptasuchus*: Basal loricatans → Rauisuchia — out of the dissolved grouping "Basal loricatans"
- *Prestosuchus*: Basal loricatans → Rauisuchia — out of the dissolved grouping "Basal loricatans"
- *Saurosuchus*: Basal loricatans → Rauisuchia — out of the dissolved grouping "Basal loricatans"
- *Fasolasuchus*: Basal loricatans → Rauisuchia — out of the dissolved grouping "Basal loricatans"
- *Youngosuchus*: Basal loricatans → Rauisuchia — out of the dissolved grouping "Basal loricatans"
- *Etjosuchus*: Basal loricatans → Rauisuchia — out of the dissolved grouping "Basal loricatans"
- Gracilisuchidae: Erpetosuchidae and Gracilisuchidae → Pseudosuchia — out of the dissolved grouping "Erpetosuchidae and Gracilisuchidae"
- Erpetosuchidae: Erpetosuchidae and Gracilisuchidae → Pseudosuchia — out of the dissolved grouping "Erpetosuchidae and Gracilisuchidae"
- *Lagosuchus*: Basal dinosauromorphs → Avemetatarsalia — out of the dissolved grouping "Basal dinosauromorphs"
- *Marasuchus*: Basal dinosauromorphs → Avemetatarsalia — out of the dissolved grouping "Basal dinosauromorphs"
- *Saltopus*: Basal dinosauromorphs → Avemetatarsalia — out of the dissolved grouping "Basal dinosauromorphs"
- *Pseudotribos*: Basal mammaliaforms → Mammaliamorpha — out of the dissolved grouping "Basal mammaliaforms"
- *Oxyrhabdium*: Colubroidea → Caenophidia — out of the dissolved grouping "Colubroidea (uncertain position)"
- *Diandongosuchus*: Basal phytosaurs → Phytosauria — out of the dissolved grouping "Basal phytosaurs"
- *Thrinaxodon*: Basal cynodonts → Cynodontia — out of the dissolved grouping "Basal cynodonts"
- *Dvinia*: Basal cynodonts → Cynodontia — out of the dissolved grouping "Basal cynodonts"
- *Procynosuchus*: Basal cynodonts → Cynodontia — out of the dissolved grouping "Basal cynodonts"
- *Vetusodon*: Basal cynodonts → Cynodontia — out of the dissolved grouping "Basal cynodonts"
- *Galesaurus*: Basal cynodonts → Cynodontia — out of the dissolved grouping "Basal cynodonts"
- *Breugnathair*: Jurassic squamates → Ophidia — out of the dissolved grouping "Jurassic squamates (uncertain position)"
- *Vancleavea*: Vancleaveidae and relatives → Archosauriformes — out of the dissolved grouping "Vancleaveidae and relatives"
- *Litorosuchus*: Vancleaveidae and relatives → Archosauriformes — out of the dissolved grouping "Vancleaveidae and relatives"
- *Kranosaura*: Other archosauriforms → Archosauriformes — out of the dissolved grouping "Other archosauriforms (uncertain position)"
- *Polymorphodon*: Other archosauriforms → Archosauriformes — out of the dissolved grouping "Other archosauriforms (uncertain position)"
- *Marcianosuchus*: Other archosauriforms → Archosauriformes — out of the dissolved grouping "Other archosauriforms (uncertain position)"
- *Phthinosuchus*: Uncertain position → Dinocephalia — out of the dissolved grouping "Uncertain position"
- *Biseridens*: Basal anomodonts → Anomodontia — out of the dissolved grouping "Basal anomodonts"
- *Patranomodon*: Basal anomodonts → Anomodontia — out of the dissolved grouping "Basal anomodonts"
- *Anomocephalus*: Basal anomodonts → Anomodontia — out of the dissolved grouping "Basal anomodonts"
- *Tiarajudens*: Basal anomodonts → Anomodontia — out of the dissolved grouping "Basal anomodonts"
- *Otsheria*: Basal anomodonts → Anomodontia — out of the dissolved grouping "Basal anomodonts"
- *Suminia*: Basal anomodonts → Anomodontia — out of the dissolved grouping "Basal anomodonts"
- *Ulemica*: Basal anomodonts → Anomodontia — out of the dissolved grouping "Basal anomodonts"
- *Venyukovia*: Basal anomodonts → Anomodontia — out of the dissolved grouping "Basal anomodonts"
- *Galechirus*: Basal anomodonts → Anomodontia — out of the dissolved grouping "Basal anomodonts"
- *Galepus*: Basal anomodonts → Anomodontia — out of the dissolved grouping "Basal anomodonts"
- *Haptodus*: Basal sphenacodonts → Sphenacodontidae — out of the dissolved grouping "Basal sphenacodonts"
- *Palaeohatteria*: Basal sphenacodonts → Sphenacodontidae — out of the dissolved grouping "Basal sphenacodonts"
- *Pantelosaurus*: Basal sphenacodonts → Sphenacodontidae — out of the dissolved grouping "Basal sphenacodonts"
- *Cutleria*: Basal sphenacodonts → Sphenacodontidae — out of the dissolved grouping "Basal sphenacodonts"
- *Asaphestera*: Uncertain position → Diadectomorpha — out of the dissolved grouping "Uncertain position"
- *Ichthyostega*: Devonian stem tetrapods → Tetrapoda — out of the dissolved grouping "Devonian stem tetrapods"
- *Aulorhamphus*: Eocene fossils → Syngnathiformes — out of the dissolved grouping "Eocene fossils"
- *Gerpegezhus*: Eocene fossils → Syngnathiformes — out of the dissolved grouping "Eocene fossils"
- *Pterygocephalus*: Eocene fossils → Syngnathiformes — out of the dissolved grouping "Eocene fossils"
- *Rhamphosus*: Eocene fossils → Syngnathiformes — out of the dissolved grouping "Eocene fossils"
- *Australyichthys*: Unidentified → Syngnathiformes — out of the dissolved grouping "Unidentified"
- *Charnia*: Ediacaran biota → Metazoa — out of the dissolved grouping "Ediacaran biota (uncertain position)"
- *Dickinsonia*: Ediacaran biota → Metazoa — out of the dissolved grouping "Ediacaran biota (uncertain position)"

</details>
## Later changes

- 2026-11-17 — Revueltosauridae: Aetosauria → Pseudosuchia. *Revueltosaurus* is the sister group of aetosaurs, not one of them (Parker 2005, 2022, cited in the Revueltosauridae entry); PBDB has no record of the family. A node "Aetosauriformes" would place it more precisely.

## Pseudosuchia restructured as a phylogeny (2026-11-17)

Owner: the tree must be an approximate phylogeny of nested clades, as in the Pterosauria volume. Structure from
Nesbitt (2011) for the pseudosuchian backbone, Leardi (2025) for early crocodylomorphs, Bronzati et al. (2012)
for crocodyliforms, the aetosaur and crocodilian cladograms of the cited Wikipedia revisions
(`data/raw/tree/cladograms_2026-11-17.json`), each checked against PBDB. Genera sit in the most exclusive clade
the sources agree on; where they disagree, in the deepest shared clade with an *incertae sedis* note.

- Suchia added in Pseudosuchia — Nesbitt 2011, as reproduced in the cited Wikipedia revision of Pseudosuchia, and PBDB
- Paracrocodylomorpha added in Suchia — Nesbitt 2011, as reproduced in the cited Wikipedia revision of Pseudosuchia, and PBDB
- Loricata added in Paracrocodylomorpha — Nesbitt 2011, as reproduced in the cited Wikipedia revision of Pseudosuchia, and PBDB
- Gracilisuchidae: Pseudosuchia → Suchia — Nesbitt 2011, as reproduced in the cited Wikipedia revision of Pseudosuchia, and PBDB
- Revueltosauridae: Pseudosuchia → Suchia — Nesbitt 2011, as reproduced in the cited Wikipedia revision of Pseudosuchia, and PBDB
- Aetosauria: Pseudosuchia → Suchia — Nesbitt 2011, as reproduced in the cited Wikipedia revision of Pseudosuchia, and PBDB
- *Ticinosuchus*: Pseudosuchia → Suchia — Nesbitt 2011, as reproduced in the cited Wikipedia revision of Pseudosuchia, and PBDB
- Poposauroidea: Pseudosuchia → Paracrocodylomorpha — Nesbitt 2011, as reproduced in the cited Wikipedia revision of Pseudosuchia, and PBDB
- *Heptasuchus*: Rauisuchia → Paracrocodylomorpha — PBDB
- *Batrachotomus*: Rauisuchia → Loricata — Nesbitt 2011, as reproduced in the cited Wikipedia revision of Pseudosuchia, and PBDB
- *Prestosuchus*: Rauisuchia → Loricata — Nesbitt 2011, as reproduced in the cited Wikipedia revision of Pseudosuchia, and PBDB
- *Saurosuchus*: Rauisuchia → Loricata — Nesbitt 2011, as reproduced in the cited Wikipedia revision of Pseudosuchia, and PBDB
- *Fasolasuchus*: Rauisuchia → Loricata — Nesbitt 2011, as reproduced in the cited Wikipedia revision of Pseudosuchia, and PBDB
- *Etjosuchus*: Rauisuchia → Loricata — Nesbitt 2011, as reproduced in the cited Wikipedia revision of Pseudosuchia, and PBDB
- Rauisuchidae: Rauisuchia → Loricata — Nesbitt 2011, as reproduced in the cited Wikipedia revision of Pseudosuchia, and PBDB
- Crocodylomorpha: Pseudosuchia → Loricata — Nesbitt 2011, as reproduced in the cited Wikipedia revision of Pseudosuchia, and PBDB
- *Decuriasuchus*: Rauisuchia → Suchia — PBDB places it in Suchia
- *Youngosuchus*: Rauisuchia → Suchia — former "rauisuchian", not resolved further in PBDB
- Rauisuchia removed — paraphyletic grade ("rauisuchians"); its members are loricatans or poposauroids (Nesbitt 2011)
- Solidocrania added in Crocodylomorpha — Leardi 2025 (Crocodylomorpha revision) and PBDB
- Crocodyliformes: Crocodylomorpha → Solidocrania — Leardi 2025; PBDB
- *Junggarsuchus*: Crocodylomorpha → Solidocrania — Leardi 2025; PBDB
- Protosuchidae added in Crocodyliformes — Bronzati et al. 2012 (Crocodyliformes revision) and PBDB
- Gobiosuchidae added in Crocodyliformes — Bronzati et al. 2012 and PBDB
- *Protosuchus*: Protosuchia → Protosuchidae — PBDB; Bronzati et al. 2012
- *Hoplosuchus*: Protosuchia → Protosuchidae — PBDB; Bronzati et al. 2012
- *Orthosuchus*: Protosuchia → Protosuchidae — PBDB; Bronzati et al. 2012
- *Gobiosuchus*: Protosuchia → Gobiosuchidae — PBDB; Bronzati et al. 2012
- *Zaraasuchus*: Protosuchia → Gobiosuchidae — PBDB; Bronzati et al. 2012
- *Pedeticosaurus*: Protosuchia → Crocodyliformes — former "protosuchian"; no family agreed
- *Stegomosuchus*: Protosuchia → Crocodyliformes — former "protosuchian"; no family agreed
- *Sichuanosuchus*: Protosuchia → Crocodyliformes — former "protosuchian"; no family agreed
- *Fruitachampsia*: Protosuchia → Crocodyliformes — former "protosuchian"; no family agreed
- Protosuchia removed — a grade of early crocodyliforms, not a clade (cited Wikipedia revision); replaced by Protosuchidae and Gobiosuchidae
- Mesoeucrocodylia added in Crocodyliformes — PBDB; Notosuchia + Neosuchia (Metasuchia in Bronzati et al. 2012)
- Notosuchia: Crocodyliformes → Mesoeucrocodylia — PBDB; Bronzati et al. 2012
- Neosuchia: Crocodyliformes → Mesoeucrocodylia — PBDB; Bronzati et al. 2012
- Thalattosuchia: Crocodyliformes → Crocodylomorpha — position debated (within Neosuchia or among early crocodylomorphs; cited Wikipedia revision); PBDB places it in Crocodylomorpha — deepest shared clade
- Peirosauridae: Notosuchia → Mesoeucrocodylia — inside Notosuchia in some analyses (2014 on), outside in others (Bronzati et al. 2012; PBDB) — deepest shared clade
- Longirostres added in Crocodylia — molecular phylogenies (Crocodylia revision) and PBDB: crocodiles and gharials closer to each other than to alligators
- Crocodyloidea: Crocodylia → Longirostres — molecular phylogenies; PBDB
- Gavialoidea: Crocodylia → Longirostres — molecular phylogenies; PBDB
- Gavialidae added in Gavialoidea — Gavialoidea revision cladogram (Gavialis + Tomistoma) and PBDB (with tomistomines and gryposuchines)
- *Gavialis*: Gavialoidea → Gavialidae — PBDB; Gavialoidea revision
- *Tomistoma*: Gavialoidea → Gavialidae — PBDB; Gavialoidea revision
- *Gryposuchus*: Gavialoidea → Gavialidae — PBDB; Gavialoidea revision
- *Piscogavialis*: Gavialoidea → Gavialidae — PBDB; Gavialoidea revision
- *Hanyusuchus*: Gavialoidea → Gavialidae — PBDB; Gavialoidea revision
- *Rhamphosuchus*: Gavialoidea → Gavialidae — PBDB; Gavialoidea revision
- *Toyotamaphimeia*: Gavialoidea → Gavialidae — PBDB; Gavialoidea revision
- *Megadontosuchus*: Gavialoidea → Gavialidae — PBDB; Gavialoidea revision
- Planocraniidae: Crocodylia → Eusuchia — recovered inside Crocodylia by Rio & Mannion 2021, outside by other analyses (cited Wikipedia revision) — deepest shared clade
- *Aetosauroides*: Aetosaurinae → Aetosauria — outside Stagonolepididae/Aetosauridae (aetosaur cladogram in the cited revision; PBDB)
- Desmatosuchia added in Aetosauridae — aetosaur cladogram in the cited Aetosauria revision and PBDB
- *Stagonolepis*: Aetosaurinae → Desmatosuchia — cladogram; PBDB
- Desmatosuchinae: Aetosauridae → Desmatosuchia — cladogram; PBDB
- *Neoaetosauroides*: Aetosaurinae → Desmatosuchinae — cladogram; PBDB
- *Rioarribasuchus*: Desmatosuchinae → Typothoracinae — cladogram (Paratypothoracisini); PBDB
- *Lotosaurus*: Ctenosauriscidae → Poposauroidea — its own lineage (Lotosauridae), not a ctenosauriscid (Nesbitt 2011 cladogram in the Poposauroidea revision)

## Kept against PBDB (open questions for reviewers)

- **PBDB homonyms**, not real conflicts: *Archaea* (a spider genus in PBDB), Proboscidea (an insect group), Booidea, and genera such as *Lachesis*, *Regina*, *Aspidura*, *Hemiaspis*, *Cystophora*, *Trichechus*, *Cynocephalus*, *Gordonia*, *Rubidgea*, *Burnetia*, *Murina*, *Cuniculus*.
- **Snakes**: PBDB keeps an older scheme (e.g. vipers, elapids and lamprophiids in a broad Colubroidea, pythons and sand boas in Boidae). The tree follows the current molecular families (Viperidae, Elapoidea, Pythonidae, Erycidae, Charinidae…).
- **Feliform carnivores**: Herpestidae, Eupleridae and Hyaenidae stay in Herpestoidea (molecular classification); PBDB puts them in Viverroidea.
- **South American native ungulates** (Notoungulata, Astrapotheria, Pyrotheria, Xenungulata): PBDB places them in Afrotheria; collagen and molecular studies relate at least notoungulates and litopterns to Perissodactyla (Panperissodactyla). Kept in Meridiungulata as in the tree; the monophyly of Meridiungulata itself is doubtful.
- **Archelosauria vs Archosauromorpha**: PBDB nests turtles within Archosauromorpha (Archelosauria inside it); the tree keeps Archosauromorpha inside Archelosauria (turtles as its sister). Both views are current.
- **Phytosauria**: PBDB places it in Pseudosuchia; recent analyses often find it just outside Archosauria. Kept where it was.
- **Silesauridae** (PBDB: stem ornithischians), **Heterodontosauria** (PBDB: in Ornithopoda), **Desmostylia** (PBDB: in Perissodactyla), **Viperinae** (PBDB: in Crotalinae), **Homalopsidae** (PBDB: in Colubridae), **Erycidae** (PBDB: in Boidae), **Paralligatoridae** (PBDB: in Eusuchia), **Barbourofelidae** (PBDB: in Nimravidae), **Estemmenosuchidae** (PBDB: Gorgonopsia): kept, the literature is divided or disagrees with PBDB.
- **Bovid, cricetid, armadillo and sloth families/subfamilies**: PBDB lumps several (e.g. bovid tribes in Antilopinae, voles and New World rats in Cricetinae, armadillos in Dasypodidae); the tree keeps the separate groups recognised by current mammal classifications.
- **Archaic eutherians** (Arctocyonidae, Mesonychia, Periptychidae, Triisodontidae, Pantodonta, Pantolesta, Tillodontia, Taeniodonta, Dinocerata, Leptictida, Anagaloidea…): now directly in Eutheria; PBDB puts several in Laurasiatheria, but their placement is very uncertain.
- **Theriimorpha**: the tree uses it for several Mesozoic mammal groups; its contents should be checked against current definitions.
- Single genera where PBDB and recent work disagree and the tree was kept: *Eomaia*, *Sinodelphys*, *Asaphestera*, *Chilesaurus*, *Gualicho*, *Sciurumimus*, *Saltopus*, *Dickinsonia*, *Cryolophosaurus*, *Pseudotribos*, and genera PBDB puts deeper than the tree (e.g. titanosaurs in Saltasauroidea, anoplotheriids in Tylopoda, herpetotheriids in Marsupialia).

## Pseudosuchia becomes a volume (2026-11-17)
The 59 clade nodes of Pseudosuchia left `backbone.json` for `entries/pseudosuchia/clades` (same structure as
above). Ids with a prefix were shortened to the clade name in lower case (e.g. `notosuchia__sebecosuchia` →
`sebecosuchia`, `crocodylia__alligatoroidea__alligatoridae` → `alligatoridae`); the backbone genus nodes now
point to the new ids.

## Misspelled genus nodes of Pseudosuchia (2026-11-21)
Backbone genus nodes with misspelled names were replaced by entries under the valid spelling (PBDB and English Wikipedia):
Xilosuchus → Xilousuchus, Pseudohesperosuchus → Pseudhesperosuchus, Fruitachampsia → Fruitachampsa,
Gracilineusteus → Gracilineustes, Racheosaurus → Rhacheosaurus, Phosphatosuchus → Phosphatosaurus.
Pelagosuchus was a duplicate of Pelagosaurus (already an entry) and was removed.


## Euphorosuchus replaced by Eosphorosuchus (2026-11-21)
The backbone node "Euphorosuchus" had no source in PBDB or English Wikipedia. The 2026 genus Eosphorosuchus (Margulis-Ohnuma et al., Chinle Formation, New Mexico) is probably the intended name. The node was removed and Eosphorosuchus got a genus entry in Crocodylomorpha (source: the naming paper, Proceedings of the Royal Society B 2026).

## 2026-11-22 — Sauropodomorpha, batch 3
- Rinconsaurus moved from Lognkosauria to Titanosauria (incertae sedis): the cited sources call it a titanosaurid related to Aeolosaurus (Rinconsauria / Aeolosauridae), none links it to Lognkosauria. PBDB parent is Rinconsauria.

## 2026-11-22 — Thyreophora volume (Ornithischia part A)
- Clade nodes of Thyreophora (Stegosauria, Huayangosauridae, Stegosauridae, Ankylosauria, Ankylosauridae, Nodosauridae) moved from the backbone to `entries/thyreophora`; their ids lost the `parent__` prefix (e.g. `ankylosauria__nodosauridae` → `nodosauridae`) and the waiting genus nodes were re-parented to the new ids.
- Polacanthidae removed as a node and its four genera (Gargoyleosaurus, Gastonia, Mymoorapelta, Polacanthus) placed directly in Ankylosauria until the family gets an entry (the Wikipedia revision could not be read); PBDB lists them as Polacanthidae. A 2023 review (Raven et al.) keeps Polacanthidae as a family within a split of the nodosaurids.

## 2026-11-22 — Marginocephalia volume (Ornithischia part A)
- Clade nodes of Marginocephalia (Ceratopsia, Pachycephalosauria, Psittacosauridae, Leptoceratopsidae, Protoceratopsidae, Ceratopsidae, Centrosaurinae, Chasmosaurinae) moved from the backbone to `entries/marginocephalia`; ids lost the `parent__` prefix (e.g. `ceratopsia__ceratopsidae__centrosaurinae` → `centrosaurinae`) and the waiting genus nodes were re-parented. The volume attaches to Neornithischia.

## 2026-11-23 — Basal thyreophorans out of Ankylosauria (literature over backbone)
Rule of 2026-11-23 (owner): where the backbone and the literature diverge, the literature wins.
- *Scutellosaurus*, *Scelidosaurus*: Ankylosauria → Thyreophora. Both are basal thyreophorans outside Eurypoda in recent analyses (Madzia et al. 2021 and the Thyreophora article cited in `entries/thyreophora/clades/thyreophora.yaml`).
- *Jakapil*: Ankylosauria → Thyreophora, *incertae sedis within Thyreophora*. Riguetti et al. 2022 (Scientific Reports 12:11621, doi:10.1038/s41598-022-15535-6) recover it as a basal thyreophoran outside Eurypoda or as a stem ankylosaur, depending on the data matrix; Fonseca et al. 2024 recover it as a basal ankylosaur. The deepest clade they share is Thyreophora (M2).
- *Laquintasaura*: Ankylosauria → Ornithischia, *incertae sedis within Ornithischia*. Barrett et al. 2014 described it as an early ornithischian, and later work (Baron et al. 2016, cited by Raven & Maidment) treats it as a probable basal thyreophoran; the deepest clade they share is Ornithischia (M2). It belongs to part B (basal ornithischians).
- Kept in Ankylosauria after checking: *Stegouros*, *Kunbarrasaurus*, *Minmi* (Parankylosauria, the earliest branch of Ankylosauria in Soto-Acuña et al. 2021, replicated in later analyses). The doubt noted on 2026-11-22 about Stegouros being outside Ankylosauria is withdrawn.
- *Lesothosaurus* (PBDB: Thyreophora; no backbone node): left out of the Thyreophora volume and reserved for Part B as *incertae sedis within Ornithischia*. Analyses disagree: Butler et al. 2008, Boyd 2015 and Baron et al. 2017a recover it (with *Laquintasaura*) as an early unarmoured thyreophoran, while other analyses place it outside Thyreophora (Yao et al. 2022, eLife 11:e75248, doi:10.7554/eLife.75248, summarising both views); by M2 it sits in the deepest shared clade. It is not written in the Thyreophora volume.

## 2026-11-24 — Ornithischia part B (branch entry/ornithischia-b)
- Volumes Ornithischia, Heterodontosauria and Ornithopoda created; their clade nodes (`ornithischia`, `heterodontosauria`, `ornithopoda`, `ornithopoda__elasmaria`, `__rhabdodontomorpha`, `__dryosauridae`, `__hadrosauridae` and its two subfamilies, `__thescelosauridae`) left the backbone for the clade entries.
- *Daurosaurus*, *Vectidromeus*, *Hypsilophodon*: kept directly in Ornithopoda as *incertae sedis*; the sources disagree (hypsilophodontid, euiguanodontian, neornithischian).
- Basal neornithischians (*Nanosaurus*, *Kulindadromeus*, *Yandusaurus* and others) placed in Ornithischia as *incertae sedis*: no Neornithischia clade is defined in this volume.
- Lesothosaurus, Laquintasaura, Pisanosaurus, Agilisaurus, Hexinlusaurus: *incertae sedis within Ornithischia* (see the 2026-11-23 notes above).

## 2026-11-25 — Ornithopoda subgroups (Iguanodontia and below)

Owner's request: organise the ornithopods in subgroups instead of leaving 87 genera directly in Ornithopoda; follow PBDB
and English Wikipedia. Raw material: `data/raw/tree/clade_sources_2026-11-25_ornithopoda.json` (Wikipedia revisions, texts and
citations; PBDB records and children), downloaded by `.github/workflows/clades.yml`.

New clade entries (all in `entries/ornithopoda/clades/`): Iguanodontia (infraorder), Euiguanodontia, Dryomorpha,
Ankylopollexia, Styracosterna, Iguanodontidae (family), Hadrosauroidea, Tenontosauridae (family). PBDB hierarchy followed:
Ornithopoda → Iguanodontia → Euiguanodontia → Dryomorpha → Ankylopollexia → Styracosterna → Hadrosauroidea → Hadrosauridae.
Existing clades moved: Rhabdodontomorpha → Iguanodontia (Tenontosauridae inside it, as in PBDB and Fonseca et al. 2024),
Elasmaria → Euiguanodontia, Dryosauridae → Dryomorpha, Hadrosauridae → Hadrosauroidea. Thescelosauridae stays in Ornithopoda
(PBDB); Fonseca et al. 2024 put it outside Cerapoda, still to be reviewed.

Genera moved from Ornithopoda to the subgroups: 79, by the PBDB parent of each genus checked against the lead of its English
Wikipedia article. Where the two disagree the genus sits in the deepest clade both share, with `incertae_sedis: true` (M2):
Bolong and Morelladon (Styracosterna), Altirhinus and Ouranosaurus (Ankylopollexia), Choyrodon (Iguanodontia). Not made:
Hadrosauriformes (PBDB: Siamodon, Brighstoneus, Proa, Comptonatus and Hadrosauroidea; the sources give no definition or diagnosis) and
Neoiguanodontia, so their genera sit in Styracosterna and Ankylopollexia, with a curation note; Telmatosauridae (PBDB family of 2026) and
Camptosauridae (PBDB lists no genus in it). Jinzhousaurus (backbone genus) moved to Iguanodontidae (PBDB). Iguanodon sits in
Iguanodontidae, the family defined from it, although PBDB puts it directly in Ankylopollexia. Hypsilophodon, Gideonmantellia, Vectidromeus,
Daurosaurus, Burianosaurus and the three elasmarian-candidates stay in Ornithopoda.

## 2026-11-26 — Theropoda I (non-maniraptoran theropods)

New volume `entries/theropoda1` with 36 clade entries and 254 genus entries. The volume root Theropoda attaches to Saurischia.
Backbone nodes replaced by volume clades were removed: Theropoda, Neotheropoda, Tetanurae, Coelurosauria, Ceratosauria,
Megalosauroidea, Compsognathidae, Megaraptora, Tyrannosauroidea, Ornithomimosauria, the grade Carnosauria, the legacy double-id nodes
of the PBDB-built backbone (e.g. `ceratosauria__abelisauridae`, `tyrannosauroidea__tyrannosauridae__albertosaurinae`) and Deinocheiridae
(no genus of its own: its genera sit in Ornithomimosauria). Maniraptora stays a backbone node below Coelurosauria; maniraptoran groups
(Alvarezsauria, Therizinosauria, Unenlagiidae and the rest of Maniraptora) are not in this volume.
Structure: Averostra → Ceratosauria (Ceratosauridae, Noasauridae, Abelisauridae → Brachyrostra → Furileusauria) and Tetanurae →
Megalosauroidea (Megalosauridae, Spinosauridae → Baryonychinae, Spinosaurinae; Piatnitzkysauridae), Avetheropoda → Allosauroidea
(Allosauridae, Metriacanthosauridae, Carcharodontosauria → Carcharodontosauridae, Neovenatoridae) and Coelurosauria (Tyrannosauroidea
→ Proceratosauridae, Tyrannosauridae → Tyrannosaurinae, Albertosaurinae; Compsognathidae; Ornithomimosauria → Ornithomimidae).
Megaraptora (with Megaraptoridae) is attached directly to Tetanurae: analyses place it among allosauroids or among coelurosaurs (M2).
Backbone genera moved: Eodromaeus and Anteavis → Theropoda (Anteavis has no entry), Chilesaurus → Tetanurae, Ubirajara → Compsognathidae,
Tromerosaurus → Tyrannosauridae; the misspelled node Baryonix was deleted (Baryonyx has an entry).
Placement rule as in the Ornithopoda review: PBDB parent checked against the lead of the English Wikipedia article; where they differ the
genus sits in the deepest clade both share with `incertae_sedis: true`. Left out of the volume: Anteavis, Protoavis, Sauropus,
Saurornithoides, Himeoolithus, Ovoraptor, Yaverlandia (not theropods of this volume or not valid genera in the sources used).

## 2026-11-27 — Theropoda II (non-avian maniraptorans)

New volume `entries/theropoda2` with 15 clade entries and 193 genus entries. The volume root Maniraptora attaches to Coelurosauria
(volume Theropoda I). The backbone clade nodes `maniraptora`, `maniraptora__paraves`, `maniraptora__alvarezsauria`,
`maniraptora__therizinosauria`, `maniraptora__oviraptorosauria` (+ `__caenagnathidae`, `__oviraptoridae`), `maniraptora__scansoriopterygidae`
and the paravian families (`maniraptora__paraves__anchiornithidae`, `__dromaeosauridae` with `__halszkaraptorinae`, `__microraptoria`,
`__eudromaeosauria`, `__unenlagiidae`, `__troodontidae`) became volume clades with short ids; Avialae stays a backbone node, now below
`paraves`. 93 backbone genus nodes were replaced by entries.
Structure (kept from the backbone, which already follows recent analyses, Wikipedia revisions of 2026-11-14/16): Maniraptora →
Alvarezsauria, Therizinosauria, Oviraptorosauria (Caenagnathidae, Oviraptoridae), Scansoriopterygidae, Paraves (Anchiornithidae,
Dromaeosauridae → Halszkaraptorinae, Microraptoria, Eudromaeosauria; Unenlagiidae; Troodontidae; Avialae).
**Kept against PBDB:** PBDB puts Alvarezsauroidea and Therizinosauria outside its Maniraptora; recent analyses put them inside
(Maniraptora revision 1354465156; Meso et al. 2025). Unenlagiidae stays a family of Paraves (PBDB: Unenlagiinae in Dromaeosauridae),
following Motta et al. 2020, 2025 (M2). Anchiornis moves from Troodontidae (PBDB) to Anchiornithidae (Foth and Rauhut 2017).
Not made (M6): Alvarezsauridae, Therizinosauridae, Caudipterygidae and the eudromaeosaur, troodontid and oviraptorid subfamilies
(PBDB Velociraptorinae, Dromaeosaurinae, Saurornitholestinae, Troodontinae, Jinfengopteryginae, Sinovenatorinae, Citipatinae,
Heyuanninae…): their composition varies between analyses and the 2026-11-16 clade sources hold no fixed revision for them, so their
genera sit in the family or clade above.
Placement rule as in Theropoda I: PBDB parent checked against the lead of the English Wikipedia article; where they differ the genus
sits in the deepest clade both share with `incertae_sedis: true` (29 genera): Archaeornithoides, Dakotaraptor, Migmanychion and
Yixianosaurus (Maniraptora); Balaur, Changzhousaurus, Elopteryx (PBDB Alvarezsauridae), Imperobator, Jinfengopteryx, Overoraptor,
Pamparaptor, Paronychodon, Pedopenna, Pneumatoraptor, Pyroraptor, Rahonavis, Richardoestesia, Shanag, Xiaotingia and Zhongornis
(Paraves); Eshanosaurus and Fukuivenator (Therizinosauria); Haplocheirus (Alvarezsauria); Microvenator, Nankangia and Ningyuansaurus
(Oviraptorosauria); Itemirus and Nuthetes (Dromaeosauridae); Zapsalis (Eudromaeosauria).
Still in the backbone, waiting for entries (not valid genera of the PBDB harvest base): Aorun (Alvarezsauria), Infernogallus
(Caenagnathidae), Aurornis (Anchiornithidae), Norellraptor (Troodontidae).

## 2026-11-27 — Theropoda II: genera found by Wikipedia or waiting in the backbone

Written from Wikipedia revisions and the harvested papers (no PBDB record): Infernogallus (Caenagnathidae), Aorun and Manipulonyx
(Alvarezsauria; Aorun and Shishugounykus incertae sedis: coelurosaur/carnosaur/alvarezsaur disagreement), Norellraptor (Microraptoria),
Dinevenator (Troodontidae), Kank (Unenlagiidae), Fujianvenator (Anchiornithidae), Koparion (Troodontidae, incertae sedis),
Bradycneme (Maniraptora, incertae sedis; possible synonym of Elopteryx), Ornithodesmus (Dromaeosauridae, incertae sedis).
Sent to excluded.yaml: Aurornis (junior synonym of Anchiornis, Pei et al. 2017; its backbone node was removed), Heptasteornis,
Ojoraptorsaurus, Dalianraptor, Kakuru (nomina dubia per Wikipedia), Tiantaisaurus (nomen nudum).

## 2026-11-27 — Avialae volume (Mesozoic birds outside the crown)
Sources: English Wikipedia revisions of the clade articles and their cladograms (data/raw/tree/clade_sources_2026-11-27_avialae.json),
checked against PBDB parents (data/raw/avialae/pbdb_genera.json). The backbone node Avialae became the volume root (attached to
Paraves) and Archaeopterygidae a volume clade. Structure: Avialae → Archaeopterygidae, Jeholornithiformes, Pygostylia;
Pygostylia → Confuciusornithidae, Jinguofortisidae, Omnivoropterygidae (Sapeornis), Ornithothoraces; Ornithothoraces →
Enantiornithes (Pengornithidae, Longipterygidae, Bohaiornithidae, Avisauridae in the narrow sense), Ornithuromorpha
(Hongshanornithidae, Songlingornithidae, Gansuidae, Schizoouridae, Ornithurae → Hesperornithes, Ichthyornithes).
- Aves (crown group, backbone node): Avialae → Ornithurae — Ornithurae is the smallest clade of Ichthyornis, Hesperornis and Vultur (Benito et al. 2022, via Wikipedia).
- Families not used (no consensus in the cited revisions; genera placed directly in Enantiornithes): Alexornithidae, Cathayornithidae,
  Cuspirostrisornithidae, Eoenantiornithidae, Gobipterygidae, Enantiornithidae, Alethoalaornithidae, Euenantiornithes; in Hesperornithes
  the families Hesperornithidae, Baptornithidae and Brodavidae are not separated; Cimolopterygidae genera sit in Ornithurae incertae sedis.
- Kept against PBDB (literature wins): Jibeinia (PBDB Confuciusornithidae → Enantiornithes, incertae sedis); Songlingornis (PBDB
  Hongshanornithidae → Songlingornithidae, its type genus); Yixianornis (PBDB Hongshanornithidae → Ornithuromorpha, incertae sedis);
  Evgenavis (PBDB Enantiornithes → Pygostylia, incertae sedis, O'Connor et al. 2014); Zhyraornis and Liaoningornis (→ Ornithothoraces,
  incertae sedis: enantiornithine vs euornithine); Alamitornis and Xinghaiornis (PBDB Ornithothoraces → Ornithuromorpha, Euornithes
  cladogram); Mystiornis and Yandangornis (→ Avialae, incertae sedis); Halimornis (PBDB Avisauridae → Enantiornithes).
- Left for the Aves volumes as crown or probable crown birds: Asteriornis, Vegavis, Teviornis, Pujatopouli, Polarornis, Neogaeornis,
  Lonchodytes, Torotix, Tytthostonyx, Maaqwi, Gallornis (possible galloanseran), Palintropus, Graculavus, Palaeotringa, Telmatornis,
  Laornis, Volgavis.

## 2026-11-28 — Aves I volume (Palaeognathae and Galloanserae)
Sources: English Wikipedia revisions of the clade articles (data/raw/tree/clade_sources_2026-11-28_aves1.json) checked against
PBDB families (data/raw/aves1/pbdb_genera.json). The backbone node Aves became the root of the volume (attached to Ornithurae of
the Avialae volume); Struthio moved from Aves to Struthionidae. Structure: Aves → Palaeognathae (Lithornithidae, Tinamidae,
Struthionidae, Rheidae, Casuariidae with the emu, Apterygidae, Dinornithiformes, Aepyornithidae, Ergilornithidae), Neognathae →
Galloanserae (Anseriformes → Anhimidae, Anseranatidae, Anatidae, Presbyornithidae; Galliformes → Megapodiidae, Cracidae, Numididae,
Odontophoridae, Phasianidae; Gastornithiformes, Dromornithidae and Sylviornithidae directly in Galloanserae). Passeriformes stays a
backbone node under Aves until the Neoaves volumes.
- Not separated: moa families (Dinornithidae, Emeidae, Megalapterygidae), anatid and phasianid subfamilies and tribes, Meleagrididae and
  Tetraonidae (in Phasianidae), stem galliform families (Gallinuloididae, Quercymegapodiidae, Paraortygidae, Waltonortygidae: in Galliformes).
- Kept against PBDB: Diogenornis (PBDB Rheidae → Palaeognathae, incertae sedis); Brontornis (PBDB Anseriformes → Neognathae, incertae
  sedis: phorusrhacid vs galloanseran); vegaviids Vegavis, Polarornis, Maaqwi, Neogaeornis, Australornis (→ Neognathae, incertae sedis);
  Zhylgaia (PBDB Presbyornithidae → Anseriformes, incertae sedis); Pachystruthio kept as a genus (PBDB synonym of Struthio; the
  Struthionidae revision treats it as valid).
- Left out: Geranoididae (Geranoides, Paragrus, Geranodornis, Palaeophasianus, Galligeranoides, Eogeranoides) and Eonessa, gruiform-like
  birds for a later Neoaves volume.

## 2026-11-28 — Aves II volume (waterbirds and shorebirds)
Sources: English Wikipedia clade revisions (data/raw/tree/clade_sources_2026-11-28_aves2.json) checked against PBDB families
(data/raw/aves2/pbdb_genera.json). Root Neoaves attached to Neognathae (Aves I); the backbone node Passeriformes moved from Aves to
Neoaves. Structure: Neoaves → Charadriiformes (Scolopacidae, Laridae, Alcidae, Charadriidae, Glareolidae, Jacanidae, Recurvirostridae,
Turnicidae, Burhinidae; small families directly in the order) and Aequornithes (Gaviiformes, Sphenisciformes, Procellariiformes →
Procellariidae, Diomedeidae, storm petrels directly; Ciconiidae directly in Aequornithes; Pelecaniformes → Ardeidae,
Threskiornithidae, Pelecanidae, hamerkop directly; Suliformes → Sulidae, Phalacrocoracidae, Anhingidae, Fregatidae, Plotopteridae).
- Left out: Late Cretaceous Graculavus, Palaeotringa, Laornis (charadriiform-like, position uncertain), Cimolopterygidae (in the Avialae
  volume), Gallornis, Cladornis and Cruschedula, Palaeochenoides (pelagornithid relative), Eocathartes (page redirects to Strigogyps),
  and genera of families outside this volume (Elopterygidae, Dakotornithidae, Marinavidae, Protoplotidae, Rhegminornithidae,
  Scaniornithidae, Tytthostonychidae).

## 2026-11-29 — Aves III volume (pigeons, cuckoos, nightbirds, rails and relatives)
Sources: English Wikipedia clade revisions (data/raw/tree/clade_sources_2026-11-29_aves3.json) checked against PBDB families
(data/raw/aves3/pbdb_genera.json) and Catalogue of Life families (col_living.json). Seven top clades directly in Neoaves (Aves II):
Mirandornithes (Phoenicopteriformes → Phoenicopteridae, Palaelodidae; Podicipediformes), Columbimorphae (Columbiformes,
Pterocliformes, Mesitornithiformes), Otidimorphae (Otidiformes, Cuculiformes, Musophagiformes), Strisores (Caprimulgidae,
Podargidae; potoos, oilbird and owlet-nightjars directly; Apodiformes → Apodidae, Trochilidae, Aegialornithidae; treeswifts,
Jungornithidae and Eocypselus directly), Opisthocomiformes, Gruiformes (Rallidae, Gruidae, Aramidae, Heliornithidae,
Messelornithidae; trumpeters, flufftails, Nesotrochis, Eogruidae and Parvigruidae directly) and Eurypygimorphae (Phaethontiformes
with Prophaethontidae; Eurypygiformes).
- Kept against PBDB: Musophagidae (PBDB Cuculiformes) → Musophagiformes, with the Musophagiformes revision; Eurypygidae (PBDB
  Gruiformes) → Eurypygiformes, with the Eurypygiformes revision; Dididae and Peristeridae (PBDB families) → Columbiformes, as
  members of Columbidae in the Columbidae revision.
- Moved to Aves IV (Cariamiformes, with the Cariamiformes revision): Phorusrhacidae, Bathornithidae, Idiornithidae, Hermosiornithidae,
  Ameghinornithidae and Salmilidae, which PBDB lists under Gruiformes; Lavocatavis (PBDB Gruiformes, no family), described as a
  phorusrhacid.
- Not separated (M6, fewer than two genera written): Aegothelidae, Nyctibiidae, Steatornithidae, Hemiprocnidae, Jungornithidae,
  Psophiidae, Sarothruridae, Rhynochetidae, Prophaethontidae and the coucal/ani families inside Cuculiformes.

## 2026-11-29 — Aves IV volume (Telluraves without Passeriformes)
Sources: English Wikipedia clade revisions (data/raw/tree/clade_sources_2026-11-29_aves4.json) checked against PBDB families
(data/raw/aves4/pbdb_genera.json, and data/raw/aves3/pbdb_genera.json for the cariamiforms) and Catalogue of Life families. Root
Telluraves attached to Neoaves (Aves II); the backbone node Passeriformes moved from Neoaves to Psittacopasserae. Structure:
Telluraves → Accipitrimorphae (Cathartiformes → Cathartidae, Teratornithidae; Accipitriformes → Accipitridae, osprey and secretarybird
directly), Strigiformes (Strigidae, Sophiornithidae; barn owls and other families directly), Coraciimorphae (Coliiformes,
Leptosomiformes, Trogoniformes, Bucerotiformes → Bucerotidae; Coraciiformes → Alcedinidae, Momotidae, Brachypteraciidae, Meropidae;
Piciformes → Picidae, Bucconidae, Ramphastidae, Galbulidae, Lybiidae, Indicatoridae), Australaves (Cariamiformes → Cariamidae,
Phorusrhacidae, Bathornithidae; Falconiformes → Falconidae; Psittacopasserae → Psittaciformes → Psittaculidae, Psittacidae, Cacatuidae,
Halcyornithidae directly in Psittacopasserae).
- Kept against PBDB: Phorusrhacidae, Bathornithidae, Idiornithidae, Hermosiornithidae, Ameghinornithidae, Salmilidae (PBDB
  Gruiformes) → Cariamiformes, with the Cariamiformes revision; Lavocatavis → Phorusrhacidae; Teratornithidae (PBDB Falconiformes) →
  Cathartiformes, with the Cathartiformes and Teratornithidae revisions; Sagittariidae and Pandionidae (PBDB Falconiformes) →
  Accipitriformes, with the Accipitriformes revision; Buteonidae (PBDB family) → Accipitridae; Halcyornithidae and Messelasturidae
  (PBDB Psittaciformes) → Psittacopasserae, with the Halcyornithidae revision.
- Not separated (M6, fewer than two genera written): Tytonidae, Protostrigidae, Todidae, Strigopidae, Idiornithidae, Upupidae,
  Phoeniculidae, Bucorvidae, Coraciidae, Capitonidae, Megalaimidae, Semnornithidae.

## 2026-11-29 — Sauropodomorpha: misspelt node removed
- `g-huryacursor` ("Huryacursor", in Plateosauridae) removed: a misspelling of Huayracursor, now an entry placed in
  Sauropodomorpha as the earliest branch of Bagualosauria (Hechenleitner et al. 2025, Nature).

## 2026-11-29 — Genus nodes without any source removed
- `g-crocodileimus` (Atoposauridae), `g-domicosuchus` (Crocodylomorpha), `g-jichuanlong` (Mamenchisauridae) and
  `g-wudinglong` (Massospondylidae) came from the first prototype; extra harvests of 2026-11-29 found no PBDB record,
  English Wikipedia page or article for any of them, so nothing about them can be sourced (CLAUDE.md §3, rule 1). They are
  listed in `data/census/not_written.yaml` (reason `no source`) and return with an entry once a source is read.

## 2026-11-29 — Ornithischia: nodes without a source or excluded
- `g-huaxiazhulong` (Ankylosauridae) removed: no PBDB, Wikipedia or literature record (listed in not_written.yaml).
- `g-chialingosaurus` (Stegosauridae) removed: a nomen dubium (English Wikipedia revision 1387399148), now in the
  Thyreophora `excluded.yaml`.
- Minmi, a node in Ankylosauria, becomes an entry placed incertae sedis in Thyreophora (Parankylosauria outside
  Ankylosauria and Stegosauria in a recent analysis, via English Wikipedia revision 1385791090).

## 2026-11-29 — Theropoda: Ubirajara removed
- `g-ubirajara` (Compsognathidae) removed: an informal name whose manuscript was withdrawn before publication (English
  Wikipedia, Ubirajara jubatus, revision 1383645964); now a nomen nudum in the Theropoda I `excluded.yaml`.

## 2026-12-02 — Passeriformes: Aves V and Aves VI
- Backbone nodes `passeriformes__acanthisittidae`, `passeriformes__eurylaimides`, `passeriformes__tyranni` and their family
  nodes replaced by the Aves V clades (acanthisittidae, eurylaimides, tyranni, …); their genus nodes still without an entry
  now hang from the volume families.
- Tyranni split into Tyrannida and Furnariida, and Eurylaimides into five families, following the English Wikipedia revisions
  of those clades (data/raw/tree/clade_sources_2026-12-02_aves5.json).
- Aves VI: Passeri with Meliphagoidea, Corvides and Passerides as in the cited revisions (clade_sources_2026-12-02_aves6.json).
  Cracticidae (a family in the Catalogue of Life and PBDB) is treated as the subfamily Cracticinae of Artamidae, as in the
  cited revision; Falcunculus and Prionops (Pachycephalidae and Vangidae in the Catalogue of Life) are placed in their own
  families Falcunculidae and Prionopidae, as in the cited revisions (literature wins).

## 2026-12-03 — Aves IX: bird lineages without a volume (gap harvest of the whole of Aves)
- New volume Aves IX (`entries/aves9`) attached to Aves (clade of Aves I), with five families whose place among the crown
  birds is disputed in the cited sources, each attached directly to Aves: Pelagornithidae (sister of waterfowl in Bourdon 2005
  and stem-anseriforms in the Anseriformes revision; own order Odontopterygiformes in PBDB), Geranoididae (Gruoidea or
  outside it, or close to the palaeognath Palaeotididae per Mayr 2019; Struthioniformes in PBDB), Zygodactylidae (tentatively
  Piciformes in the Piciformes revision; close to passerines per Mayr 2015), Qianshanornithidae (cariamiform-like, affinities
  ambiguous) and Xenerodiopidae (own family, or a synonym of Ardeidae).
- Families with an agreed order go into that order's clade of the existing volumes, as incertae sedis with the family named in
  `placement_note` (no clade entry yet): Psittacopedidae → Psittacopasserae (Mayr 2015); Sandcoleidae → Coliiformes
  (Coliiformes revision); Messelirrisoridae and Laurillardiidae → Bucerotiformes (Bucerotiformes revision); Songziidae →
  Gruiformes (Gruiformes revision); Orthocnemidae → Cariamiformes (Elaphrocnemus revision; PBDB: Ralliformes); Juncitarsus →
  Mirandornithes; Sylphornis → Piciformes; Morsoravidae → Neoaves; Fluvioviridavidae → Aves; Quercypsitta → Psittaciformes
  (Wikipedia: Quercypsittidae, an early parrot offshoot; PBDB: Zygodactylidae); Serudaptus and Pseudasturides →
  Halcyornithidae (Wikipedia; PBDB: Zygodactylidae and Psittaciformes).
- Passerines of uncertain family (Jamna, Wieslochia, Crosnoornis, Jamninkaornis, Resoviaornis, Winnicavis, Kischinskinia,
  Yunnanus, Aeviperditus, Hebe) sit in Psittacopasserae (Aves IV), the deepest clade with an entry that holds Passeriformes,
  which has no clade entry in any volume.
- Literature over PBDB in genus placements: Taubacrex (Quercymegapodiidae, Galliformes; PBDB Rallidae), Hydrotherikornis
  (pan-Alcidae; PBDB Procellariiformes), Querandiornis (Tinamidae; PBDB Aves), Eociconia (Ciconiidae; PBDB Aves), Liptornis
  (uncertain affinities; PBDB Anhingidae), Neanis (Coraciimorphae; PBDB Coraciiformes), Masillaraptor (Falconiformes; PBDB
  Accipitriformes), Aizenogyps (Cathartidae; PBDB Falconiformes), Galligeranoides (Geranoididae; PBDB Palaeotididae).
- PBDB "Aves" genera of Mesozoic age (Platanavis, Proornis) and the Cretaceous Gallornis go to Avialae instead of crown Aves.

## 2026-12-04 — Archosauromorpha, Archosauriformes, Avemetatarsalia I and Herrerasauria volumes
Backbone nodes replaced by volume clades with entries (same ids or the family's plain name): Phytosauria, Parasuchidae, Proterosuchidae, Erythrosuchidae,
Euparkeriidae, Doswelliidae, Proterochampsidae, Aphanosauria, Lagerpetidae, Silesauridae, Herrerasauria, Herrerasauridae, and the genus nodes of every genus written
(Garjania → Garjainia and Jaxtasaurus → Jaxtasuchus were misspelled backbone nodes). Structure follows the cited Wikipedia revisions:
- **Flattened placements (approximation):** the volume Archosauriformes attaches to Archosauriformes, so Euparkeriidae, Doswelliidae and Proterochampsia no longer sit under
  the backbone clade Eucrocopoda (a volume has one attachment); Proterochampsia and Doswelliidae are separate roots because the Wikipedia revision says their union is not settled.
- Phytosauria stays outside Archosauria (as in the backbone note) although the most recent study cited keeps them in Pseudosuchia (M2); Parasuchidae is the clade of nearly all phytosaurs (Kammerer et al. 2015, via the Wikipedia revision), Diandongosuchus is the basal phytosaur outside it.
- Sharovipteryx and Ozimek are placed in Tanystropheidae as incertae sedis (2019 analysis cited in the Sharovipterygidae revision); the family Sharovipterygidae has no clade here.
- Prolacertidae is limited to Prolacerta and Kadimakara in the Wikipedia revision; Malutinisuchus and Vritramimosaurus, which PBDB lists in it, are incertae sedis there.
- Archeopelta and Tarjadia: PBDB lists them in Doswelliidae; the Doswelliidae revision says they were redescribed as erpetosuchids, so they are written in the Pseudosuchia volume.
- Otischalkia: PBDB places it with the rhynchosaurs, the Azendohsauridae revision with the azendohsaurids (dubious); the literature wins, incertae sedis in Azendohsauridae.
- Kept against PBDB/Wikipedia lists but unresolved: Helveticosauridae (proposed family of marine reptiles) stays under Archosauromorpha only because PBDB lists it there.
## 2026-12-03 — Testudinata volume (turtles)
- The backbone leaf `testudines` ("Testudines (turtles)", under Archelosauria) is removed: the new volume `testudinata` attaches
  to `archelosauria` and holds `testudines` as the crown group (Perichelydia > Testudines > Pleurodira, Cryptodira), source:
  English Wikipedia revisions of Testudinata, Mesochelydia and Perichelydia (Joyce 2017 names).
- PBDB parents kept against the literature: Chelonioidea (PBDB: in Cryptodira) sits in Durocryptodira; Trionychoidea in Cryptodira
  outside Durocryptodira; the PBDB order Testudines is split: its stem-turtle members go to Mesochelydia or Perichelydia.
- Analyses disagree on Macrobaenidae, Sinemydidae, Xinjiangchelyidae, Sandownidae, Paracryptodira and Thalassochelydia (stem
  cryptodires or outside the crown group): they stay directly in Mesochelydia (M2).
## 2026-12-05 — Sauropterygia volume
- The backbone node `sauropterygia` (under Diapsida) and its genus node Plesiosaurus are replaced by the volume `sauropterygia`,
  attached to `diapsida`, with two roots: Sauropterygia and Saurosphargidae. Saurosphargidae is a separate root because analyses
  disagree (sister of Thalattosauriformes in Li et al. 2014; inside Sauropterygia in Wolniewicz et al. 2023; both via the cited revision).
- Structure from the cited revisions checked against PBDB: Sauropterygia > Placodontia (Placodontoidea, Cyamodontoidea) and
  Eosauropterygia (Pachypleurosauria, Nothosauroidea, Pistosauroidea > Plesiosauria). Rhomaleosauridae, Pliosauridae and Plesiosauroidea
  sit directly in Plesiosauria because analyses disagree on Pliosauroidea (Rhomaleosauridae revision).
- Literature over PBDB: Placochelys, Psephoderma and Psephosauriscus in Placochelyidae (Placochelyidae revision); Protenodontosaurus in
  Cyamodontidae (Pinna 1990, Cyamodontidae revision); Eretmosaurus in Microcleididae; Chelyoposuchus in Henodontidae.
## 2026-12-05 — Ichthyosauromorpha and Thalattosauria volume
- The backbone node `ichthyosauria` (under Diapsida, "position debated") and its genus node Ichthyosaurus are replaced by the volume
  `ichthyosauromorpha`, attached to `diapsida`, with two roots: Ichthyosauromorpha and Thalattosauria (relationships of thalattosaurs
  unresolved, Thalattosauria revision).
- Structure from the cited revisions checked against PBDB: Ichthyosauromorpha > Hupehsuchia, Ichthyosauriformes > Omphalosauridae,
  Ichthyopterygia > Ichthyosauria > Mixosauridae, Cymbospondylidae, Merriamosauria > Shastasauridae, Toretocnemidae, Parvipelvia >
  Leptonectidae, Thunnosauria > Ichthyosauridae, Ophthalmosauridae (Ophthalmosaurinae, Platypterygiinae). Thalattosauria >
  Askeptosauroidea (Askeptosauridae), Thalattosauroidea.
- Literature over PBDB: Chaohusaurus and Tholodus (PBDB: Omphalosauridae) are early ichthyopterygians; Xinminosaurus (PBDB:
  Omphalosauridae) a cymbospondylid; Malawania (PBDB: Thunnosauria) in Ichthyosauridae (Fischer et al. 2013); Leptonectes,
  Eurhinosaurus and Excalibosaurus (PBDB: Neoichthyosauria) in Leptonectidae; Kazakhstanosaurus in Platypterygiinae.

## 2026-12-06 — Synapsida I volume
- The backbone clades under Synapsida except Cynodontia (Caseasauria, Eothyrididae, Caseidae, Eupelycosauria, Varanopidae,
  Ophiacodontidae, Edaphosauridae, Sphenacodontia, Sphenacodontidae, Therapsida, Biarmosuchia, Burnetiamorpha, Dinocephalia,
  Estemmenosuchidae, Anteosauria, Tapinocephalia, Anomodontia, Dicynodontia, Kannemeyeriiformes, Theriodontia, Gorgonopsia,
  Rubidgeinae, Eutheriodontia, Therocephalia, Lycosuchidae, Scylacosauridae, Eutherocephalia, Akidnognathidae) and their 187
  genus nodes are replaced by the volume `synapsida` (attached to `synapsida`, roots Caseasauria and Eupelycosauria). Backbone
  misspellings removed with their genus nodes: Hoffmeyria, Inostranscevia, Immpumlophantsi, Challibrachion, Viatkogodon,
  Suchogorgodon. Cynodontia keeps its place, now under the volume clade Eutheriodontia.
- Structure from the cited revisions checked against PBDB: Caseasauria > Eothyrididae, Caseidae; Eupelycosauria > Varanopidae,
  Ophiacodontidae, Edaphosauridae, Sphenacodontia > Sphenacodontidae, Therapsida > Biarmosuchia (Burnetiamorpha), Dinocephalia
  (Anteosauria, Tapinocephalidae, Titanosuchidae), Anomodontia (Venyukovioidea, Dicynodontia > Cistecephalidae, Kannemeyeriiformes),
  Theriodontia > Gorgonopsia (Rubidgeinae), Eutheriodontia > Therocephalia (Lycosuchidae, Scylacosauridae, Eutherocephalia >
  Akidnognathidae, Whaitsiidae, Bauriidae).
- Literature over PBDB: Gorgonopsia in Theriodontia (PBDB: Therapsida); Pristerognathidae genera in Scylacosauridae (Pristerognathus
  a scylacosaurid in the Scylacosauridae revision); Moschorhinidae and Annatherapsididae genera in Akidnognathidae; Phthinosuchidae,
  Rhopalodontidae, Driveria, Mastersonia and Dimacrodon in Dinocephalia (queried ones incertae sedis, Dinocephalia revision);
  Homodontosaurus among the eutherocephalians (Baurioidea revision); Scylacosaurus in Scylacosauridae (type genus).
## 2026-12-06 — Early reptiles volume (Sauropsida)
- Backbone nodes Parareptilia (with its genus node Scutosaurus), Eureptilia and Diapsida are replaced by the volume `sauropsida`
  (attached to `sauropsida`); the tree entries of Eureptilia and Diapsida move into the volume. Lepidosauria now hangs from the volume
  clade Lepidosauromorpha; Archelosauria from the volume clade Diapsida.
- Structure from the cited revisions checked against PBDB: Sauropsida > Millerettidae, Bolosauridae, Acleistorhinidae, Procolophonoidea
  (Owenettidae, Procolophonidae), Pareiasauria, Eureptilia > Captorhinidae, Diapsida > Araeoscelidia, Tangasauridae, Weigeltisauridae,
  Drepanosauromorpha, Choristodera (Neochoristodera), Kuehneosauridae, Lepidosauromorpha.
- Literature over PBDB: Eunotosaurus a millerettid (Jenkins et al. 2026; PBDB: Testudinata), Heleophilus a millerettid (Younginidae
  revision), Acerosodontosaurus and Thadeosaurus tangasaurids, Coelurosauravus a weigeltisaurid; Kuehneosauridae kept in Diapsida
  (archosauromorphs in most recent analyses, lepidosauromorphs in older ones); Palaeagama, Saurosternon, Kudnu, Feralisaurus and
  Lacertulus in Diapsida incertae sedis rather than Lepidosauromorpha.
## 2026-12-10 — Synapsida II volume (cynodonts outside Mammalia)
- Backbone clades Cynodontia, Charassognathidae, Cynognathia, Traversodontidae, Probainognathia, Mammaliamorpha, Tritylodontidae,
  Mammaliaformes, Morganucodonta and Docodonta, with their 50 genus nodes, are replaced by the volume `synapsida2` (attached to the
  volume clade Eutheriodontia of Synapsida I, root Cynodontia). The backbone node Mammalia now hangs from the volume clade
  Mammaliaformes, waiting for the Mammalia volumes.
- Structure from the cited revisions checked against PBDB: Cynodontia > Procynosuchidae, Charassognathidae, Epicynodontia >
  Galesauridae, Thrinaxodontidae, Eucynodontia > Cynognathia (Cynognathidae, Gomphodontia > Diademodontidae, Trirachodontidae,
  Traversodontidae > Gomphodontosuchinae, Massetognathinae) and Probainognathia (Chiniquodontidae, Ecteniniidae, Prozostrodontia >
  Dromatheriidae, Tritheledontidae, Brasilodontidae, Mammaliamorpha > Tritylodontidae, Mammaliaformes > Morganucodonta, Docodonta,
  Haramiyida, Kuehneotheriidae).
- Literature over PBDB: Sinognathinae (Sinognathus, Beishanodon) in Trirachodontidae (Trirachodontidae revision; PBDB: Traversodontidae);
  Impidens a trirachodontid (Diademodontidae revision); Sinoconodon and Adelobasileus in Mammaliamorpha outside Mammaliaformes
  (Mammaliaformes and Sinoconodon revisions; PBDB: Mammaliaformes); Tritheledontidae and Brasilodontidae in Prozostrodontia (their
  position inside or outside Mammaliamorpha differs between analyses); docodont families Tegotheriidae and Simpsonodontidae and the
  morganucodont families Morganucodontidae and Megazostrodontidae not used as clades (genera in Docodonta and Morganucodonta);
  Tricuspes, a dromatheriid, moves from Synapsida I (Therapsida) to Dromatheriidae. The shuotheriids (Shuotherium, Pseudotribos),
  Woutersia and Condorodon sit in Mammaliaformes incertae sedis: the cited revisions place them either near the docodontans or
  among the crown mammals.

## 2026-12-10 — Mammalia I volume (crown mammals outside Theria)
- Backbone nodes Monotremata (with Tachyglossidae and Ornithorhynchidae) and Theriimorpha (with Haramiyida, Allotheria,
  Gondwanatheria, Multituberculata, Eutriconodonta, Trechnotheria, Spalacotheroidea, Dryolestoida) and their genus nodes are replaced
  by the volume `mammalia1` (attached to the backbone node Mammalia; roots Australosphenida, Monotremata, Eutriconodonta, Allotheria,
  Trechnotheria). The backbone node Theria now hangs from the volume clade Cladotheria. Misspelled backbone genus nodes removed:
  Voalticotherium (Volaticotherium), Sioconodon (Sinoconodon), Fossomanus (Fossiomanus), Yeotherium; Brasilodon and Adelobasileus
  go to Synapsida II. Theriimorpha is not used: the cited revisions treat the volume's lineages as successive branches of Mammalia.
- Structure from the cited revisions checked against PBDB: Australosphenida > Henosferidae, Ausktribosphenidae; Monotremata >
  Teinolophidae, Steropodontidae, Kollikodontidae, Ornithorhynchidae, Tachyglossidae; Eutriconodonta > Triconodontidae,
  Gobiconodontidae, Amphilestidae; Allotheria > Multituberculata (Paulchoffatiidae, Pinheirodontidae, Allodontidae, Albionbaataridae,
  Eobaataridae, Cimolodonta > Ptilodontoidea (Ptilodontidae, Neoplagiaulacidae, Cimolodontidae), Taeniolabidoidea (Taeniolabididae),
  Djadochtatherioidea (Djadochtatheriidae), Kogaionidae, Microcosmodontidae, Eucosmodontidae), Gondwanatheria (Sudamericidae,
  Ferugliotheriidae), Euharamiyida (Hahnodontidae); Trechnotheria > Spalacotheriidae, Zhangheotheriidae, Tinodontidae, Cladotheria >
  Dryolestida (Dryolestidae, Paurodontidae), Meridiolestida (Mesungulatidae), Amphitheriidae, Peramuridae.
- Monotremata is kept beside Australosphenida, not inside it: the Monotreme and Australosphenida revisions call the grouping disputed.
- Literature over PBDB: Amphidontidae genera (PBDB Symmetrodonta) in Amphilestidae, as eutriconodonts (Amphidontidae revision);
  Kermackodontidae genera (Megaconus, Vilevolodon, Maiopatagium, Xianshou…) in Euharamiyida (their revisions); Lambdopsalidae in
  Taeniolabidoidea and Sloanbaataridae in Djadochtatherioidea (superfamily revisions), not used as clades; Yanoconodon with the
  triconodontids (Jeholodentidae paraphyletic); stem tribosphenidans and zatherians (Aegialodon, Kielantherium, Vincelestes,
  Palaeoxonodon…) in Cladotheria; Thereuodon, Kuehneon and Trishulotherium (PBDB "Symmetrodonta", not a natural group) in Trechnotheria
  incertae sedis.

## 2026-12-10 — Metatheria I volume (metatherians outside Australidelphia)
- Backbone nodes Metatheria, Marsupialia, Didelphimorphia, Didelphidae, Paucituberculata, Caenolestidae, Sparassodonta,
  Polydolopimorphia and Deltatheridiidae and their genus nodes are replaced by the volume `metatheria1` (root Metatheria, attached to
  the backbone node Theria). The backbone node Australidelphia now hangs from the volume clade Marsupialia (Metatheria II replaces
  it); Woodburnodon moves there (a microbiothere, Microbiotheria revision; PBDB and the old tree had it in Paucituberculata).
  Probohyaena, a misspelled duplicate of Proborhyaena, is removed. Sinodelphys stays a backbone genus in Metatheria (kept against
  PBDB, which places it in Eutheria; see above).
- Structure from the cited revisions checked against PBDB: Metatheria > Deltatheroida (Deltatheridiidae), Stagodontidae,
  Herpetotheriidae, Peradectidae, Sparassodonta (Borhyaenidae, Proborhyaenidae, Thylacosmilidae), Polydolopimorphia, Marsupialia >
  Didelphidae (Caluromyinae), Paucituberculata (Caenolestidae). Didelphimorphia is not used (it holds only Didelphidae, M6);
  Ameridelphia is not used (paraphyletic per the cited revisions); Marsupialiformes is not used
  (its Wikipedia title redirects to Metatheria, no separate source).
- Literature over PBDB: Herpetotheriidae and Peradectidae as metatherians outside Marsupialia (their revisions; PBDB: Marsupialia);
  Pappotherium in Deltatheroida (Deltatheroida revision); Eomakhaira and Pampaluctor in Thylacosmilidae (PBDB: Proborhyaenidae
  Thylacosmilinae; Wikipedia); Glironia in Didelphidae outside Caluromyinae (Caluromyinae revision). Families without an article in
  the harvest (Alphadontidae, Pediomyidae, Glasbiidae, Pucadelphyidae, Jaskhadelphyidae, Aquiladelphidae, Anatoliadelphyidae,
  Hathliacynidae, Mayulestidae, Argyrolagidae, Polydolopidae, Prepidolopidae, Bonapartheriidae, Rosendolopidae, Palaeothentidae,
  Abderitidae, Pichipilidae, Derorhynchidae, Protodidelphidae, Sternbergiidae) are not used as clades: their genera sit in the
  next clade up.
## 2026-12-10 — Metatheria II volume (Australidelphia)
- Backbone node Australidelphia with Microbiotheria, Yalkaparidontia, Dasyuromorphia, Peramelemorphia, Notoryctemorphia,
  Diprotodontia and their families and genus nodes is replaced by the volume `metatheria2` (root Australidelphia, attached to
  Marsupialia: the backbone node until Metatheria I is merged, then that volume's clade). Hulitherium, a backbone genus the census
  did not list, is written from its Wikipedia revision; Woodburnodon (backbone node in Paucituberculata) is a microbiothere.
- Structure from the cited revisions checked against PBDB: Australidelphia > Microbiotheria (Microbiotheriidae), Dasyuromorphia
  (Dasyuridae, Thylacinidae, Myrmecobiidae), Peramelemorphia (Peramelidae), Notoryctidae, Diprotodontia > Vombatiformes
  (Vombatidae, Phascolarctidae, Diprotodontidae, Palorchestidae, Thylacoleonidae, Wynyardiidae, Ilariidae), Phalangeridae,
  Burramyidae, Petauridae, Pseudocheiridae, Acrobatidae, Macropodiformes (Macropodidae > Macropodinae, Sthenurinae; Potoroidae,
  Hypsiprymnodontidae, Balbaridae).
- Not used as clades: Phalangeriformes (paraphyletic, Phalangeriformes revision); Phalangeroidea and Petauroidea (their revisions
  give no defining features); Notoryctemorphia and Yalkaparidontia (one family or one genus: Notoryctidae holds both marsupial-mole
  genera, Yalkaparidon sits in Australidelphia); families whose Wikipedia title redirects to a single genus or species
  (Thylacomyidae, Chaeropodidae, Yaralidae, Maradidae, Mukupirnidae, Tarsipedidae, Ektopodontidae, Lagostrophinae) or that have
  no article (Malleodectidae has no features in its revision; Miralinidae, Pilkipildridae): their genera sit in the next clade up.
- Literature over PBDB: Acrobates in Acrobatidae (PBDB: Macropodidae); Barinya in Dasyuromorphia with Malleodectidae (Malleodectidae
  revision; PBDB: Dasyuridae Barinyainae); Lagostrophus and Tjukuru in Macropodidae incertae sedis (PBDB: Sthenurinae; the
  banded hare-wallaby and Sthenurinae revisions disagree); Gaylordia (PBDB Malleodectidae, but Brazilian) in Australidelphia
  incertae sedis.
## 2026-12-11 — Afrotheria volume
- Backbone node Afrotheria with Proboscidea, Afroinsectiphilia, Paenungulata and their families and genus nodes is replaced by the
  volume `afrotheria` (root Afrotheria, attached to the backbone node Eutheria). Galegeeska (backbone genus, a sengi) is written from
  its Wikipedia revision; Palaeomasia was a misspelling of Palaeoamasia.
- Structure from the cited revisions checked against PBDB: Afrotheria > Afroinsectiphilia (Orycteropodidae, Macroscelidea,
  Afrosoricida > Tenrecidae, Potamogalidae, Chrysochloridae) and Paenungulatomorpha > Embrithopoda (Arsinoitheriidae) and Paenungulata
  > Hyracoidea (Procaviidae), Tethytheria > Proboscidea (Deinotheriidae, Elephantiformes > Elephantimorpha > Mammutidae, Elephantida >
  Stegodontidae, Elephantidae) and Sirenia (Prorastomidae, Dugongidae, Trichechidae).
- Not used as clades: Tubulidentata (one family); Afroinsectivora (its title redirects to Afroinsectiphilia); Gomphotheriidae
  (paraphyletic, Gomphothere revision), Amebelodontidae (possibly polyphyletic) and Choerolophodontidae (no defining features in its
  revision): their genera sit in Elephantida; Palaeomastodontidae (its title redirects to Palaeomastodon): Phiomia and Palaeomastodon
  sit in Elephantiformes; Numidotheriidae, Barytheriidae, Moeritheriidae and Phosphatheriidae (early proboscideans with thin or
  single-genus articles) sit in Proboscidea; Protosirenidae (no features in its revision) sits in Sirenia; the fossil hyracoid
  families (Geniohyidae, Titanohyracidae, Pliohyracidae; "Saghatheriidae" is polyphyletic per the Hyracoidea revision) and the
  sengi families Rhynchocyonidae and Myohyracidae sit in Hyracoidea and Macroscelidea; Palaeoamasiidae (PBDB: a subfamily of
  Arsinoitheriidae) sits in Arsinoitheriidae.
- Literature over PBDB: Embrithopoda in Paenungulatomorpha, not Tethytheria (the Embrithopoda revision reports a study that puts
  them outside paenungulates and recent finds that make them early paenungulates; M2); Ptolemaiida (Ptolemaia, Qarunavus, Kelba,
  Cleopatrodon) in Afroinsectiphilia incertae sedis (Afroinsectiphilia revision); Phosphatherium with the early proboscideans (PBDB:
  Phosphatheriidae); Plesiorycteropus and the Paleogene "tenrecoids" in Afrosoricida incertae sedis; Khamsaconus in Afrotheria
  incertae sedis (PBDB: Louisininae).
- Kept out of the volume (not_written.yaml, other volume): the South American native ungulates PBDB puts in Afrotheria
  (Notoungulata, Astrapotheria, Xenungulata, Pyrotheria: 273 genera; the tree has them in Panperissodactyla); the desmostylians
  (Tethytheria revision: tentatively near the perissodactyls); Phenacolophus (a stem perissodactyl in a 2016 analysis); the
  apheliscids, louisinids, amphilemurids and adapisoricids PBDB puts in Macroscelidea (the cited revisions put apheliscids in
  Hyopsodontidae and the others with the erinaceomorphs).
## 2026-12-12 — Eutheria I volume (eutherians outside Placentalia)
- The backbone node Eutheria is replaced by the volume clade `eutheria` (root of `eutheria1`, attached to the backbone node Theria);
  the placental groups of the backbone (Afrotheria, Xenarthra, Boreoeutheria, and the Paleogene groups not yet placed: Dinocerata,
  Arctocyonidae, Mesonychia, Periptychidae, Triisodontidae, Pantolesta, Anagaloidea) now hang from it. The backbone nodes Pantodonta,
  Tillodontia, Taeniodonta, Apatotheria, Leptictida and Didymoconidae and the genus nodes with entries are replaced; Protoungulatum was a
  misspelling of Protungulatum.
- Structure from the cited revisions checked against PBDB: Eutheria > Zhelestidae, Zalambdalestidae, Asioryctitheria, Adapisoriculidae,
  Pantodonta (Bemalambdidae, Coryphodontidae), Taeniodonta (Stylinodontidae), Tillodontia, Apatemyidae, Palaeoryctidae, Didymoconidae.
- Not used as clades: Cimolesta (no defining features in its revision; a catch-all of early eutherians), Cimolestidae (its title
  redirects to Cimolesta), Leptictida (possibly paraphyletic; leptictids may be a grade leading to Placentalia), Pantolesta and
  Pantolestidae (paraphyletic), Conoryctidae (paraphyletic; genera in Taeniodonta), the small pantodont families (Pantolambdidae,
  Barylambdidae, Pastoralodontidae, Cyriacotheriidae… with stub articles; genera in Pantodonta), Esthonychidae (no article; genera in
  Tillodontia). Their genera sit in the next clade up, or in Eutheria incertae sedis.
- Literature over PBDB: Yuesthonyx in Tillodontia (its revision; PBDB family Yuesthonychidae in Cimolesta). Apatemyidae kept in
  Eutheria although its revision calls the family placental (a 2010 study: basal Euarchontoglires; M2).
- Not eutherians, left out (not_written.yaml, for Mammalia I): Guimarota, Brancatherulum, Butlerigale, Dicrocynodon, Ennacodon,
  Tribactonodon and Kumlestes, Jurassic–Early Cretaceous cladotheres PBDB places inside Theria.

## 2026-12-13 — Xenarthra volume
- Backbone node Xenarthra with Cingulata, Vermilingua, Folivora, their families and 47 genus nodes is replaced by the volume
  `xenarthra` (root Xenarthra, attached to Eutheria).
- Structure from the cited revisions checked against PBDB: Xenarthra > Cingulata (Peltephilidae, Pampatheriidae, Dasypodidae,
  Chlamyphoridae > Euphractinae, Chlamyphorinae, Tolypeutinae, Glyptodontinae) and Pilosa (Vermilingua > Myrmecophagidae,
  Cyclopedidae; Folivora > Megalocnidae, Megatherioidea > Bradypodidae, Megalonychidae, Nothrotheriidae, Megatheriidae;
  Mylodontoidea > Choloepodidae, Mylodontidae, Scelidotheriidae).
- Literature over PBDB: glyptodonts as the subfamily Glyptodontinae of Chlamyphoridae (2016 mitochondrial genome of Doedicurus;
  PBDB keeps Glyptodontidae, Panochthidae, Propalaehoplophoridae and Glyptatelidae, whose genera sit in Glyptodontinae);
  PBDB Dasypodidae in its wide sense split by tribe (euphractines, eutatines → Euphractinae; tolypeutines, priodontines →
  Tolypeutinae; dasypodines, astegotheriines → Dasypodidae; the rest Cingulata incertae sedis); Choloepus in Choloepodidae
  within Mylodontoidea and the Antillean sloths in Megalocnidae (molecular and collagen studies; PBDB: Megalonychidae);
  Scelidotheriidae as a family (Presslee et al. 2019; PBDB: subfamily of Mylodontidae); Ocnotherium in Mylodontidae and
  Proplatyarthrus in Megalonychidae (their revisions).
- Not used as clades: Pachyarmatheriidae, Palaeopeltidae, Ortotheridae, Rathymotheriidae, Ernanodontidae (one or two genera, no
  defining features in the harvested revisions); Orophodontidae (its title redirects to Mylodontidae).

## 2026-12-13 — Cetacea volume
- Backbone node Cetacea (under Whippomorpha) with Archaeoceti, Mysticeti, Odontoceti, their families and genus nodes is replaced by
  the volume `cetacea`, root Cetacea attached to Whippomorpha. Raoellidae, which the outline had inside Archaeoceti, moves to
  Whippomorpha: PBDB does not place raoellids in Cetacea (none of their genera came up in the PBDB census of the order).
  Rhodocetus and Dadonodum (misspellings of Rodhocetus and Dagonodum, which have entries) are dropped.
- Structure from the cited revisions checked against PBDB: Cetacea > Pakicetidae, Ambulocetidae, Remingtonocetidae; Mysticeti
  (Mammalodontidae, Eomysticetidae, Cetotheriidae, Balaenidae, Balaenopteridae); Odontoceti (Xenorophidae, Physeteroidea >
  Kogiidae, Ziphiidae, Platanistidae, Squalodelphinidae, Iniidae, Delphinidae, Phocoenidae, Monodontidae). Archaeoceti,
  Protocetidae and Basilosauridae are paraphyletic (their revisions) and are not used; neither are the intermediate PBDB ranks
  (Pelagiceti, Neoceti, Chaeomysticeti, Delphinida, Delphinoidea, Inioidea, Platanistoidea).
- Literature over PBDB: Cetotheriidae as a family (Cetotheriidae revision; PBDB: subfamily); Mesocetus with the baleen whales
  (its revision; PBDB: Physeteridae).

## 2026-12-13 — South American native ungulates volume
- Backbone node Meridiungulata (under Panperissodactyla) with Litopterna, Notoungulata, Xenungulata, Pyrotheria, Astrapotheria and
  their genus nodes is replaced by the volume `sanu`, five roots attached to Panperissodactyla. "Meridiungulata" is not used as a
  clade (its monophyly is doubtful; South American native ungulates revision). Didolodus stays under Panperissodactyla.
- Literature over PBDB: the five orders in Panperissodactyla, not Afrotheria (collagen and mitochondrial DNA put notoungulates and
  litopterns as the sister group of perissodactyls; Notoungulata, Litopterna and Panperissodactyla revisions); astrapotheres,
  pyrotheres and xenungulates attached there provisionally, as the Panperissodactyla revision lists them with a query (M2).
- Structure from the cited revisions checked against PBDB: Notoungulata > Toxodontia (Toxodontidae) and Typotheria
  (Mesotheriidae, Hegetotheriidae); Litopterna > Macraucheniidae, Proterotheriidae, Adianthidae. PBDB Typotheriidae is placed in
  Mesotheriidae (Typotherium is a synonym of Mesotherium, Typotheria revision); Haplodontheriidae, Notopithecidae and other PBDB
  families without a description follow the genus revisions when they name the group (Trigodon in Toxodontidae; Notopithecus and
  Transpithecus in Typotheria; Thoatheriopsis in Proterotheriidae), else the order incertae sedis.

## 2026-12-13 — Perissodactyla volume
- Backbone node Perissodactyla with its families and genus nodes, the Desmostylia node and the informal "Condylarths" node (T1)
  under Panperissodactyla are replaced by the volume `perissodactyla`: four roots attached to Panperissodactyla (Perissodactyla,
  Phenacodontidae, Anthracobunidae, Desmostylia). Hyopsodus moves directly under Panperissodactyla (Hyopsodontidae is linked to
  horses and brontotheres by some analyses; Perissodactyla revision). Eozara and Palaeoparadoxia (misspellings of Eoazara and
  Paleoparadoxia) are dropped; Paraelasmotherium stays as an outline node under Rhinocerotidae.
- Structure from the cited revisions checked against PBDB: Perissodactyla > Brontotheriidae; Equoidea (Equidae, Palaeotheriidae);
  Ancylopoda > Chalicotherioidea > Chalicotheriidae; Tapiroidea > Tapiridae; Rhinocerotoidea (Rhinocerotidae, Amynodontidae,
  Paraceratheriidae). Hippomorpha, Tapiromorpha and Ceratomorpha are not used (their content and the place of brontotheres and
  chalicotheres are debated; Perissodactyla revision).
- Literature over PBDB: Desmostylia outside Perissodactyla (PBDB files it in the order; the Desmostylia and Panperissodactyla
  revisions report it as near perissodactyls in some analyses and near paenungulates in others); Cambaytheriidae as a sister
  group of the order rather than inside it (Cambaytheriidae and Perissodactyla revisions); Paraceratheriidae as a family apart
  from Hyracodontidae (Rhinocerotoidea revision); Lophiodontidae in Ancylopoda (Hooker 1984, Perissodactyla revision; PBDB:
  Chalicotherioidea).

## Nightly pass of 2026-12-15

- Backbone node "Paraelasmotherium" removed: misspelling of Parelasmotherium, which has an entry.
- Monolophosaurus: Allosauroidea → Tetanurae, *incertae sedis* (Smith et al. 2007; Benson 2008; Carrano et al. 2012;
  Rauhut and Pol 2019; Cau 2024 disagree).
- Siamotyrannus: Allosauroidea → Avetheropoda, *incertae sedis* (tyrannosauroid, metriacanthosaurid or uncertain within
  Avetheropoda; Cau 2024 places it outside Orionides).
- Datanglong: Carcharodontosauria → Avetheropoda, *incertae sedis* (Mo et al. 2014 and Kellermann et al. 2025 against Cau
  and Samathi et al. 2024).
- All as reported in the Wikipedia revisions cited by each entry.


## 2026-12-18 — Euarchonta volume

- The 34 outline clades under Primates and Scandentia are replaced by the volume `euarchonta` (root Euarchonta, attached to
  Euarchontoglires). Mixodectes moves to Euarchontoglires (Mixodectidae, not a plesiadapiform; for a later volume); the outline
  genus Moropithecus (no source; probably a misspelling of Morotopithecus) is dropped.
- Structure from the cited revisions checked against PBDB: Euarchonta > Scandentia (Tupaiidae) and Primatomorpha > Dermoptera and
  Primates; Primates > Plesiadapiformes (Plesiadapidae, Carpolestidae, Paromomyidae, Micromomyidae), Strepsirrhini (Adapidae,
  Notharctidae, Sivaladapidae, Djebelemuridae, Lemuriformes > Lemuroidea and Lorisoidea) and Haplorhini (Omomyidae,
  Tarsiiformes > Tarsiidae, Simiiformes > early families, Platyrrhini and Catarrhini > Cercopithecidae, Hominoidea > Hylobatidae
  and Hominidae > Ponginae, Homininae > Hominini).
- Not used as clades: Adapiformes (possibly paraphyletic), Palaechthonidae (possibly paraphyletic), Omomyinae (monophyly
  questioned), Anaptomorphinae (paraphyletic), Dryopithecini (relationships unclear), Cercopithecoidea, Pliopithecoidea,
  Parapithecoidea, and families known in the atlas from one genus (Daubentoniidae, Lepilemuridae, Megaladapidae, Saadaniidae,
  Ptilocercidae, Cynocephalidae).
- Literature over PBDB: Callitrichidae as a family (PBDB: subfamily of Cebidae); Purgatorius in Primatomorpha *incertae sedis*
  (Plesiadapiformes revision); the dermopteran Dermoptera beside Primates in Primatomorpha (the outline had it inside Primates);
  Omomyidae in Haplorhini, close to or within Tarsiiformes; Proconsulidae in Catarrhini, not Hominoidea (Proconsulidae revision);
  the Caribbean monkeys Xenothrix and Insulacebus in Platyrrhini *incertae sedis* (PBDB: Aotini); Cynocephalus is the colugo
  genus (Catalogue of Life), not PBDB's baboon homonym.

## 2026-12-18 — Ferae II volume

- The outline nodes Pan-Carnivora, Hyaenodonta, Oxyaenidae, Machaeroidinae, Pholidotamorpha, Palaeanodonta, Pholidota, Manidae
  and Pantolesta are replaced by the volume `ferae2`: three roots attached to Ferae (Pholidotamorpha, Pan-Carnivora,
  Pantolesta). Pan-Carnivora is now a volume clade; the Carnivora volume (root Carnivoramorpha) still hangs from it.
- Structure from the cited revisions checked against PBDB: Pholidotamorpha > Pholidota (Manidae, Patriomanidae) and
  Palaeanodonta; Pan-Carnivora > Hyaenodonta (Hyaenodontidae, Proviverrinae, Sinopinae, Limnocyoninae, Hyainailouridae >
  Hyainailourinae, Teratodontidae) and Oxyaenidae (Oxyaeninae, Machaeroidinae); Pantolesta > Paroxyclaenidae.
- Not used as clades: Metacheiromyidae, Epoicotheriidae, Pantolestidae (paraphyletic in their revisions); the hyaenodont
  superfamilies Limnocyonoidea, Hyaenodontoidea and Hyainailouroidea (Hyainailouroidea called polyphyletic); Arfiinae,
  Indohyaenodontinae, Koholiinae, Prionogalidae, Palaeonictinae, Tytthaeninae and Oxyaenodonta (one family only).
- Literature over PBDB: Pantolesta in Ferae as a close relative of Pholidotamorpha (Pantolesta revision; PBDB: suborder of
  Cimolesta); Paroxyclaenidae in Pantolesta (Paroxyclaenidae revision; PBDB: Condylarthra); Proviverrinae beside Hyaenodontidae
  and the hyaenodontids restricted to Hyaenodon and its close relatives (Hyaenodonta revision; PBDB keeps a wide
  Hyaenodontidae); Ernanodon in Palaeanodonta (Pholidotamorpha revision; PBDB: Xenarthra); Eoproviverra, Galecyon, Gazinocyon,
  Glibzegdouia, Kyawdawia, Paratritemnodon, Parvavorodon, Pyrocyon, Tinerhodon and Tritemnodon in Hyaenodonta *incertae
  sedis* (genera of uncertain position in the Hyaenodonta revision); Eurotamandua and Euromanis in Pholidotamorpha *incertae
  sedis* (a 2026 study puts them closer to the palaeanodonts; PBDB: Pholidota).

## 2026-12-21 — Rodentia I volume

- The outline node Rodentia and its subtrees Sciuromorpha, Castorimorpha and Anomaluromorpha (15 clades, 65 genus nodes) are
  replaced by the volume `rodentia1` (root Rodentia, attached to Simplicidentata of Glires I). Myomorpha, Hystricomorpha and
  Ischyromyidae stay in the outline, now hanging from the volume clade Rodentia.
- Structure from the cited revisions checked against PBDB: Rodentia > Sciuromorpha (Sciuridae > Sciurinae, Callosciurinae,
  Xerinae; Gliridae > Glirinae, Leithiinae; Aplodontiidae; Mylagaulidae), Castorimorpha (Castoridae, Eutypomyidae, Eomyidae,
  Geomyoidea > Geomyidae, Heteromyidae > Dipodomyinae, Perognathinae, Heteromyinae, Heliscomyidae, Florentiamyidae) and
  Anomaluromorpha (Anomaluridae, Zenkerellidae, Pedetidae).
- Not used as clades: Sciurillinae and Ratufinae (one genus each in the atlas), Graphiurinae (one genus), Castoroidea and
  Aplodontioidea (one family beside Eutypomyidae / Mylagaulidae), Allomyidae (PBDB: subfamily of Aplodontiidae), Diplolophidae,
  Rhizospalacidae, Mojavemyinae, and PBDB's Dryomyinae, Myomiminae, Gliravinae, Bransatoglirinae and Cedromurinae.
- Literature over PBDB: squirrel subfamilies after the molecular classification of the cited revisions (PBDB treats Sciurinae as
  a synonym of Sciuridae); Muscardinus, Eliomys, Dryomys, Myomimus, Chaetocauda, Selevinia and Hypnomys in Leithiinae (cited
  Leithiinae revision, after Petrova et al. 2024; PBDB: Glirinae or Dryomyinae); Microdipodops in Dipodomyinae (PBDB:
  Perognathinae); Eomyidae beside Geomyoidea in Castorimorpha (Castorimorpha revision; PBDB: inside Geomyoidea); Liomys a
  synonym of Heteromys (Heteromyinae revision); the diplolophids Diplolophus, Floresomys, Jimomys and Texomys in Geomyoidea.

## 2026-12-21 — Rodentia II volume

- The outline subtree Hystricomorpha (27 clades) is replaced by the volume `rodentia2` (root Hystricomorpha, attached to the
  volume clade Rodentia of Rodentia I). The outline genera Loncheres (PBDB synonym of Echimys) and Neoctodon (GBIF synonym of
  Octodontomys) go to excluded.yaml.
- Hystricomorpha is taken in its modern sense (Ctenohystrica). Structure from the cited revisions checked against PBDB:
  Hystricomorpha > Ctenodactylomorphi (Ctenodactylidae, Chapattimyidae), Diatomyidae, Tsaganomyidae and Hystricognathi >
  Hystricidae, Phiomorpha (Bathyergidae, Heterocephalidae, Petromuridae, Thryonomyidae) and Caviomorpha > Cavioidea (Caviidae >
  Caviinae, Dolichotinae, Hydrochoerinae; Dasyproctidae; Cuniculidae), Chinchilloidea (Chinchillidae, Dinomyidae,
  Neoepiblemidae), Erethizontidae and Octodontoidea (Octodontidae, Ctenomyidae, Abrocomidae, Echimyidae > Capromyinae,
  Echimyinae).
- Not used as clades: Heptaxodontidae (paraphyletic and arbitrary in its revision; genera in Chinchilloidea), Eocardiidae and
  Cephalomyidae (genera in Cavioidea), Acaremyidae (Octodontoidea), Phiomyidae and Gaudeamuridae (Phiomorpha), Tamquammyidae and
  Yuomyidae (Ctenodactylomorphi), Distylomyidae, Gobiomyidae and Zetamyidae (Hystricomorpha *incertae sedis*), Erethizontoidea
  (one family), PBDB's Coendidae, Agoutidae, Viscacidae and Hydrochoeridae (folded into Erethizontidae, Dasyproctidae,
  Chinchillidae and Hydrochoerinae).
- Literature over PBDB: Old World porcupines outside Phiomorpha (Phiomorpha revision; PBDB treats Phiomorpha as a synonym of
  Hystricognathi); Heterocephalus in Heterocephalidae (PBDB: Bathyergidae); the tsaganomyids (Tsaganomys, Coelodontomys,
  Cyclomylus) in their own family (PBDB: Bathyergidae, Tsaganomyinae); Kerodon in Hydrochoerinae with the capybaras (PBDB:
  Caviidae); Diatomyidae directly in Hystricomorpha (molecular results put it with the gundis, morphology at the base of the
  hystricognaths); Boromys is the Cuban echimyid, not PBDB's Eocene homonym (Euboromys); Zetamys left to Rodentia I (an eomyid
  in the cited Eomyidae revision; PBDB: Zetamyidae).

## 2026-12-21 — Rodentia III volume

- The outline subtrees Myomorpha (without Cricetidae and Muridae) and Ischyromyidae are replaced by the volume `rodentia3`, attached to
  the volume clade Rodentia of Rodentia I with five root clades: Myomorpha, Ischyromyidae, Cylindrodontidae, Theridomorpha and
  Alagomyidae. The outline groups Cricetidae and Muridae now hang from the volume clade Eumuroida.
- Structure from the cited revisions checked against PBDB: Myomorpha > Dipodoidea (Dipodidae, Zapodidae, Sminthidae) and Muroidea >
  Platacanthomyidae, Spalacidae (Spalacinae, Rhizomyinae, Myospalacinae) and Eumuroida > Calomyscidae, Nesomyidae
  (Cricetomyinae, Dendromurinae, Nesomyinae), Cricetidae, Muridae; Ischyromyidae > Ischyromyinae, Ailuravinae, Microparamyinae,
  Paramyinae, Reithroparamyinae.
- Literature over PBDB: Eumuroida (Norris et al. 2004, Jansa & Weksler 2004) instead of all families side by side in Muroidea;
  Spalacinae in Spalacidae (PBDB: Muridae) and Myospalacinae in Spalacidae (PBDB: Muroidea; Prosiphneus in Siphneidae); the
  sminthids of the cited revision (Allosminthus, Heosminthus, Heterosminthus, Lophocricetus, Parasminthus, Plesiosminthus and
  others; PBDB: Dipodidae or Zapodidae) and Sicista in Sminthidae; Sinozapus in Zapodidae (PBDB: Dipodidae); Asiomys and Franimys in
  Paramyinae (PBDB: Reithroparamyinae).
- Not used as clades, for lack of defining features or as paraphyletic: Simimyidae and Armintomyidae (genera in Dipodoidea *incertae
  sedis*), Anomalomyidae (Muroidea), Theridomyidae, Pseudosciuridae and Remyidae (Theridomorpha), and Sciuravidae, Zelomyidae,
  Pipestoneomyidae, Archetypomyidae, Laredomyidae, Protoptychidae and Ivanantoniidae (Rodentia *incertae sedis*).
- Added to published volumes: Entoptychidae (in Geomyoidea), Zegdoumyidae and Nonanomaluridae (in Anomaluromorpha *incertae sedis*),
  Plioselevinia (Leithiinae); African thryonomyoids (Phiomorpha *incertae sedis*), Dolosimus (Diatomyidae), Zorania
  (Chapattimyidae) and PBDB's Echinomyidae (Octodontoidea *incertae sedis*).

## 2026-12-21 — Rodentia IV volume (Cricetidae)

- The outline subtree Cricetidae is replaced by the volume `rodentia4` (root Cricetidae, attached to the volume clade Eumuroida of
  Rodentia III).
- Structure from the cited revisions checked against PBDB: Cricetidae > Arvicolinae (Lemmini, Dicrostonychini, Ondatrini, Lagurini,
  Ellobiusini, Clethrionomyini, Microtini), Cricetinae, Neotominae (Baiomyini), Tylomyinae and Sigmodontinae > Sigmodontini,
  Ichthyomyini and Oryzomyalia (Oryzomyini, Akodontini, Abrotrichini, Phyllotini, Thomasomyini).
- Literature over PBDB: Microtini separate from Arvicolini, with Arvicola directly in Arvicolinae (sister to Lagurini in the 2021
  phylogeny reported by the cited revisions); Phenacomyini united with Dicrostonychini (same study); Clethrionomyini for PBDB's
  Myodini; Copemys outside Neotominae; Scapteromyini within Akodontini.
- Atlantic Forest genera listed as thomasomyines (Delomys, Phaenomys, Wilfredomys, Abrawayaomys) and Irenomys, Punomys, Euneomys,
  Reithrodon and Juliomys are *incertae sedis* in Oryzomyalia; Megaoryzomys, Cordimus and Tretomys in Sigmodontinae.
- To excluded.yaml: Myodes and Evotomys (Clethrionomys); Blanfordimys, Pedomys and Tyrrhenicola (subgenera of Microtus); Phaiomys
  (Neodon); Pearsonomys (Geoxus); Fiber (Ondatra); Hesperomys (Calomys); Bothriomys (Graomys); PBDB junior synonyms.
- PBDB's fossil subfamilies are not used as clades (no defining features in the cited revisions); their genera sit directly in Cricetidae.

## 2026-12-22 — Lepidosauria I volume (Rhynchocephalia, early squamates, Mosasauria)

- The outline nodes Lepidosauria, Rhynchocephalia, Squamata and Mosasauridae become clades of the volume `lepidosauria1` (root
  Lepidosauria, attached to the volume clade Lepidosauromorpha of Sauropsida). The outline subtree Ophidia now hangs from the volume
  clade Squamata.
- Rhynchocephalia after the genus list and cladograms (DeMar et al. 2022, Simões et al. 2022) of the cited revision: Sphenodontia >
  Acrosphenodontia > Eusphenodontia > Neosphenodontia > Leptorhynchia (Pleurosauridae, Sapheosauridae) and Sphenodontidae
  (Eilenodontinae, Sphenodontinae). PBDB hangs Sphenodontia from Lepidosauria and keeps a wide Sphenodontidae.
- Squamata: Paramacellodidae, Polyglyphanodontia (Polyglyphanodontidae, Chamopsiidae) and Mosasauria hang directly from it, because the cited
  studies disagree on their relatives. Eichstaettisaurus, Ardeosaurus and other early squamates sit there *incertae sedis*.
- Mosasauria > Dolichosauridae and Mosasauroidea > Mosasauridae > Halisaurinae, Tethysaurinae, Yaguarasaurinae, Plioplatecarpinae,
  Tylosaurinae and Mosasaurinae (Globidensini, Mosasaurini). Yaguarasaurus is a yaguarasaurine against PBDB (Plioplatecarpinae); Prognathodon is
  outside Globidensini against PBDB; PBDB's Plotosaurini is part of Mosasaurini.
- Eifelosaurus (Rhynchosauria) and Elachistosuchus (Archosauromorpha *incertae sedis*) added to the volume `archosauromorpha`, against PBDB.

## 2026-12-22 — Rodentia V volume (Muridae)

- The outline subtree Muridae is replaced by the volume `rodentia5` (root Muridae, attached to the volume clade Eumuroida of
  Rodentia III).
- Structure from the cited revisions checked against PBDB: Muridae > Murinae (Phloeomyini, Rattini, Hydromyini, Apodemini,
  Arvicanthini, Praomyini, Otomyini), Gerbillinae, Deomyinae and Lophiomyinae. Tribes with one genus (Hapalomyini, Malacomyini,
  Murini, Vandeleurini) and Leimacomyinae are not entries (M6).
- Literature over PBDB: Otomyini inside Murinae, not a subfamily; Lophiomys and Desmodillus in Muridae, not Cricetidae; Micromys in
  Rattini and Chiropodomys in Hydromyini (American Society of Mammalogists, after Rowe et al. 2019, as reported by the cited revisions);
  Karnimata in Praomyini *incertae sedis*.
- Added to a published volume: the spalacids Debruijnia, Pliospalax and Vetusspalax (Spalacinae) and the tachyoryctoidines Ayakozomys,
  Eumysodon and Tachyoryctoides (Spalacidae *incertae sedis*), which PBDB files under Muridae.

## 2026-12-22 — Synapsid gap harvest

- New clade Mixodectidae in the volume Euarchonta (root Euarchonta): Mixodectes, Dracontolestes, Eudaemonema, Prosinopa. The outline node
  Mixodectes (Euarchontoglires) is replaced by its entry.
- Arctostylopidae, Plagiomenidae, Phenacolophidae, Astigalidae, Petrolemuridae and Quettacyonidae get no clade entry (no defining features in the
  harvested sources, or position disputed): their genera sit in the deepest agreed clade, with the family in the placement note.
- Literature over PBDB: Andrewsarchus in Artiodactyla, not Acreodi; Victorlemoinea in Litopterna.

## 2026-12-22 — Lepidosauria II volume (Gekkota, Dibamidae, Iguania)

- New volume `lepidosauria2` with three top clades, Gekkota, Dibamidae and Iguanomorpha, attached to the volume clade Squamata of
  Lepidosauria I. None of them had an outline node. Toxicofera is not a clade here yet: it needs the volumes of Anguimorpha and the snakes.
- Gekkota > Pygopodoidea (Diplodactylidae, Carphodactylidae, Pygopodidae), Eublepharidae, Sphaerodactylidae, Phyllodactylidae and
  Gekkonidae, after the cladogram of the cited Gecko revision. PBDB ranks Diplodactylinae and Sphaerodactylidae inside Gekkonidae.
- Iguanomorpha > Priscagamidae, Gobiguania and Iguania (Acrodonta, Pleurodonta, Arretosauridae), because Daza et al. (2012) place the
  first two inside Iguania and Conrad (2015) outside. Arretosauridae sits directly in Iguania (Acrodonta or beside Crotaphytidae).
- Literature over PBDB: Pristiguana and Pariguana outside Iguanidae; the fossils PBDB files in a wide Iguanidae sit in Pleurodonta
  *incertae sedis*; Uromastyx in Agamidae (Uromastycinae); Isodontosaurus, Gladidenagama and Pleurodontagama in Iguanomorpha *incertae sedis*.
- Agamid subfamilies from the genus lists of the cited revisions; Hydrosaurinae and Leiolepidinae (one genus each) are not entries (M6), nor
  are Anolidae and Leiocephalidae.
- Added to a published volume (Lepidosauria I): thirteen polyglyphanodontians that PBDB files in Mongolochamopinae, Macrocephalosauroidea,
  Piramicephalosauridae and Cherminsauridae or that only Wikipedia lists, Paleochelco and Breugnathair (Squamata *incertae sedis*) and the mosasaur Thoraxion (Mosasaurini).

## 2026-12-22 — Lepidosauria III volume (Scincoidea, Lacertoidea)

- New volume `lepidosauria3` with two top clades, Scincoidea and Lacertoidea, attached to the volume clade Squamata of Lepidosauria I. With
  Lepidosauria II it holds every living lizard family except those of Anguimorpha.
- Scincoidea > Scincidae and Cordylomorpha (Xantusiidae + Cordyloidea), after the molecular phylogenies of the cited Scincomorpha and Cordylomorpha
  revisions, against PBDB (Scincoidea and Scincomorpha side by side). Scincidae in the seven subfamilies of the cited revisions, with their genus lists;
  PBDB keeps the wide Lygosominae.
- Lacertoidea > Teiioidea and Lacertibaenia (Lacertidae, Eolacertidae, Amphisbaenia), against PBDB, which hangs Amphisbaenia from Squamata.
- Amphisbaenia: Rhineuridae, Bipedidae, Blanidae, Trogonophidae and Amphisbaenidae side by side, because the cited phylogenies disagree on their order;
  Chthonophis, Oligodontosaurus, Cadea, Crythiosaurus and the polyodontobaenids sit directly in it.
- Literature over PBDB: Konkasaurus in Gerrhosauridae; the Cretaceous "teiids" (Ptilotodon, Gerontoseps, Harmodontosaurus, Conicodontosaurus,
  Sphenosiagon, Meyasaurus) in Teiioidea *incertae sedis*; Slavoia, Hodzhakulia and Pachygenys in Squamata *incertae sedis*, since the studies place them
  either with the scincoids or with the lacertoids.
- Added to a published volume: Glyptogenys (Polyglyphanodontia, Lepidosauria I), which PBDB files in Teiidae.

## 2026-12-24 — Lepidosauria IV volume (Anguimorpha)

- New volume `lepidosauria4`, root Anguimorpha, attached to the volume clade Squamata of Lepidosauria I. No outline node existed.
- Anguimorpha > Paleoanguimorpha (Shinisauria, Varanoidea) and Neoanguimorpha (Helodermatidae, Diploglossa), after Pyron et al. (2013) and Reeder et al.
  (2015), as reported by the cited revisions, against PBDB (Platynota, Anguiformes, Varanoidea with the beaded lizards).
- Glyptosaurinae in Anguioidea, not Anguidae: Reeder et al. (2015) find it outside the living family, Conrad and Norell (2008) inside.
- Fossil monstersaurians (Estesia, Gobiderma, Asprosaurus, Chianghsia, Primaderma, Paraderma, Palaeosaniwa, Morohasaurus) in Anguimorpha *incertae sedis*:
  Reeder et al. (2015) separate them from Heloderma. Lowesaurus and Eurheloderma stay in Helodermatidae.
- Literature over PBDB: Diploglossidae as a family, not a subfamily of Anguidae; Carusia in Carusioidea, not Scincomorpha; Lanthanotus outside Varanidae.
- Families with one living genus and no other member are not entries (M6): Anniellidae, Lanthanotidae, Shinisauridae. Dorsetisauridae and Pachyvaranidae have no
  defining features in the harvested sources: their genera sit in the deepest agreed clade.

## 2026-12-24 — Lepidosauria V volume (snakes outside Caenophidia)

- New volume `lepidosauria5`, root Ophidia, attached to the volume clade Squamata of Lepidosauria I. It replaces the outline node Ophidia and its groups,
  except Caenophidia, which now hangs from the volume clade Afrophidia until its own volumes are written.
- The outline groups "Stem snakes" and Scolecophidia are gone: the first was a grade, the second is probably paraphyletic (Miralles et al. 2018).
- Ophidia > Simoliophiidae, Madtsoiidae, Serpentes; Serpentes > Typhlopoidea, Leptotyphlopidae, Anomalepididae, Alethinophidia; Alethinophidia > Amerophidia
  and Afrophidia, after the cladograms of the cited Snake and Afrophidia revisions, against PBDB (Henophidia, Macrostomata, Anilioidea).
- Boidae in the wide sense, with Boinae, Erycinae, Sanziniinae and Ungaliophiinae; the outline families Calabariidae, Candoiidae, Charinidae, Erycidae and
  Sanziniidae are not used. Calabaria in Booidea; Candoia, Charina and Lichanura directly in Boidae.
- Families with one living genus and no other member are not entries (M6): Xenotyphlopidae, Loxocemidae, Xenopeltidae, Cylindrophiidae, Anomochilidae, Xenophidiidae.
- Palaeophiidae and Nigerophiidae in Alethinophidia, not Acrochordoidea, whose content is disputed.
- Added to a published volume (Lepidosauria I): the parviraptorids, in Squamata *incertae sedis* beside Breugnathair (Benson et al. 2025), against PBDB (Serpentes).

## 2026-12-24 — Lepidosauria VI volume (Caenophidia outside Colubridae)

- New volume `lepidosauria6`, root Caenophidia, attached to the volume clade Afrophidia of Lepidosauria V. It replaces the outline node Caenophidia and its
  groups, except Colubridae, which now hangs from the volume clade Colubriformes until Lepidosauria VII is merged.
- Caenophidia > Colubroides > Xenodermidae + Colubriformes; Colubriformes > Pareidae, Viperidae, Homalopsidae, Elapoidea and Colubridae, after the cladograms
  of the cited Caenophidia and Colubroides revisions (Zaher et al. 2009, Pyron et al. 2013, Figueroa et al. 2016). Endoglyptodonta has no entry: no source text.
- PBDB's Crotalidae is not used: rattlesnakes and other pit vipers are the subfamily Crotalinae of Viperidae; Bitis and Vipera, filed there by PBDB, are Viperinae.
- Causus in Viperinae (molecular studies cited in its revision), not in a subfamily of its own. Azemiops directly in Viperidae.
- Homalopsidae holds the genera PBDB still files in Colubridae (Bitia, Cantoria, Cerberus, Enhydris, Erpeton, Gerarda, Homalopsis, Myron).
- Elapoidea with the families of the Reptile Database (Cyclocoridae, Elapidae, Psammophiidae, Pseudaspididae, Atractaspididae, Pseudoxyrhophiidae,
  Lamprophiidae); Das et al. 2023 and 2024 rank most of them as subfamilies of Lamprophiidae. Oxyrhabdium moved from Caenophidia to Cyclocoridae.
- Families with one genus are not entries (M6): Acrochordidae, Prosymnidae, Micrelapidae, Psammodynastidae, Anomalophiidae; Russellophiidae has no source text.
- The sea-snake genera split off Hydrophis (Pelamis, Lapemis, Astrotia, Enhydrina and others) are synonyms in `excluded.yaml`, after the Catalogue of Life
  and against PBDB; Microcephalophis stays separate.
- Outline spellings dropped: the genus "Cyclocoridae", Hemirhagerhis (Hemirhagerrhis), Goniotophis (Gonionotophis), Stenophis (accepted neither by GBIF nor by the Catalogue of Life).

## 2026-12-24 — Lepidosauria VII volume (Colubridae)

- New volume `lepidosauria7`, root Colubridae, attached to the volume clade Colubriformes of Lepidosauria VI. It replaces the last outline node of the snakes.
- Colubridae in the wide sense of the Reptile Database: natricines, dipsadines, calamariines, sibynophiines and pseudoxenodontines are subfamilies, not
  families (Zaher et al. 2009 rank several of them as families).
- Ahaetuliinae kept apart from Colubrinae, as in the outline and its cited revision; Lampropeltini is the only tribe with an entry.
- Grayiinae has one genus and no entry (M6): Grayia sits directly in Colubridae. Colubroelaps in Sibynophiinae, after its cited revision.
- Xenodontinae, inside Dipsadinae, holds the South American and West Indian genera; its membership comes from general knowledge of Zaher et al. (2009) and Grazziotin et al. (2012),
  not read for this volume, and is to be checked.
- Fossil genera PBDB files in Colubrinae or Colubridae without a phylogeny stand in Colubridae *incertae sedis*.
- Outline names dropped: Macropisthodon and Sinonatrix (accepted by none of the census sources), Pseudorhabdion (Pseudorabdion).

## 2026-12-24 — Tetrapoda I (early tetrapods)
Sources: the Wikipedia revisions cited in the clade entries (with their cladograms) checked against PBDB.
- **Amniota** moved from Tetrapoda into the new clade **Reptiliomorpha**, beside Diadectomorpha, Seymouriamorpha, Gephyrostegidae, Chroniosuchia and Recumbirostra.
- **Embolomeri, Aistopoda, Nectridea, Adelospondyli, Colosteidae, Baphetoidea and Whatcheeriidae** hang directly from Tetrapoda: analyses disagree on their order and on
  whether they are stem tetrapods or reptiliomorphs (M2). "Lepospondyli" and "Microsauria" are not used: recent work finds neither to be a natural group.
- **Recumbirostra** kept in Reptiliomorpha against PBDB, which files it inside Amniota: the analyses in the cited revisions disagree.
- **Chroniosuchia** in Reptiliomorpha, although some analyses find a deeper position (stated in the clade entry).
- **Temnospondyli**: Dvinosauria, Edopoidea, Eryopidae, Zatracheidae, Dissorophoidea and Stereospondylomorpha as the main branches. Families with one genus get no entry (M6);
  Eobrachyopidae, Benthosuchidae and Thoosuchidae are not used as clades. Lapillopsidae stands directly in Temnospondyli because its place is disputed.
- **Lissamphibia** stays in Temnospondyli.
- Devonian genera (Acanthostega, Ichthyostega, Ventastega...) and Early Carboniferous forms with no agreed place stand directly in Tetrapoda, *incertae sedis*.

## 2026-12-24 — Lissamphibia I
Sources: the Wikipedia revisions cited in the clade entries (with their cladograms), PBDB and the Catalogue of Life.
- **Lissamphibia** hangs from Temnospondyli and holds Albanerpetontidae, Gymnophiona and Batrachia (Caudata + Salientia). The temnospondyl origin is the most common result, not
  the only one; the debate is told in the clade entries.
- **Caudata** = Karauridae + Urodela; Urodela = Cryptobranchoidea, Sirenidae, Salamandroidea and the extinct Batrachosauroididae. Dicamptodon is kept in Ambystomatidae; Rhyacotriton, alone in its
  family, stands directly in Salamandroidea (M6). Pleurodelinae and Salamandrinae inside Salamandridae.
- **Salientia** holds Triadobatrachus and the first jumping forms; **Anura** the living frogs' group with Alytidae, Bombinatoridae, Pelobatoidea and Pipoidea.
  Ascaphus and Leiopelma stand directly in Anura. "Archaeobatrachia" is a grade and is not used.
- **Neobatrachia** is a new tree node under Anura for genera still to be written.
- Fossil frogs PBDB files in Discoglossidae because of primitive features stand in Anura *incertae sedis* (M2).

## 2026-12-25 — Neobatrachia I
Sources: the Wikipedia revisions cited in the clade entries (with their cladograms), PBDB and the Catalogue of Life.
- **Neobatrachia** is a volume clade under Anura. Heleophrynidae, Sooglossoidea, Australobatrachia, Hyloidea and Ranoidea hang directly from it: analyses disagree on whether Sooglossoidea is
  closer to Ranoidea or to the others.
- **Australobatrachia** = Calyptocephalellidae + Myobatrachoidea (Limnodynastidae, Myobatrachidae), the sister group of Hyloidea in Feng and colleagues (2017).
- **Hyloidea**: its families hang directly from it, since they split within a short time and their order is not settled. Only two clades above the family are used: Brachycephaloidea and Dendrobatoidea.
- **Pelodryadidae and Phyllomedusidae** are families beside Hylidae, against PBDB, which has them as subfamilies (Duellman and colleagues 2016; Feng and colleagues 2017). Pelodryadidae follows the
  revision of 2025 (Donnellan and colleagues), which splits Litoria into 35 genera, as the Catalogue of Life already does.
- **Hylidae**: Hylini, Cophomantini and Dendropsophini (in the wide sense of 2005, with Scinax and Pseudis) are entries. The casque-headed tree frogs and their relatives (Osteocephalus, Trachycephalus, Phyllodytes...)
  stand directly in Hylidae, because no source text for their tribe was found.
- **Craugastoridae and Strabomantidae** in the narrow sense of AmphibiaWeb; Amphibian Species of the World unites them. Tachiramantis, placed in one or the other, stands in Brachycephaloidea *incertae sedis*.
- Families with one genus get no entry (M6): Nasikabatrachidae, Telmatobiidae, Allophrynidae, Ceuthomantidae, Neblinaphrynidae, Caligophrynidae.
- **Fossils**: the Cretaceous and Paleogene frogs PBDB files in the old, wide Leptodactylidae or in Ceratophryidae stand in Neobatrachia *incertae sedis* (Eorubeta in Anura). Beelzebufo stands in Hyloidea
  *incertae sedis*. Indobatrachus is no longer tied to the Australian frogs.
- **Ranoidea** is a new tree node under Neobatrachia until Neobatrachia II is merged. The tree frog genus Ranoidea (Pelodryadidae) shares its name.

## 2026-12-25 — Neobatrachia II
Sources: the Wikipedia revisions cited in the clade entries (with their cladograms), PBDB and the Catalogue of Life.
- **Ranoidea** is the root of the volume, attached to Neobatrachia; its waiting tree node is removed. Three branches: Microhylidae, Afrobatrachia (Arthroleptidae, Brevicipitidae, Hyperoliidae, *Hemisus*) and Natatanura.
- **Natatanura**: its families hang directly from it, since the order of its branches is not settled.
- Families with one genus get no entry (M6): Hemisotidae, Conrauidae, Micrixalidae, Phrynobatrachidae, Odontobatrachidae. *Ericabatrachus* also stands directly in Natatanura.
- **Microhylidae**: subfamilies with one or two genera get no entry, so *Dyscophus*, *Kalophrynus*, *Phrynomantis*, *Otophryne*, *Synapturanus*, *Hoplophryne* and others stand directly in the family.
- *Trichobatrachus* (the hairy frog) is a synonym of *Astylosternus*, and *Chaparana* of *Nanorana* (cited Wikipedia revisions).
- *Allopaa* (Dicroglossidae) and *Tsingymantis* (Mantellidae) are *incertae sedis* in their families.

## 2026-12-25 — Sarcopterygii
Sources: the Wikipedia revisions cited in the clade entries (with their cladograms), PBDB and the Catalogue of Life.
- **Sarcopterygii** is a volume clade attached to Osteichthyes; its tree entry and that of Tetrapodomorpha move into the volume.
- **Rhipidistia** (= Dipnotetrapodomorpha) added between Sarcopterygii and Dipnomorpha + Tetrapodomorpha.
- **Tetrapoda** moved from Tetrapodomorpha to **Elpistostegalia**, inside the new clade **Eotetrapodiformes** (Coates and Friedman 2010; Swartz 2012).
- **Actinistia**: Hadronectoridae, Rhabdodermatidae and Coelacanthiformes (Laugiidae, Whiteiidae, Latimerioidei) after Ferrante and Cavin (2025); Mawsoniidae and Latimeriidae after the cladogram of Manuelli and colleagues (2026).
  Piveteauia is a laugiid, Garnbergia a whiteiid, Heptanema and Indocoelacanthus mawsoniids, against PBDB.
- **Dipnoi**: only Dipnorhynchidae and the living order Ceratodontiformes are used as groups. The other Devonian families of PBDB (Dipteridae, Chirodipteridae, Holodipteridae, Rhynchodipteridae...) are not supported by the cladograms read.
  Lepidosirenidae in the wide sense, with Protopterus.
- **"Osteolepiformes"** and Osteolepididae are grades and are not used. Megalichthyiformes holds the genera Swartz (2012) and Clement and colleagues (2021) place near Megalichthys; the others stand in Tetrapodomorpha *incertae sedis*.
- Guiyu, Psarolepis, Achoania, Sparalepis, Styloichthys and Ptyctolepis stand directly in Sarcopterygii *incertae sedis*.

## 2026-12-25 — Actinopterygii I
Sources: the Wikipedia revisions cited in the clade entries (with their cladograms), PBDB and the Catalogue of Life.
- **Actinopterygii** is now a volume clade attached to Osteichthyes. Its backbone node is removed, and **Teleostei** moves from Actinopterygii to **Neopterygii** (volume clade).
- Two living branches: **Cladistia** and **Actinopteri** (Chondrostei + Neopterygii).
- **"Palaeonisciformes"** and its old families are grades and are not used. Kept as small groups: Aeduellidae, Acrolepididae, Bobasatraniiformes, Guildayichthyidae, Tarrasiiformes, Saurichthyiformes and Coccolepididae, all directly in
  Actinopterygii; the other genera stand there *incertae sedis*.
- **Scanilepiformes** stand in Cladistia after Giles and colleagues (2017), against PBDB. The fossil bichir relatives known from finlet spines stand in Cladistia, outside Polypteridae.
- **Saurichthyiformes**, **Coccolepididae**, *Birgeria*, *Errolichthys* and *Trawdenia* are often linked with the sturgeons; this is disputed, so they stand in Actinopterygii.
- **Ptycholepiformes** stand in Actinopteri.
- **Neopterygii** is used in the wide sense, with Redfieldiiformes, Pholidopleuriformes, Platysiagidae, Colobodontidae and Peltopleuriformes. "Perleidiformes" is not supported by recent analyses; its other genera stand in Neopterygii *incertae sedis*.
- **Acipenseridae**: *Acipenser*, *Huso* and *Sinosturio* after the revision of 2025.

## 2026-12-25 — Actinopterygii II
Sources: the Wikipedia revisions cited in the clade entries (with their cladograms) and PBDB.
- Three root clades hang from Neopterygii: **Holostei**, **Pycnodontiformes** and **Teleosteomorpha**. Where the pycnodonts stand inside Neopterygii is disputed, so they are not put in either of the other two.
- **Teleostei** becomes a volume clade inside Teleosteomorpha, in the wide sense that includes *Pholidophorus* and the other stem teleosts. Its backbone node is removed; Syngnathiformes keeps it as parent.
- **Holostei** = Ginglymodi (Kyphosichthyiformes, Lepisosteiformes, Semionotiformes) + Halecomorphi (Parasemionotidae, Amiiformes, Ionoscopiformes), with Dapediidae directly in Holostei.
- **Pachycormiformes** and Aspidorhynchidae stand in Teleosteomorpha, outside Teleostei.
- **Ichthyodectiformes**, **Tselfatiiformes** and **Crossognathiformes** stand directly in Teleostei: analyses disagree about their order. Varasichthyidae stand there too, outside Crossognathiformes.
- "Pholidophoriformes" and "Leptolepiformes" of PBDB are grades and are not used; the genera without an agreed place stand in Teleostei *incertae sedis*.

## 2026-12-25 — Teleostei I
Sources: the Wikipedia revisions cited in the clade entries, PBDB and the Catalogue of Life.
- **Elopomorpha** and **Osteoglossomorpha** hang from Teleostei (volume clade of Actinopterygii II). Which of the two split first is disputed, so both stand directly in Teleostei.
- **Elopomorpha**: Elopiformes, Albuliformes, Notacanthiformes and Anguilliformes. The gulper eels are a suborder inside the eels (Saccopharyngoidei), not an order of their own.
- Families with a single genus are not made into clades: *Protanguilla* and *Coloconger* stand in Anguilliformes, *Myroconger* in Muraenoidei, *Simenchelys* in Synaphobranchidae, *Gymnarchus* in Mormyroidea, *Petrocephalus* in Mormyridae.
- The fossil eel families of Monte Bolca and Lebanon with one or two genera are not used: their genera stand in Anguilliformes, mostly *incertae sedis*.
- **Phyllodontidae** stand in Albuliformes, against PBDB (Elopiformes).
- **Osteoglossomorpha**: Lycopteridae, Hiodontiformes and Osteoglossiformes. Arapaimidae (with *Heterotis*) is a family beside Osteoglossidae, which keeps Osteoglossinae and Phareodontinae.

## 2026-12-25 — Teleostei II

New clades under Teleostei, from the cited Wikipedia revisions and the studies they follow (Near and Thacker 2024 for the living groups; Marramà and Carnevale 2026 for clupeomorphs), checked against PBDB:
- **Otocephala** holds Clupeomorpha, Alepocephaliformes and Ostariophysi. Slickheads were placed near the argentines in older classifications; molecular studies put them here.
- **Clupeidae** is kept to Clupea and Sprattus. Alosidae, Dorosomatidae, Ehiravidae, Spratelloididae, Dussumieriidae and Hyperlophidae are families of their own. PBDB still files most of their genera in Clupeidae.
- Fossil "clupeids" without a modern placement (Knightia, Ganolytes, Xyne, Quisque...) stand in Clupeoidei, *incertae sedis*.
- **Ellimmichthyiformes** follow the families of Marramà and Carnevale (2026): Ancashichthyidae, Scutatuspinosidae, Gasteroclupeidae (with Diplomystus), Armigatidae, Paraclupeidae. Sorbinichthys, Codoichthys, Horseshoeichthys,
  Ornategulum and Ranulfoichthys stand directly in the order.
- **Ostariophysi** = Gonorynchiformes + Otophysi. Chanoides, Acronichthys and Clupavidae are stem members of Otophysi; Tischlingerichthys, Nardonoides, Sorbininardus, Ancylostylos and Erythrinolepis are *incertae sedis* in Ostariophysi.
- Families with a single genus (Chirocentridae, Phractolaemidae, Chanoididae, Halecopsidae...) have no clade entry; their genus stands in the next clade up (M6).

## 2026-12-26 — Teleostei III
Sources: the Wikipedia revisions cited in the clade entries, PBDB and the Catalogue of Life.
- **Cypriniformes** hangs from Otophysi (volume clade of Teleostei II), with Catostomidae, Cobitoidei and Cyprinoidei inside it.
- **Cyprinidae** is kept in the strict sense (Tan and Armbruster 2018): Danionidae, Xenocyprididae, Gobionidae, Acheilognathidae, Sundadanionidae and Leuciscidae are families of their own. PBDB and the Catalogue of Life still use the wide sense.
- Families with one or two genera get no clade (M6): *Gyrinocheilus* and *Jianghanichthys* stand in Cypriniformes; *Vaillantella*, *Ellopostoma*, *Barbucca* and *Serpenticobitis* in Cobitoidei; *Psilorhynchus*, *Paedocypris*, *Leptobarbus*, *Tinca* and *Tanichthys* in Cyprinoidei.
- North American minnows stand in Pogonichthyinae, Plagopterinae and Laviniinae; fossil minnows that fit none of them stand in Leuciscidae *incertae sedis*.
- *Phreatichthys* and *Horalabiosa* are left in *Garra*, *Varicorhinus* in *Labeobarbus*, *Catla* in *Labeo*, *Aspius* in *Leuciscus*.

## 2026-12-26 — Teleostei IV
Sources: the Wikipedia revisions cited in the clade entries, PBDB and the Catalogue of Life.
- **Characiformes** and **Gymnotiformes** hang from Otophysi (volume clade of Teleostei II). How the otophysan orders branch is debated, so Siluriphysi (knifefishes + catfishes) is not used yet.
- **Characiformes**: Citharinoidei and Characoidei. Some studies raise the first to an order; it is kept inside Characiformes, as in the Catalogue of Life.
- **Characidae** is kept in the strict sense of Melo and colleagues (2024): Acestrorhamphidae, Stevardiidae and Spintherobolidae are families of their own. PBDB still uses the wide sense.
- *Chalceus*, *Hepsetus*, *Lepidarchus*, *Arnoldichthys* and *Tarumania* stand directly in Characoidei: their families hold one or two genera (M6).
- *Santanichthys* and *Sorbinicharax*, once taken for characins, stand in Otophysi *incertae sedis*.
- *Humboldtichthys* stands in Sternopygidae; *Arhinolemur*, named as a primate, in Anostomidae.

## 2026-12-27 — Teleostei V
Sources: the Wikipedia revisions cited in the clade entries, PBDB and the Catalogue of Life.
- **Siluriformes** hangs from Otophysi. Morphology puts Diplomystidae first among living catfishes, most molecular studies Loricarioidei; *Diplomystes* and *Olivaichthys* stand directly in the order, *Bachmannia* and *Hypsidoris* there *incertae sedis*.
- **Loricarioidei** holds Trichomycteridae, Callichthyidae and Loricariidae; *Nematogenys*, *Scoloplax* and *Astroblepus* stand directly in it (families of one genus, M6).
- **Hypoptopomatinae** is taken in the wide sense, with Neoplecostominae and Otothyrinae. The tribes of Loricariinae and Hypostominae are not used: their content changes between studies.
- *Lithogenes* stands directly in Loricariidae, *Trichogenes* and *Potamoglanis* in Trichomycteridae.
- *Corydoras* follows the division of 2024 (Brochis, Gastrodermus, Hoplisoma, Osteogaster).

## 2026-12-27 — Teleostei VI
Sources: the Wikipedia revisions cited in the clade entries, PBDB and the Catalogue of Life.
- **Siluroidei** and **Andinichthyidae** hang from Siluriformes (volume clade of Teleostei V). The families stand directly in Siluroidei, except Ictaluroidea and Sisoroidea, on which studies agree; the "Big Africa" and "Big Asia" groups of molecular studies are not used.
- **Bagridae** is kept without Claroteidae, Auchenoglanididae, Horabagridae and *Austroglanis*. **Schilbeidae** is African only; Ailiidae and Horabagridae hold the Asian genera.
- *Heteropneustes* stands in Clariidae; Erethistidae in Sisorinae; Ageneiosidae in Auchenipteridae. Aspredinidae stay outside Sisoroidea.
- *Astephus*, once in Ictaluridae, and the other early fossils (Rhineastes, Bucklandium, Fajumia, Nigerium, Vorhisia...) stand in Siluroidei *incertae sedis*.
- Living genera without an agreed family: *Conorhynchos*, *Phreatobius*, *Kryptoglanis* (Siluroidei, *incertae sedis*).
## 2026-12-27 — Teleostei VII
Sources: the Wikipedia revisions cited in the clade entries, PBDB and the Catalogue of Life.
- **Euteleostei** hangs from Teleostei and holds Argentiniformes, Salmoniformes, Stomiati and Neoteleostei. *Lepidogalaxias* and Galaxiidae stand directly in it: studies disagree on the place of the second.
- **Salmoniformes** includes the pikes and mudminnows (Esocoidei), as in the cited classification; many authors use an order Esociformes. *Dallia* and *Novumbra* stand in Esocidae.
- **Stomiati** = Osmeriformes + Stomiiformes; the dragonfishes are therefore outside Neoteleostei, against older classifications. Phosichthyidae follows the revision of 2025.
- **Neoteleostei** holds Ateleopodidae, Aulopiformes and Myctophiformes; Acanthomorpha will have volumes of its own.
- **Enchodontoidei** is used as a suborder of Aulopiformes; some studies scatter its members. Eurypholidae stand in Enchodontidae.
- Fossils once filed in Salmoniformes or Clupeiformes without a modern placement (Gaudryella, Gharbouria, Goudkoffia, Wenzichthys, Erichalcis...) stand in Euteleostei *incertae sedis*.

## 2026-12-28 — Teleostei VIII
Sources: the Wikipedia revisions cited in the clade entries, PBDB and the Catalogue of Life.
- **Acanthomorpha** hangs from Neoteleostei and holds Lampriformes, Paracanthopterygii, Polymixiiformes and Acanthopterygii; the order of these branches is debated, so no group joins two of them. **Ctenothrissiformes** stand beside it: they are usually read as its near relatives.
- **Lampriformes** without *Stylephorus*, which stands with *Parastylephorus* in Paracanthopterygii next to the cods. Bathysomidae and Palaeocentrotidae get no clade (one or two genera, M6).
- **Aipichthyoidea** = Aipichthyidae + Aipichthyoididae; the wider group Lamprimorpha is not used. *Pharmacichthys*, *Pycnosteroides* and *Magrebichthys* stand in Acanthomorpha *incertae sedis*.
- **Gadiformes**: suborders Gadoidei (Phycidae, Gaidropsaridae, Lotidae, Gadidae) and Macrouroidei in the wide sense of the cited classification; *Raniceps*, *Steindachneria* and Merlucciidae directly in the order. *Mirapinna*, *Megalomycter* and their kin, larvae and males of whalefishes, stand in Cetomimidae.
- **Polymixiiformes**: only Polymixiidae is a clade; the other Cretaceous families have one or two genera.
- **Acanthopterygii**: Beryciformes, Trachichthyiformes and Holocentriformes are three orders (PBDB files their fossils together in Beryciformes). *Hoplopteryx*, *Acrogaster*, *Lissoberyx* and other Cretaceous genera stand in Trachichthyiformes.

## 2026-12-28 — Teleostei IX
Sources: the Wikipedia revisions cited in the clade entries, PBDB and the Catalogue of Life.
- **Percomorpha** hangs from Acanthopterygii (Teleostei VIII) and holds, in this volume, Ophidiiformes, Batrachoididae and Gobiiformes; the next percomorph volumes hang from it. The order of the first branches differs between analyses, so none of them is joined in a wider clade.
- **Ophidiiformes**: Ophidiidae (with Ophidiinae), Carapidae and Bythitoidei (Bythitidae, Dinematichthyidae). *Acanthonus* and the other deep-sea cusk-eels stay in Ophidiidae in the wide sense. *Pastorius* stands in the order *incertae sedis*.
- **Batrachoididae**: four subfamilies; the order Batrachoidiformes adds nothing (M6).
- **Gobiiformes** in the wide sense: Apogonoidei (Apogonidae and *Kurtus*, the only genus of Kurtidae) and Gobioidei, with *Trichonotus* directly in the order. PBDB splits them into Kurtiformes and Gobiiformes.
- **Gobioidei**: Rhyacichthyidae, Odontobutidae, Milyeringidae, Eleotridae, Xenisthmidae, Butidae, Thalasseleotrididae, Oxudercidae and Gobiidae. Oxudercidae holds the mudskippers, eel gobies and Sicydiinae; the wormfishes and dartfishes stand in Gobiidae.
- *Paralates*, *Pirskenius*, *Laubeichthys* and *Simpsonigobius* stand in Gobioidei *incertae sedis*; *Carlomonnius* in Butidae *incertae sedis*.

## 2026-12-28 — Teleostei X
Sources: the Wikipedia revisions cited in the clade entries, PBDB and the Catalogue of Life.
- Two roots, **Syngnathiformes** and **Scombriformes**, hang side by side from Percomorpha (Teleostei IX): analyses disagree on whether they are sister groups.
- **Syngnathiformes**: Syngnathoidei (Aulostomidae, Fistulariidae, Centriscidae, Solenostomidae, Syngnathidae), Callionymoidei, Mullidae, Dactylopteridae, Pegasidae and the extinct Aulorhamphidae; the relations between these branches differ between analyses, so the last four hang directly from the order.
- **Scombriformes** in the wide sense: Scombridae (with four tribes), Gempylidae, Trichiuridae, Euzaphlegidae, Bramidae, Caristiidae, Centrolophidae, Chiasmodontidae, Nomeidae, Pomatomidae and Stromateidae; the order of the families is not settled, so no suborder is used.
- The billfishes and Palaeorhynchidae are left to the volume of Carangaria.
- Fossils that no analysis places stand in the order or family they share, *incertae sedis*.
- The backbone nodes of the first prototype for Syngnathiformes and its families are removed: the entries of this volume replace them. *Aulostomoidea* and *Draconettidae* get no clade (M6). *Rhamphosus* was a misspelling of *Ramphosus*, which has an entry.

## 2026-12-28 — Teleostei XI
Sources: the Wikipedia revisions cited in the clade entries, PBDB and the Catalogue of Life.
- Two roots, **Anabantaria** and **Carangaria**, hang side by side from Percomorpha (Teleostei IX). Recent studies read them as sister groups; no joint clade is used because it has no settled name.
- **Carangaria** is used for the group that Eschmeyer's Catalog of Fishes calls Carangiformes in the wide sense. **Carangiformes** is kept for Carangidae, Echeneidae and their single-genus relatives (*Coryphaena*, *Rachycentron*, *Nematistius*); **Istiophoriformes** and **Pleuronectiformes** stand beside it. The other families hang directly from Carangaria, since their order is not settled.
- **Synbranchiformes** includes *Indostomus*, once placed with the sticklebacks. **Anabantiformes**: Anabantoidei, Channoidei and Nandoidei.
- Families and subfamilies of one genus get no clade (M6): *Aenigmachanna*, *Helostoma*, *Centropomus*, *Leptobrama*, *Mene*, *Paralichthodes*, *Oncopterus* and others stand in the group above. Trachinotinae is kept for symmetry with the other jack subfamilies.
- **Bothidae** without *Grammatobothus*, *Monolene* and *Taeniopsetta*, which stand in Pleuronectiformes *incertae sedis*: studies of 2025 give each its own family. *Citharichthys*, *Etropus*, *Cyclopsetta* and *Syacium* form **Cyclopsettidae**; *Peltorhamphus* (Bothidae in PBDB) stands in Rhombosoleidae.
- **Billfishes**: *Aglyptorhynchus* and *Pseudotetrapturus* (Palaeorhynchidae in PBDB) and *Hemirhabdorhynchus* (Istiophoridae in PBDB) stand in Istiophoriformes *incertae sedis*.
- Against PBDB: *Congorhynchus* (Blochiidae) and *Nardoichthys* (Anabantiformes) stand in Percomorpha *incertae sedis*, with *Cyclopoma*, *Exellia* and *Quasimullus*. *Opisthomyzon* is a stem remora in Echeneidae.

## 2026-12-28 — Teleostei XII
Sources: the Wikipedia revisions cited in the clade entries, PBDB and the Catalogue of Life.
- **Ovalentaria** hangs from Percomorpha (Teleostei IX) and opens the group; Cichliformes and Atherinomorpha are in Teleostei XIII. The families hang directly from it, because the wide Blenniiformes of the Catalog of Fishes (with damselfishes, clingfishes, dottybacks and others) and the place of Ambassidae and Mugilidae are not settled between analyses.
- **Polycentridae** stands directly in Ovalentaria: some classifications put it in Cichliformes, others do not. *Afronandus* and *Polycentropsis* belong to it, not to the Asian leaffishes (GBIF: Nandidae).
- **Pomacentridae** follows the four subfamilies of recent phylogenies: clownfishes are the tribe Amphiprionini inside Pomacentrinae, and *Acanthochromis* and *Altrichthys* stand in Pomacentrinae. *Abudefduf*, alone in Glyphisodontinae, stands directly in the family; the Eocene and Miocene fossils and *Lepidozygus* stand there *incertae sedis*.
- **Blennioidei**: the six families of true blennies. *Clinus* and *Tripterygion*, filed in Blenniidae by PBDB, stand in the families named after them. Blenniidae: Blenniinae and Salariinae, as in the cited revisions.
- **Gobiesocidae** has no subfamilies here: nine were proposed in 2020, but the harvested sources do not list their genera.
- *Pelecorapis* and *Syllaemus*, Cretaceous fishes PBDB files in Mugilidae, are synonyms of *Apsopelix* (Actinopterygii II) and went to its excluded names.

## 2026-12-28 — Teleostei XIII
Sources: the Wikipedia revisions cited in the clade entries, PBDB and the Catalogue of Life.
- **Cichliformes** (Cichlidae and *Pholidichthys*) and **Atherinomorpha** hang from Ovalentaria (Teleostei XII).
- **Cichlidae**: four subfamilies. **Cichlinae** with four tribes; *Cichla*, *Astronotus* and *Retroculus*, each alone in its tribe, stand directly in it. **Pseudocrenilabrinae** with the tribes that hold two genera or more; *Heterochromis*, *Tylochromis*, *Etia*, *Coptodon*, *Heterotilapia*, *Coelotilapia*, *Gobiocichla*, *Boulengerochromis*, *Benthochromis* and *Cyphotilapia* stand directly in it (M6). The old Tilapiini are split as in the revision of 2013. Tropheini is nested in Haplochromini.
- *Trematocara* stands in Bathybatini and *Greenwoodochromis* in Limnochromini; some authors give each its own tribe. *Pelmatochromis* and *Trematochromis* are *incertae sedis* in Chromidotilapiini and Haplochromini.
- Fossil cichlids: *Proterocara* and *Palaeocichla* in Cichlinae, *Tugenchromis* in Pseudocrenilabrinae, *Oreochromimos* in Oreochromini, *Warilochromis* in Haplochromini.
- **Atheriniformes**: seven families; *Iso*, *Notocheirus*, *Atherion* and *Dentatherina* directly in the order. **Beloniformes**: Hemiramphidae is kept in its usual sense although flyingfishes arose among halfbeaks. The fossils of the PBDB family Cobitopsidae stand in the order *incertae sedis*.
- **Cyprinodontiformes**: the families hang directly from the order. Procatopodidae, Aphaniidae, Pantanodontidae and Valenciidae are families of their own; *Orestias* and *Pseudorestias* stay in Cyprinodontidae *incertae sedis*, because a family Orestiidae is under discussion. *Aplocheilus* (Cyprinodontidae in PBDB) stands in Aplocheilidae and *Rivulus* in Rivulidae.
- *Priscacara*, which PBDB files in Cichliformes, is left to the volume of the perch-like fishes.

## 2026-12-29 — Teleostei XIV
Sources: the Wikipedia revisions cited in the clade entries, PBDB and the Catalogue of Life.
- **Eupercaria** hangs from Percomorpha (Teleostei IX). Its orders are Perciformes here, Labriformes, Centrarchiformes and Acropomatiformes in Teleostei XV and Acanthuriformes in Teleostei XVI.
- **Perciformes** has six suborders: Percoidei, Notothenioidei, Scorpaenoidei, Cottoidei, Gasterosteoidei and Zoarcoidei hang from it. The old Scorpaeniformes and Gasterosteiformes are inside.
- **Serranidae** is split into Serranidae, Epinephelidae, Anthiadidae, Liopropomatidae and Grammistidae, as in the cited revisions. PBDB still files most of their genera in Serranidae.
- **Scorpaenoidei**: Synanceiidae in the wide sense holds the waspfishes and velvetfishes (Tetraroginae, Aploactininae, Pataecinae and others); Scorpaenidae holds the rockfishes (Sebastinae) and lionfishes (Pteroinae).
- **Zoarcoidei**: Stichaeidae in the narrow sense; Opisthocentridae, Lumpenidae, Eulophiidae, Cebidichthyidae and Neozoarcidae stand as families of their own.
- *Trispinax* (extinct Trispinachidae) stands directly in Perciformes and *Vixperca* in Percomorpha, both *incertae sedis*. *Mioplosus* (Percidae in PBDB) moves to Latidae.

## 2026-12-29 — Teleostei XV
Sources: the Wikipedia revisions cited in the clade entries, PBDB and the Catalogue of Life.
- **Labriformes**, **Centrarchiformes** and **Acropomatiformes** hang from Eupercaria (Teleostei XIV).
- **Labriformes** holds Labridae and Uranoscopoidei (stargazers, sand lances, sandperches). **Labridae** includes the parrotfishes (Scarinae) and the weed whitings (in Hypsigenyinae) and follows the eight subfamilies of the cited revision.
- **Centrarchiformes**: Centrarchoidei (sunfishes, temperate perches, mandarin fishes), Terapontoidei (grunters, sea chubs, nibblers, stripeys) and Cirrhitoidei (hawkfishes, trumpeters). PBDB files most of these families in Perciformes.
- *Caesioscorpis* (Terapontoidei), *Plioplarchus* and *Oligoplarchus* (Centrarchidae) and *Schuettea* (Acropomatiformes) were harvested with the neighbouring volumes and stand here. *Dinoperca* and *Centrarchops* go to Teleostei XVI.
- Fossils that no source places in an order of Eupercaria stand directly in it, *incertae sedis*; many are wrasse-like or perch-like fishes of the Eocene of Monte Bolca.

## 2026-12-29 — Teleostei XVI
Sources: the Wikipedia revisions cited in the clade entries, PBDB and the Catalogue of Life.
- **Acanthuriformes** hangs from Eupercaria (Teleostei XIV) in the wide sense of recent phylogenies (Near and Thacker 2024): **Lophiiformes** (anglerfishes) and **Tetraodontiformes** (pufferfishes and relatives) are nested inside, together with families long filed in Perciformes, such as snappers, sea breams, grunts, croakers, butterflyfishes and angelfishes. The families hang directly from the order where analyses disagree on the branches between them.
- **Acanthuroidei** holds Luvaridae, Zanclidae and Acanthuridae.
- **Lophiiformes**: Antennariidae in the wide sense, with the handfishes and other small families as subfamilies; the deep-sea anglerfishes form Ceratioidei. Families with a single genus have no clade entry (M6): their genera stand directly in Ceratioidei.
- **Tetraodontiformes**: the Cretaceous Plectocretacicoidei are kept inside the order; *Iraniplectus* stands in it *incertae sedis*.
- *Xenotolithus* is *incertae sedis* in Sciaenidae. *Dinoperca* and *Centrarchops*, harvested with Teleostei XV, form Dinopercidae here.

## 2026-12-29 — Chondrichthyes I
Sources: the Wikipedia revisions cited in the clade entries (with the studies they summarise) and PBDB.
- **Chondrichthyes** leaves the backbone and becomes the root of the volume; it hangs from Gnathostomata.
- **Acanthodians**: recent analyses find them on the stem of Chondrichthyes as a paraphyletic series. PBDB has a class Acanthodii beside the group; the atlas has no clade of that name. Diplacanthiformes, Ischnacanthiformes, Acanthodiformes and the families Climatiidae, Gyracanthidae and Sinacanthidae hang from Chondrichthyes.
- **Symmoriiformes** (with Cladoselachidae) hangs from Chondrichthyes: the braincase of *Dwykaselachus* suggests relatives of the chimaeras, other studies place the order near sharks or on the stem.
- **Holocephali** is taken in the wide sense (all fishes closer to chimaeras than to sharks), with Eugeneodontiformes, Petalodontiformes, Iniopterygiformes and the tooth-plate groups. "Orodontiformes", "Bradyodonti" and "Paraselachimorpha" are artificial and get no clade.
- **Ctenacanthiformes** follows Hodnett and colleagues 2024: *Glikmanius*, *Dracopristis*, *Kaibabvenator*, *Nanoskalme*, *Bythiacanthus*, *Avonacanthus* and *Glencartius* in Heslerodidae. **Xenacanthiformes** is kept apart, although several studies nest it among the ctenacanths.
- **Phoebodontiformes** and **Jalodontidae** hang from Chondrichthyes. *Cladodus*, *Cladodoides* and other cladodont teeth stand in Elasmobranchii, *incertae sedis*.
- *Palaeospondylus* stands in Gnathostomata, *incertae sedis*.

## 2026-12-29 — Chondrichthyes II
Sources: the Wikipedia revisions cited in the clade entries and PBDB.
- **Euselachii** hangs from Elasmobranchii (Chondrichthyes I) and holds Hybodontiformes, Protacrodontidae, Sphenacanthidae and **Neoselachii** (Synechodontiformes, Selachii, and Batomorphi in Chondrichthyes III).
- **Orthacodontidae**, *Paraorthacodus*, *Welcommia* and *Pseudonotidanus* stand in Neoselachii: studies disagree between Hexanchiformes and Synechodontiformes.
- **Ptychodontidae** moves from the hybodonts or rays to Lamniformes, after the whole bodies of *Ptychodus* from Mexico.
- **Catsharks** are split into Scyliorhinidae, Pentanchidae and Atelomycteridae; Carchariidae is separate from Odontaspididae; *Galeocerdo* stands outside Carcharhinidae. Eoptolamnidae is included in Pseudoscapanorhynchidae.
- *Galeocorax* goes to Pseudocoracidae and *Striatolamia* to Odontaspididae, against PBDB. *Echinorhinus* and its fossils form Echinorhiniformes.
- Families with one genus in the atlas (Stegostomatidae, Megachasmidae, Pseudocarchariidae, Leptochariidae, Oxynotidae...) get no clade.

## 2026-12-29 — Chondrichthyes III
Sources: the Wikipedia revisions cited in the clade entries and PBDB.
- **Batomorphi** hangs from Neoselachii (Chondrichthyes II), beside Selachii: molecular studies refute the old view that rays are flattened sharks.
- Its orders are Rajiformes, Rhinopristiformes, Torpediniformes and Myliobatiformes. **Platyrhinidae** hangs from Batomorphi: morphology groups it with stingrays, molecules with electric rays.
- **Asterodermidae** (Spathobatidae, the only family of Apolithabatiformes) and **Toarcibatidae** (formerly "Archaeobatidae") hang from Batomorphi, as Jurassic branches outside the living orders.
- **Sclerorhynchoidei** hangs from Rajiformes. **Ganopristidae** (the older name of Sclerorhynchidae) keeps *Sclerorhynchus*, *Libanopristis* and *Micropristis*; the other genera of PBDB's Sclerorhynchidae stand in the suborder.
- **Potamotrygonidae** includes the marine *Styracura*; *Paratrygon* moves there from Dasyatidae (PBDB). Dasyatidae has its four living subfamilies.
- *Zanobatus*, *Hexatrygon*, *Plesiobatis* and *Aetobatus* stand directly in Myliobatiformes (families with one living genus). *Heliobatis* and *Asterotrygon* are early stingrays, *incertae sedis*, not Dasyatidae.

## 2026-12-30 — Placodermi
Sources: the Wikipedia revisions cited in the clade entries (with the cladograms of Zhu and colleagues 2016, Dupret and colleagues 2009 and Boyle and Ryan 2017) and PBDB.
- The node **Placodermi** leaves the backbone without a clade entry: most analyses find the placoderms to be a series of branches below the living jawed vertebrates. **Antiarchi, Petalichthyida, Ptyctodontida, Rhenanida, Arthrodira** and Pseudopetalichthyida hang from Gnathostomata.
- **Acanthothoraci** has no clade for the same reason; its families Palaeacanthaspididae and Weejasperaspididae hang from Gnathostomata. *Radotina*, *Kolymaspis*, *Hagiangella*, *Breizosteus* and *Brindabellaspis* stand there *incertae sedis*, with the maxillate placoderms *Entelognathus*, *Qilinyu* and *Bianchengichthys*.
- **Phyllolepida** is nested in Arthrodira (Dupret and colleagues 2009). PBDB's order Phlyctaeniiformes is not used.
- **Brachythoraci** > Homostiidae, Buchanosteidae, **Eubrachythoraci** > Coccosteomorphi (Coccosteidae, Panxiosteidae, Incisoscutoidea) and Pachyosteomorphi (Dunkleosteoidea, Aspinothoracidi), after Zhu and colleagues 2016.
- Against PBDB: *Eastmanosteus*, *Westralichthys* and *Kiangyousteus* in Dunkleosteidae; *Compagopiscis* in Incisoscutoidea; *Protitanichthys* in Coccosteidae; *Goodradigbeeon* in Buchanosteidae; *Brachyosteus* in Selenosteidae; *Tapinosteus* in Aspinothoracidi; *Tiaraspis* in Groenlandaspididae.

## 2026-12-30 — Jawless vertebrates
Sources: the Wikipedia revisions cited in the clade entries (with the trees of Miyashita and colleagues 2019, Reeves and colleagues 2023, Randle and colleagues 2025, Sansom 2009, Wilson and Märss 2009 and Zhang and colleagues 2026) and PBDB.
- The node **Ostracoderms** leaves the backbone without a clade entry (a series of branches); its groups hang from Vertebrata: Pteraspidomorphi, Thelodonti, Anaspida, Galeaspida, Pituriaspida, Osteostraci, and Euphaneropidae and Myllokunmingiidae.
- **Cyclostomi** replaces the node Cyclostomata, a name also used for an order of moss animals. It holds Petromyzontiformes and Myxinidae; Geotria and Mordacia, single genera of their families, stand in Petromyzontiformes.
- PBDB places Anaspida in Cyclostomata; analyses disagree, so it hangs from Vertebrata, like *Jamoytius* and *Lasanius*.
- **Heterostraci**: Amphiaspidida beside Cyathaspidiformes (Randle and colleagues 2025). Protopteraspididae is paraphyletic and has no clade. Psammosteids are united in Psammosteidae in the wide sense.
- **Thelodontiformes** in the wide sense of Wilson and Märss 2009; the orders Loganelliiformes, Phlebolepidiformes and Shieliiformes of PBDB are inside.
- **Osteostraci**: *Ateleaspis*, *Hirella*, *Hemicyclaspis*, *Cephalaspis* and other genera outside Zenaspidida, Benneviaspidida and Thyestiida stand directly in the group. *Zychaspis* moves out of Scolenaspididae.

## 2026-12-30 — Conodonta
Sources: the Wikipedia revisions cited in the clade entries (with Sweet and Donoghue 2001 and Donoghue and colleagues 2008) and PBDB.
- **Conodonta** hangs from Vertebrata. It is taken in the wide sense; the true conodonts form **Euconodonta** and the paraconodonts stand directly in Conodonta, *incertae sedis*, because Paraconodontida is probably the ancestral stock and not a natural group.
- **Prioniodinida** and **Ozarkodinida** are nested in Prioniodontida, the "complex conodonts" (Donoghue and colleagues 2008); PBDB has Ozarkodinida beside it.
- Families with one or few genera and no clear features (Ansellidae, Dapsilodontidae, Cornuodontidae, Serratognathidae, Vjalovognathidae, Mestognathidae...) have no clade (M6): their genera stand in the order.
- Coleodontidae and Strachanognathidae have no agreed order: their genera stand in Euconodonta, *incertae sedis*.

## 2027-01-01 — Eurypterida and relatives
Sources: the Wikipedia revisions cited in the clade entries (with the classification of Lamsdell 2025 for eurypterids and Lamsdell 2020 for horseshoe crabs) and PBDB.
- The nodes **Eurypterida**, **Xiphosura** and **Arthropleuridea** are now clades of the volume. Chasmataspidida, Bunodidae and Pseudoniscidae join them in Chelicerata; **Euthycarcinoidea** hangs from Mandibulata (stem of Myriapoda in Edgecombe and colleagues 2020, stem of Mandibulata in others) and **Thylacocephala** from Pancrustacea.
- **Synziphosurina** is a grade: *Weinbergina*, *Venustulus*, *Camanchia*, *Legrandella*, *Anderella*, *Bembicosoma*, *Pasternakevia*, *Smotrychaspis*, *Bunaia*, *Offacolus*, *Dibasterium* and *Setapedites* stand directly in Chelicerata, *incertae sedis*.
- Families with a single genus (Erieopteridae, Eurypteridae, Alkenopteridae, Hughmilleriidae, Ciurcopteridae and others) have no clade (M6): their genera stand in the next group. Xiphosurida holds Belinuridae and Limulina.
- *Willwerathia* and *Maldybulakia* stand in Euarthropoda, *incertae sedis*; *Microdecemplex* in Myriapoda (a chilognathan millipede in a study of 2024, an arthropleuridean before).
- Against PBDB: *Leiopterella* is a synonym of *Pagea* (Lamsdell 2025); *Marsupipterus* is a phyllocarid; *Elleria* a trilobite. The orders and families of Thylacocephala are not used.

## 2027-01-01 — Ediacaran and Cambrian animals
Sources: the Wikipedia revisions cited in the clade entries, with the studies they cite, and PBDB.
- The volume hangs from several nodes (`attach_to`), because its groups are not one branch. In Metazoa: Rangeomorpha, Erniettomorpha, Arboreomorpha, Proarticulata, Trilobozoa, Cloudinidae, Chancelloriidae. **Petalonamae** is not used, because its unity is disputed.
- The node **Cambrian lobopodians** leaves the backbone: it is a series of branches. Luolishaniidae and Hallucigeniidae hang from Panarthropoda; the other genera stand there, *incertae sedis*. *Kerygmachela*, *Pambdelurion*, *Megadictyon* and *Jianshanopodia*, nearer to the arthropods, stand in Arthropoda in the wide sense. **Dinocaridida** is not used for the same reason.
- **Radiodonta**, **Opabiniidae**, Isoxyida and Fuxianhuiida hang from Arthropoda in the wide sense; Megacheira and Marrellomorpha from Euarthropoda; Hymenocarina from Mandibulata.
- *Chuandianella* leaves Hymenocarina (study of 2022). *Mollisonia*, *Sanctacaris*, *Habelia*, *Utahcaris* and *Wisangocaris* stand in Chelicerata.
- **Vetulicolia** and **Cambroernida** hang from Deuterostomia. Most studies put the first on the stem of the chordates and the second near echinoderms and hemichordates. *Yunnanozoon* stands beside them.
- *Dinomischus*, *Daihua*, *Xianguangia* and *Siphusauctum* stand in Ctenophora, *incertae sedis*. *Nectocaris*, *Nektognathus* and *Nectocotis* stand in Bilateria: the 2025 study points to the arrow worms, a group the tree does not have yet.
- **Halwaxiida** is not used (most analyses do not recover it): Halkieriidae, *Wiwaxia* and *Orthrozanclus* stand in Spiralia.

## 2027-01-01 — Trilobites I
Sources: the Wikipedia revisions cited in the clade entries (with Pollitt and colleagues 2005 for the lichids and Bignon and colleagues 2020 for the trinucleids) and PBDB.
- **Lichida**, **Odontopleurida**, **Harpetida** and **Trinucleida** hang from Trilobita. Trinucleida is an order of its own (Bignon and colleagues 2020), no longer a superfamily of Asaphida.
- **Damesellidae** stands in Lichida, as in PBDB; English Wikipedia has it in Odontopleurida. Some authors unite the two orders.
- **Lichidae**: only Lichinae (with the tribes Lichini, Platylichini, Tetralichini, Echinolichini and Dicranopeltini) and Trochurinae are used; *Homolichas* and *Leiolichas* (Homolichinae) and the genera without a subfamily stand in the family. Dorypygellidae, with two genera, has no clade.
- **Odontopleuridae**: Odontopleurinae, Miraspidinae (with Ceratocephalinae) and Apianurinae; the genera of Acidaspidinae and Koneprusiinae, and those without a subfamily, stand in the family.
- **Liostracinidae** is left for the other trilobites, as in PBDB.

## 2027-01-01 — Graptolites and other pterobranchs
Sources: the Wikipedia revisions cited in the clade entries, which follow the revised Treatise on Invertebrate Paleontology (Maletz 2014, 2023) and the trees of Mitchell and colleagues 2007 and 2013 and Melchin and colleagues 2011, and PBDB.
- **Pterobranchia** hangs from Hemichordata and holds **Graptolithina**, with the living *Rhabdopleura* inside (Mitchell and colleagues 2013). *Cephalodiscus* and *Rotaciurca* (Cephalodiscida) stand directly in Pterobranchia.
- **Dendroidea** is not used: the planktonic Graptoloidea arose inside it. Its families, Mastigograptidae, Callograptidae (with Acanthograptidae) and Dendrograptidae, hang from Graptolithina. The old orders Camaroidea, Crustoidea and Tuboidea are the families Cysticamaridae, Wimanicrustidae and Cyclograptidae.
- **Graptoloidea**: Anisograptidae, Sinograptina, Dichograptina, Glossograptina and Axonophora. Anisograptidae, Normalograptidae, Neodiplograptidae and Dimorphograptidae are probably ancestral series; they are kept because the Treatise uses them, with a note in each entry.
- **Axonophora** > Diplograptina and **Neograptina** (Normalograptidae, Retiolitoidea, Monograptoidea). Petalolithinae, an ancestral series, has no clade: its genera stand in Retiolitidae.
- Against PBDB: *Didymograptus* in Didymograptidae; *Kinnegraptus* and *Paradelograptus* in Sigmagraptidae; Linograptinae (*Linograptus*, *Abiesgraptus*...) and Cyrtograptidae in Monograptidae; *Clinoclimacograptus* in Normalograptidae; *Paraclimacograptus* in Neodiplograptidae; *Corynoides* and *Corynites* in Glossograptidae; *Agetograptus*, *Rivagraptus* and *Pseudorthograptus* in Retiolitidae.

## 2027-01-01 — Extinct echinoderms
Sources: the Wikipedia revisions cited in the clade entries (with Zamora and colleagues 2013, Smith 2005, Nardin and colleagues 2017, Sheffield and Sumrall 2019 and Sheffield and colleagues 2022) and PBDB.
- **Stylophora, Soluta, Cincta, Ctenocystoidea, Helicoplacoidea, Edrioasteroidea, Blastozoa, Cyclocystoidea** and **Ophiocistioidea** hang from Echinodermata. PBDB has Stylophora and Soluta inside Blastozoa; analyses disagree, so they stand one level higher. **Homalozoa** (carpoids) is obsolete and not used.
- *Ctenoimbricata* and *Helicocystis* stand in Echinodermata, as early branches outside the classes.
- **Eocrinoidea** is an ancestral series, **Diploporita** and **Rhombifera** are not natural groups in recent studies: no clades. Their genera stand in Lepidocystidae, Rhipidocystidae, Glyptocystitida, Hemicosmitida, Caryocystitida, Sphaeronitida and Aristocystitidae, or directly in Blastozoa, *incertae sedis*.
- **Coronata**, **Parablastoidea**, **Paracrinoidea** and **Blastoidea** hang from Blastozoa. Fissiculata is kept; the genera of **Spiraculata** without a family stand in Blastoidea, and its families there or in Pentremitida and Cribroblastida.
- **Mitrata** holds Anomalocystitidae; PBDB's suborders of mitrates are not used. **Cornuta** is probably an ancestral series, kept until its members are placed in smaller natural groups.
- *Springerocystis*, *Columbocystis* and *Foerstecystis* (eocrinoids in PBDB) stand in Paracrinoidea.

## 2027-01-01 — Archaeocyaths
Sources: PBDB, whose classification follows the revised Treatise (Debrenne, Zhuravlev and Kruse 2012), and the list of orders and suborders in English Wikipedia (Archaeocyatha, revision 1393364837).
- **Archaeocyatha** hangs from Porifera (Rowland 2001): calcified sponges, not a phylum of their own.
- The six orders of the Treatise and the suborders with at least two genera have clades; superfamilies and families with fewer than four genera have none (M6): their genera stand in the suborder, and the entry names the family.
- The old groups **Regulares** and **Irregulares** are not used. No published phylogeny tests the orders: they may not all be natural groups.
- *Arimasia* (Ediacaran), *Rosnaiella* and *Bacatocyathus* stand directly in Archaeocyatha, *incertae sedis*.

## 2027-01-01 — Heteromorph ammonoids
Sources: the Wikipedia revisions cited in the clade entries, which follow the revised Treatise (Wright 1996), Mikhailova and Baraboshkin 2009, and PBDB.
- **Ancyloceratina**, **Spiroceratidae** and **Choristoceratoidea** hang from Ammonoidea, each on its own: shells uncoiled at least three times. The orders Ammonitida and Ceratitida get their clades with the other ammonoids.
- **Deshayesitoidea** (Ammonitina in PBDB), **Crioceratitidae** (Perisphinctoidea in PBDB) and **Bochianitidae** (a superfamily of its own in PBDB) stand in Ancyloceratina, as in the revised Treatise. The origin of the suborder, and whether it is one natural group, is disputed (note in the entry).
- **Acanthohoplitidae**, **Aegocrioceratidae**, **Protancyloceratidae** and **Scaphitidae** hang directly from Ancyloceratina: the sources disagree on their superfamilies, or the superfamily would hold a single family (M6).
- **Turrilitoidea** with six families; the separate suborder Turrilitina is not used. *Hamites* is probably an ancestral series; Hamitidae is kept with that caveat.
- Families with one or two genera (Astiericeratidae, Trochleiceratidae, Cochloceratidae, Megacrioceratidae) have no clade.
- Genera absent from PBDB were placed after the family lists of Wikipedia; *Schaffhauseria* stands in Ancyloceratina, *incertae sedis*.

## 2027-01-02 — Rudists
Sources: Skelton 2013 (classification for the revised Treatise), Mitchell 2013 (antillocaprinids), PBDB, which follows both, and the Wikipedia revisions cited in the clade entries.
- **Hippuritida** hangs from Bivalvia. The megalodontids and the venerid *Chamoidea*, sometimes called rudists, are not in it.
- **Requienioidea** (fixed by the left valve) beside the suborder **Radiolitidina** (Hippuritidina in some lists) with two superfamilies, Radiolitoidea and Caprinoidea. The suborder Requieniidina would hold one superfamily and gets no clade (M6).
- ***Caprotina*** stands in Caprotinidae, the family that carries its name (T2), not in Caprinulidae as in PBDB.
- Genera without a family in PBDB (*Cryptaulia*, *Palus*, *Pseudopironaea*...) stand in Hippuritida, *incertae sedis*.

## 2027-01-02 — Griffinflies and beaked insects
Sources: the Wikipedia revisions cited in the clade entries, Carpenter 1992 (Treatise), Sroka and others 2015, PBDB.
- **Meganisoptera** moves from Insecta into **Odonatoptera**, a new clade that will also hold the true dragonflies; *Geropteron* (order Geroptera, one genus) stands directly in it. Some studies see the griffinflies as a grade; they are kept as a clade because most works use them, with a note.
- **Palaeodictyopterida** hangs from Insecta. Palaeoptera gets no clade: it is probably not a natural group.
- **Palaeodictyoptera** gets no clade: it is the ancestral series of the other beaked orders. Its families hang from Palaeodictyopterida; genera without a family stand there, *incertae sedis*.
- **Megasecoptera**, **Diaphanopterodea** and **Permothemistida** hang from Palaeodictyopterida, each on its own; Megasecopteromorpha (Béthoux 2020, in PBDB) is not used yet.
- Families with one or two genera have no clade; **Permoneuridae** (without an order in PBDB) stands in Palaeodictyopterida, *incertae sedis*, after GBIF.

## 2027-01-02 — Early nautiloids
Sources: the Wikipedia revisions cited in the clade entries (which follow the Treatise, Teichert 1964, and later work), Evans and King 2012, King and Evans 2019, Pohle and others 2022, PBDB.
- **Endocerida**, **Bisonocerida**, **Actinocerida**, **Discosorida**, **Ascocerida**, **Yanhecerida** and **Protactinocerida** hang from Cephalopoda one by one. The larger groups (Endoceratoidea, Orthoceratoidea, Multiceratoidea) get no clade yet: Endoceratoidea in PBDB joins the endocerids with the bisonocerids, which Evans and King (2012) showed to be of separate origin, and authors place the ascocerids in two different groups.
- **Ruedemannoceratidae** moves from Actinocerida (PBDB) to Discosorida, as its oldest family.
- ***Kayoceras***, ***Endodiscosorus*** and ***Stokesoceras*** stand in Discosoridae (Treatise), not in Lowoceratidae (PBDB); Lowoceratidae is left with two genera and gets no clade. ***Elrodoceras*** stands in Armenoceratidae.
- ***Plectronoceras*** and ***Majoceras*** stand directly in Cephalopoda, *incertae sedis*: their orders (Plectronocerida, an ancestral series; Intejocerida) have no other genus in the harvest.
- *Orthoceras* and *Nautilus* stay in the outline under Nautiloidea until their volumes.

## 2027-01-02 — Oncocerids
Sources: the Wikipedia revisions cited in the clade entries (after Flower 1950 and Sweet 1964), King and Evans 2019, PBDB.
- **Oncocerida** hangs from Cephalopoda, like the orders of the volume of early nautiloids.
- ***Balashovia*** stands in Archiacoceratidae and ***Megaloceras*** in Karoceratidae (English Wikipedia); PBDB gives them no family.
- ***Valhalloceras*** stands directly in Oncocerida, *incertae sedis*: its family, Phthanoncoceratidae, has no other genus in the harvest.
- Families with one genus (Hercoceratidae, Maelonoceratidae, Oocerinidae, Parauloceratidae) get no clade; the genus stands in the order with a note.

## 2027-01-02 — Belemnites and relatives
Sources: the Wikipedia revisions cited in the clade entries, Doyle and Shakides 2004, Iba and others 2012, Fuchs and others 2013 and 2016, Mutterlose 1998, PBDB.
- **Belemnitida**, **Aulacocerida**, **Phragmoteuthida** and **Diplobelida** hang from Coleoidea one by one. Belemnoidea gets no clade: recent studies find the living ten-armed cephalopods inside it.
- ***Belemnella***, ***Belemnellocamax***, ***Belemnocamax***, ***Gonioteuthis*** and ***Neobelemnella*** stand in Belemnitellidae; ***Cylindroteuthis***, ***Acroteuthis***, ***Pachyteuthis*** and ***Simobelus*** in Cylindroteuthididae; ***Oxyteuthis***, ***Aulacoteuthis*** and ***Praeoxyteuthis*** in Oxyteuthididae; ***Peratobelus*** in Dimitobelidae; ***Pseudodicoelites*** and ***Lenobelus*** in Pseudodicoelitidae; ***Conobelus*** and ***Pachyduvalia*** in Duvaliidae. PBDB gives most of them no family, and files *Cylindroteuthis* and *Acroteuthis* in Belemnitidae.
- ***Ostenoteuthis*** stands directly in Coleoidea, *incertae sedis*.

## 2027-01-02 — Hyoliths, tentaculites and machaeridians
Sources: the Wikipedia revisions cited in the clade entries, Moysiuk and others 2017, Liu and others 2020, Farsan 1994, Vinn and Zatoń 2012, Zatoń and Olempska 2017, Vinther and others 2008, PBDB.
- **Hyolitha** and **Tentaculita** hang from Spiralia: their link to the lophophorates is supported by soft parts and shell structure but still debated, and the lophophorates have no clade here. **Machaeridia** hangs from Annelida.
- **Two orders of hyoliths**: the families of Sulcavitida (PBDB) stand in Hyolithida, and Circothecida and Exilithecida in Orthothecida, as in the cited reviews. Toxeumorphorida gets no clade: its three genera stand in Hyolitha, *incertae sedis*.
- **Cornulitidae**, **Gonionowakiidae** and **Procorniculinidae** stand for orders of one family. Microconchida, Cornulitida and Trypanoporida sit beside Tentaculitida, not inside it as in PBDB.
- ***Pedunculotheca*** stands directly in Hyolitha (Sun and others 2018); ***Cupitheca*** too, *incertae sedis*, since it mixes features of both orders.

## 2027-01-02 — Lost orders of insects
Sources: the Wikipedia revisions cited in the clade entries, Prokop and others 2014 and 2023, Guan and others 2016, Béthoux 2007, Schubnel and others 2021, Pérez-de la Fuente and others 2022, Wipfler and others 2019, PBDB.
- **Neoptera** is the root of the volume and hangs from Insecta; the living orders of folding-winged insects will hang from it. **Polyneoptera** holds Archaeorthoptera, Paoliida and Protelytroptera (stem earwigs, in Exopterygota in PBDB).
- **Archaeorthoptera** holds Cnemidolestodea, Caloneurodea, Titanoptera, Geraridae and Cacurgidae. Titanoptera is a suborder of Orthoptera in PBDB; since studies disagree on whether it lies inside or beside that order, it stands in the clade both share.
- **Miomoptera**, **Hypoperlida**, **Glosselytrodea**, **Permosialidae** and **Permoberothidae** stand directly in Neoptera: their links to the living groups are not settled.
- **Protorthoptera** is an ancestral series and gets no clade.
- ***Pruvostia*** stands in Anthracoptilidae (English Wikipedia).

## 2027-01-02 — Tabulate corals
Sources: Hill 1981 (Treatise), the Wikipedia revisions cited in the clade entries, PBDB.
- **Tabulata** hangs from Cnidaria: Anthozoa has no clade yet. **Heliolitida** stands inside it, as in PBDB; some authors rank it beside the tabulates.
- **Halysitidae**, **Tetradiidae** and **Palaeacidae** stand for orders of one family (Halysitida, Tetradiida, Trachypsammiida).
- The suborders and superfamilies of PBDB (Alveolitina, Favositoidea, Auloporoidea, Syringoporoidea, Helioliticae, Proporicae...) get no clade (M6).
- ***Paleoalveolites*** stands directly in Tabulata, *incertae sedis*.

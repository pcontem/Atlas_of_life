"""Accepted genera (living / extinct) and families of every phylum, class and order of animals in the Catalogue of Life."""
import concurrent.futures as F, json, pathlib, time, urllib.parse, urllib.request
U = "https://api.checklistbank.org/dataset/3LR/nameusage/search?"
def get(**k):
    u = U + urllib.parse.urlencode(dict(k, status="ACCEPTED"))
    for i in range(6):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "atlas-of-life size probe"}), timeout=60))
        except Exception as e:
            err = e; time.sleep(3 * (i + 1))
    print("failed", u, err); return {}
taxa = []
for rank in ("PHYLUM", "CLASS", "ORDER"):
    off = 0
    while True:
        r = get(rank=rank, TAXON_ID="N", limit=500, offset=off)
        for x in r.get("result") or []:
            c = x.get("classification") or []
            taxa.append(dict(id=x["id"], rank=rank.lower(), name=(c[-1]["name"] if c else x["usage"]["label"]), path=[y["name"] for y in c]))
        off += 500
        if r.get("last", True) or not r.get("result"): break
taxa = [t for t in taxa if not {"Vertebrata", "Actinopterygii", "Aves", "Mammalia"} & set(t["path"])]
def size(t):
    n = lambda **k: get(TAXON_ID=t["id"], limit=0, **k).get("total")
    t.update(genera=n(rank="GENUS"), extinct=n(rank="GENUS", extinct="true"), families=n(rank="FAMILY"), species=n(rank="SPECIES"))
    return t
with F.ThreadPoolExecutor(6) as ex:
    taxa = list(ex.map(size, taxa))
p = pathlib.Path("data/raw/census"); p.mkdir(parents=True, exist_ok=True)
(p / "invertebrate_sizes.json").write_text(json.dumps(taxa, ensure_ascii=False, indent=0))
print(len(taxa))

"""Fame of every genus for the Genus spotlight (owner, 2026-12-09): English Wikipedia page views and language editions.

    python3 scripts/fetch/fame.py            # all genus entries → data/raw/fame/fame.json

Run by .github/workflows/fame.yml (GitHub Actions can reach Wikipedia). For each genus the article is the one its
entry cites (the `encyclopedia` source: birds often point to the species page, e.g. "Rifleman (bird)"), else the genus
name; redirects are followed. Two API calls per 50 genera:
  - en.wikipedia.org action=query prop=pageviews (daily views of the last 60 days, summed) + pageprops (Wikidata item)
  - wikidata.org wbgetentities props=sitelinks (number of Wikipedia language editions)
Only counts are stored; build.py turns them into percentiles (scripts/spotlight.py).
"""
import json, pathlib, sys, time, urllib.parse, urllib.request
from datetime import date

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "data/raw/fame/fame.json"
UA = {"User-Agent": "AtlasOfLife/1.0 (https://github.com/pcontem/Atlas_of_life)"}
WP = "https://en.wikipedia.org/w/api.php"
WD = "https://www.wikidata.org/w/api.php"
NOT_WIKIPEDIA = {"commonswiki", "specieswiki", "wikidatawiki", "metawiki", "mediawikiwiki", "sourceswiki", "outreachwiki",
                 "wikimaniawiki", "foundationwiki", "incubatorwiki"}


def fetch_json(url, params, tries=4):
    q = url + "?" + urllib.parse.urlencode(params)
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(q, headers=UA), timeout=60) as r:
                return json.loads(r.read())
        except Exception as ex:  # noqa: BLE001 — network: retry, then give up on this batch
            if i == tries - 1:
                print(f"  failed: {ex}", file=sys.stderr)
                return None
            time.sleep(3 * (i + 1))


def article_of(entry):
    """Title of the English Wikipedia article the entry cites, else the genus name."""
    for s in entry.get("sources") or []:
        u = s.get("url") or ""
        if s.get("kind") == "encyclopedia" and "en.wikipedia.org" in u:
            q = urllib.parse.parse_qs(urllib.parse.urlparse(u).query)
            if q.get("title"):
                return q["title"][0].replace("_", " ")
            if "/wiki/" in u:
                return urllib.parse.unquote(u.split("/wiki/", 1)[1]).replace("_", " ")
    return entry["name"]


def parse_query(resp, asked):
    """action=query answer → {asked title: (final title, views of the period, wikidata id)}."""
    q = (resp or {}).get("query") or {}
    step = {}
    for k in ("normalized", "redirects"):
        for x in q.get(k) or []:
            step[x["from"]] = x["to"]
    pages = {p["title"]: p for p in q.get("pages") or []}
    out = {}
    for t in asked:
        f, n = t, 0
        while f in step and n < 5:
            f, n = step[f], n + 1
        p = pages.get(f)
        if not p or p.get("missing") or p.get("invalid"):
            continue
        views = sum(v or 0 for v in (p.get("pageviews") or {}).values())
        out[t] = (f, views, (p.get("pageprops") or {}).get("wikibase_item"))
    return out


def parse_sitelinks(resp):
    """wbgetentities answer → {Q-id: number of Wikipedia language editions}."""
    out = {}
    for qid, ent in ((resp or {}).get("entities") or {}).items():
        sl = ent.get("sitelinks") or {}
        out[qid] = sum(1 for k in sl if k.endswith("wiki") and k not in NOT_WIKIPEDIA)
    return out


def query_all(params):
    """action=query with its continuations merged: the API gives the page views of a long list of titles a few at a time."""
    out, cont = None, {}
    for _ in range(60):
        r = fetch_json(WP, dict(params, **cont))
        if not r:
            break
        if out is None:
            out = r
        else:
            pages = {p["title"]: p for p in (out.get("query") or {}).get("pages") or []}
            for p in (r.get("query") or {}).get("pages") or []:
                have = pages.get(p["title"])
                for k in ("pageviews", "pageprops"):
                    if have is not None and p.get(k):
                        have.setdefault(k, {}).update(p[k])
        cont = r.get("continue")
        if not cont:
            break
    return out


TAXON_CLASSES = {"Q16521", "Q23038290", "Q502895", "Q55983715"}  # taxon, fossil taxon, common name, organisms with a common name
SUFFIXES = ("genus", "animal", "bird", "fish", "mammal", "reptile", "frog", "lizard", "snake", "dinosaur", "insect")


def parse_taxa(resp):
    """wbgetentities answer → the Q-ids that are living things: a taxon name (P225), or an instance of a taxon class."""
    out = set()
    for qid, ent in ((resp or {}).get("entities") or {}).items():
        c = ent.get("claims") or {}
        kinds = {(((x.get("mainsnak") or {}).get("datavalue") or {}).get("value") or {}).get("id") for x in c.get("P31") or []}
        if c.get("P225") or kinds & TAXON_CLASSES:
            out.add(qid)
    return out


BASIS = ("English Wikipedia page views of the last 60 days (MediaWiki API prop=pageviews) of the article each entry "
         "cites, redirects followed; number of Wikipedia language editions of its Wikidata item (sitelinks). Articles whose "
         "Wikidata item is not a taxon (Athena for the owl Athene) are not counted.")


def ask(titles):
    """Titles (at most 50) -> ({title: (final title, views, Q-id, editions)} of the taxa, titles of articles about something else)."""
    r = query_all(dict(action="query", format="json", formatversion=2, prop="pageviews|pageprops",
                       ppprop="wikibase_item", pvipdays=60, redirects=1, titles="|".join(titles)))
    got = parse_query(r, titles)
    qids = sorted({v[2] for v in got.values() if v[2]})
    e = fetch_json(WD, dict(action="wbgetentities", format="json", props="sitelinks|claims", ids="|".join(qids))) if qids else {}
    sl, taxa = parse_sitelinks(e), parse_taxa(e)
    if qids and not e:  # Wikidata did not answer: nothing can be judged, keep the views
        taxa = set(qids)
    return ({t: (*v, sl.get(v[2], 0)) for t, v in got.items() if v[2] in taxa}, {t for t, v in got.items() if v[2] not in taxa})


def fame_of(titles):
    """{genus: article title} -> {genus: {title, views60, qid, sitelinks}} for the articles that exist and are about a taxon."""
    res, names, other = {}, list(titles), []
    rec = lambda v: dict(title=v[0], views60=v[1], qid=v[2], sitelinks=v[3])
    for i in range(0, len(names), 50):
        chunk = names[i:i + 50]
        good, bad = ask(sorted({titles[n] for n in chunk}))
        res.update({n: rec(good[titles[n]]) for n in chunk if titles[n] in good})
        other += [n for n in chunk if titles[n] in bad]
        if i // 50 % 20 == 0:
            print(f"  {i + len(chunk)} done")
        time.sleep(0.2)
    for i in range(0, len(other), 4):  # the name belongs to something else: try "Name (genus)", "Name (bird)"...
        chunk = other[i:i + 4]
        good, _ = ask([f"{n} ({s})" for n in chunk for s in SUFFIXES])
        for n in chunk:
            hit = next((good[f"{n} ({s})"] for s in SUFFIXES if f"{n} ({s})" in good), None)
            if hit:
                res[n] = rec(hit)
        time.sleep(0.2)
    lost = [f"{n} → {titles[n]}" for n in other if n not in res]
    print(f"{len(other)} titles lead to articles that are not about a taxon; no other article for {len(lost)}: {', '.join(lost)}")
    return res


def main():
    import yaml
    titles = {}
    for p in sorted(ROOT.glob("entries/*/genera/*.yaml")):
        e = yaml.safe_load(p.read_text())
        titles[e["name"]] = article_of(e)
    print(f"{len(titles)} genera")
    res = fame_of(titles)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(dict(
        downloaded=date.today().isoformat(),
        basis=BASIS,
        genera=dict(sorted(res.items()))), ensure_ascii=False, indent=0))
    print(f"wrote {OUT.relative_to(ROOT)}: {len(res)} of {len(titles)} genera found")


if __name__ == "__main__":
    main()

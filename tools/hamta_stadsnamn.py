"""Hämtar namn på europeiska orter (minst 30 000 invånare) på appens språk från Wikidata (CC0).

Kör:  python3 -I hamta_stadsnamn.py ../data/wikidata/stader.json

Resultatet används av build_stations.py för att ge stationerna namn på alla appspråk
(t.ex. Wien: Vienna, Vienne, Viena, Bécs, Vídeň, Wiedeń, Beč, Βιέννη, Відень, ვენა, Վիեննա, فيينا).

Två steg, så att frågetjänsten (WDQS) bara får en lätt fråga:
1. SPARQL (QLever): id, land, befolkning och läge för alla orter med minst 30 000 invånare i länderna nedan.
2. SPARQL (QLever): namnen på appspråken.
"""
import json
import sys
import time
import urllib.parse
import urllib.request

UA = "tagresa-prototyp/0.1"
LANGS = ["sv", "en", "de", "fr", "es", "it", "pt", "nl", "da", "nb", "fi", "is", "et", "lv", "lt", "pl", "cs", "sk", "hu",
         "ro", "bg", "el", "hr", "sl", "sr", "bs", "mk", "sq", "tr", "uk", "ka", "hy", "mt", "ca", "ar"]
# ISO-kod -> Wikidata-objekt för länderna i stationsdatan
COUNTRIES = {"SE": "Q34", "NO": "Q20", "DK": "Q35", "FI": "Q33", "IS": "Q189", "EE": "Q191", "LV": "Q211", "LT": "Q37",
             "DE": "Q183", "AT": "Q40", "CH": "Q39", "LI": "Q347", "FR": "Q142", "BE": "Q31", "NL": "Q55", "LU": "Q32",
             "GB": "Q145", "IE": "Q27", "ES": "Q29", "PT": "Q45", "IT": "Q38", "SM": "Q238", "MC": "Q235", "PL": "Q36",
             "CZ": "Q213", "SK": "Q214", "HU": "Q28", "SI": "Q215", "HR": "Q224", "BA": "Q225", "RS": "Q403", "ME": "Q236",
             "MK": "Q221", "XK": "Q1246", "AL": "Q222", "GR": "Q41", "BG": "Q219", "RO": "Q218", "MD": "Q217", "UA": "Q212",
             "TR": "Q43", "GE": "Q230", "AM": "Q399", "AZ": "Q227", "BY": "Q184"}
# Steg 1 går mot QLever (Uni Freiburg), en öppen SPARQL-tjänst över samma Wikidata-data,
# eftersom WDQS i dec 2026 hade driftstörning och spärrade tunga frågor (1 fråga/min).
SPARQL = "https://qlever.cs.uni-freiburg.de/api/wikidata?"
QUERY = """PREFIX wd: <http://www.wikidata.org/entity/>
PREFIX wdt: <http://www.wikidata.org/prop/direct/>
SELECT ?city ?country (MAX(?p) AS ?pop) (SAMPLE(?coord) AS ?c) WHERE {
  VALUES ?country { %s }
  ?city wdt:P17 ?country; wdt:P1082 ?p; wdt:P625 ?coord.
  FILTER(?p >= 30000)
} GROUP BY ?city ?country"""
NAMES = """PREFIX wd: <http://www.wikidata.org/entity/>
PREFIX wdt: <http://www.wikidata.org/prop/direct/>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
SELECT DISTINCT ?city ?l WHERE {
  VALUES ?country { %s }
  ?city wdt:P17 ?country; wdt:P1082 ?p; wdt:P625 ?coord; rdfs:label ?l.
  FILTER(?p >= 30000)
  FILTER(LANG(?l) IN (%s))
}"""


def get(url, accept="application/json"):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": accept})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.load(r)
        except Exception as e:
            print("fel:", e, flush=True)
            wait = 70
            try:
                wait = max(wait, int(e.headers.get("Retry-After", 0)))  # HTTPError har headers
            except (AttributeError, TypeError, ValueError):
                pass
            time.sleep(wait)
    raise SystemExit("gav upp: " + url[:120])


def main(dst):
    q = QUERY % " ".join("wd:" + v for v in COUNTRIES.values())
    rows = get(SPARQL + urllib.parse.urlencode({"query": q}),
               "application/sparql-results+json")["results"]["bindings"]
    iso = {v: k for k, v in COUNTRIES.items()}
    cities = {}
    for b in rows:
        cid = b["city"]["value"].rsplit("/", 1)[1]
        try:
            lon, lat = b["c"]["value"][6:-1].split()[:2]
            pop = int(float(b["pop"]["value"]))
        except (ValueError, KeyError):
            continue
        cities[cid] = {"c": iso[b["country"]["value"].rsplit("/", 1)[1]], "pop": pop,
                       "lat": round(float(lat), 4), "lon": round(float(lon), 4), "n": {}}
    print(len(cities), "orter från QLever", flush=True)

    # Steg 2: namnen på appspråken, också från QLever (Wikidatas API spärrade anrop utan kontaktadress).
    # Svaret är tabbseparerat och läses rad för rad för att spara minne.
    q2 = NAMES % (" ".join("wd:" + v for v in COUNTRIES.values()), ", ".join('"%s"' % l for l in LANGS))
    req = urllib.request.Request(SPARQL + urllib.parse.urlencode({"query": q2}),
                                 headers={"User-Agent": UA, "Accept": "text/tab-separated-values"})
    n = 0
    with urllib.request.urlopen(req, timeout=600) as r:
        next(r)
        for raw in r:
            parts = raw.decode("utf-8").rstrip("\n").split("\t")
            if len(parts) < 2:
                continue
            cid = parts[0].strip("<>").rsplit("/", 1)[1]
            lit = parts[1]
            if cid not in cities or "@" not in lit:
                continue
            text, lang = lit.rsplit("@", 1)
            text = text[1:-1].replace('\\"', '"').replace("\\\\", "\\")
            cities[cid]["n"][lang] = text
            n += 1
    print(n, "namn hämtade", flush=True)
    with open(dst, "w", encoding="utf-8") as f:
        json.dump(cities, f, ensure_ascii=False, separators=(",", ":"))
    print(len(cities), "orter sparade")


if __name__ == "__main__":
    main(sys.argv[1])

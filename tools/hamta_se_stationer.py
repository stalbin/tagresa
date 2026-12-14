"""Hämtar svenska järnvägsstationer i bruk från Wikidata (CC0), eftersom Trainlines data bara har
de flesta stationer i Skåne och längs stambanorna söderut (Umeå, Luleå, Karlstad, Jönköping m.fl. saknas).

Kör:  python3 -I hamta_se_stationer.py ../data/se/stationer.json

Urval: objekt i Sverige med läge och svensk etikett som är järnvägsstationer (även centralstationer,
underjordiska stationer, Arlanda) eller stationsbyggnader med namn på "station", "centralstation" eller "resecentrum".
Bortvalda: tunnelbana, före detta stationer, museistationer, stationer utan persontrafik, slutdatum och annan
bruksstatus än "i bruk", "delvis i bruk" eller ingen alls.
"""
import json
import sys
import urllib.parse
import urllib.request

UA = "tagresa-prototyp/0.1"
SPARQL = "https://qlever.cs.uni-freiburg.de/api/wikidata?"
QUERY = """PREFIX wd: <http://www.wikidata.org/entity/>
PREFIX wdt: <http://www.wikidata.org/prop/direct/>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
SELECT ?s ?l (SAMPLE(?c) AS ?coord) (SAMPLE(?end) AS ?closed) WHERE {
  ?s wdt:P17 wd:Q34; wdt:P31 ?t; wdt:P625 ?c; rdfs:label ?l. FILTER(LANG(?l)="sv")
  { VALUES ?t { wd:Q55488 wd:Q18543139 wd:Q55491 wd:Q1335652 wd:Q1402443 wd:Q55485 wd:Q1147171 } }
  UNION { VALUES ?t { wd:Q1497375 wd:Q41176 } FILTER(REGEX(?l, "(centralstation|resecentrum|järnvägsstation| station)$")) }
  FILTER NOT EXISTS { VALUES ?bad { wd:Q928830 wd:Q11670533 wd:Q4663385 wd:Q28837381 wd:Q115485166 wd:Q168565 wd:Q55493 } ?s wdt:P31 ?bad }
  FILTER NOT EXISTS { ?s wdt:P5817 ?use. FILTER(?use NOT IN (wd:Q55654238, wd:Q109551035)) }
  FILTER(!REGEX(?l, "godsbangård|postterminal|campingplats|undre$|bangård$", "i"))
  OPTIONAL{?s wdt:P576 ?end} OPTIONAL{?s wdt:P3999 ?end}
} GROUP BY ?s ?l"""


def main(dst):
    url = SPARQL + urllib.parse.urlencode({"query": QUERY})
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/sparql-results+json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        rows = json.load(r)["results"]["bindings"]
    out = []
    for x in rows:
        if "closed" in x:
            continue
        lon, lat = x["coord"]["value"].removeprefix("POINT(").rstrip(")").split()
        out.append({"q": int(x["s"]["value"].rsplit("Q", 1)[1]), "n": x["l"]["value"], "la": round(float(lat), 5), "lo": round(float(lon), 5)})
    out.sort(key=lambda o: o["n"])
    with open(dst, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=0)
    print(len(out), "stationer")


if __name__ == "__main__":
    main(sys.argv[1])

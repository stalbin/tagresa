"""Bygger en kompakt stationslista för prototypen ur Trainlines stations.csv (ODbL).

Kör:  python3 -I build_stations.py <stations.csv> <ut.js>

Urval: sökbara (is_suggestable) stationer som inte är flygplatser och som inte
bara är busshållplatser. I Schweiz krävs UIC-kod, eftersom CFF även listar buss-
och spårvagnshållplatser. Samlingsstationer (is_city, t.ex. "Paris") tas med om
minst en tågstation pekar på dem.
"""
import csv
import io
import pathlib
import zipfile
import json
import re
import sys

BUS_NAME = re.compile(r"buss?terminal|busstasjon|bus station|busbahnhof|\bZOB\b|gare routi[eè]re|estaci[oó]n de autobuses|autostazione", re.I)

BUS = ["busbud", "flixbus", "distribusion"]
RAIL = ["sncf", "entur", "db", "cff", "obb", "trenitalia", "ntv", "renfe", "atoc", "benerail", "westbahn"]


NORDBALT = {"FI", "EE", "LV", "LT", "RO", "MD", "BG", "BA", "MK", "ME", "RS", "GR", "UA"}   # glesa länder i Trainlines data
SV_EXTRA = {"Helsinki": ["Helsingfors"], "Helsinki asema": ["Helsingfors C"], "Pasila asema": ["Böle"],
            "Tikkurila asema": ["Dickursby"], "Oulu asema": ["Uleåborg"], "Tallinn": ["Tallinn"], "Vilnius": ["Vilnius"],
            "Bucharest": ["Bukarest"], "București Nord": ["Bukarest Nord"], "Chisinau": ["Kisjinau", "Chișinău"],
            "Priština": ["Prishtina", "Priština"], "Peć": ["Peja", "Peć"], "Beograd": ["Belgrad"],
            "Belfast Central": ["Belfast Lanyon Place", "Belfast"], "Londonderry": ["Londonderry", "Derry"],
            "Kyiv-Passajirskii": ["Kyiv-Pasazjyrskyj", "Kyiv-Passajirskii"], "Odesa": ["Odessa", "Odesa"]}

# Trainlines läge ligger fel för vissa stationer; rätt läge från en dold post för samma station.
FORCE_KEEP = {"75085"}   # Londonderry (Nordirland): saknar UIC och har bara bussbolag i Trainlines data
COORD_FIX = {"28298": ("41.991175", "21.446014"),   # Skopje: 4 km norr om stationen, rätt läge från post 28718
             "35931": ("49.9897", "36.2066")}       # Kharkiv: stadsposten låg 5 km från Kharkiv-Pasazjyrskyj

ALIAS = {"Kyiv": ["Kiev"]}   # sökbara namn som läggs sist, inte som visningsnamn


# Turkiet: Trainline har bara Ankara, Istanbul och Izmir. Stationer med trafik tas från TCDD-flödet som Transitous
# använder (github.com/yasinkaraaslan/tcdd-gtfs, MIT-licens), sparat i ../data/tcdd/tcdd.zip.
TCDD_ZIP = pathlib.Path(__file__).resolve().parent.parent / "data" / "tcdd" / "tcdd.zip"


def tr_name(n):
    """'İSTANBUL(SÖĞÜTLÜÇEŞME)' -> 'İstanbul (Söğütlüçeşme)' med turkiska i/ı."""
    n = re.sub(r"\s*\(\s*", " (", n.strip()).replace(" )", ")")
    low = n.replace("İ", "i").replace("I", "ı").lower()
    def cap(w):
        for k, ch in enumerate(w):
            if ch.isalpha():
                up = "İ" if ch == "i" else ("I" if ch == "ı" else ch.upper())
                return w[:k] + up + w[k + 1:]
        return w
    return " ".join(cap(w) for w in low.split(" ")).replace(" Yht", " YHT")


def tcdd_stations(existing):
    if not TCDD_ZIP.exists():
        return []
    z = zipfile.ZipFile(TCDD_ZIP)
    rd = lambda f: list(csv.DictReader(io.TextIOWrapper(z.open(f), "utf-8-sig")))
    served = {r["stop_id"] for r in rd("stop_times.txt")}
    out = []
    for st in rd("stops.txt"):
        if st["stop_id"] not in served:
            continue
        la, lo = float(st["stop_lat"]), float(st["stop_lon"])
        if any(abs(la - a) < 0.01 and abs(lo - b) < 0.013 for a, b in existing):
            continue                       # finns redan (t.ex. Ankara i Trainlines data)
        name = tr_name(st["stop_name"])
        out.append([900000 + int(st["stop_id"]), [name], "TR", 0, 0, 0, 1, 0, 0, round(la, 4), round(lo, 4), 0, 0, 0, 0, 0])
    return out


# Kaukasus: Trainline har inga stationer i Georgien, Armenien eller Azerbajdzjan. De tas från flödena som Transitous
# använder: Georgian Railway (georailway.com, även tågen till Baku och Jerevan) och South Caucasus Railway
# (jbb.ghsq.de/gtfs/am-railway, ODbL). Sparade i ../data/ge/ och ../data/am/.
DATA = pathlib.Path(__file__).resolve().parent.parent / "data"
KAUKASUS = [(DATA / "ge" / "georgian-railway.zip", "GE"), (DATA / "am" / "am-railway.zip", "AM")]
LAND_UNDANTAG = {"aghstafa": "AZ", "baku": "AZ", "bilajari": "AZ", "boyukkasik": "AZ", "ganja": "AZ", "yevlakh": "AZ",
                 "armavir": "AM", "ayrum": "AM", "gyumri": "AM", "vanadzor": "AM", "yerevan": "AM"}
AM_I_GEORGIEN = {"batumi", "chakvi", "khashuri", "kobuleti", "makhinjauri", "marabda", "moliti", "samtredia",
                 "sadakhlo", "tbilisi", "ureki", "zestafoni"}
KAUK_NAMN = {"tbilisicentralstation": ["Tbilisi", "Tbilisi Central Station"], "batumicentral": ["Batumi", "Batumi-Central"],
             "kutaisi1": ["Kutaisi", "Kutaisi-1"], "yerevan": ["Jerevan", "Yerevan"], "gyumri": ["Gjumri", "Gyumri"],
             "ganja": ["Ganja", "Gəncə"], "ejmiatsin": ["Etjmiadzin", "Ejmiatsin"], "baku": ["Baku"]}
KAUK_HUVUD = {"tbilisicentralstation", "batumicentral", "kutaisi1", "zugdidi", "yerevan", "gyumri", "baku", "vanadzor"}


def kaukasus_stations():
    out, seen = [], []
    for path, land in KAUKASUS:
        if not path.exists():
            continue
        z = zipfile.ZipFile(path)
        rd = lambda f: list(csv.DictReader(io.TextIOWrapper(z.open(f), "utf-8-sig")))
        served = {r["stop_id"] for r in rd("stop_times.txt")}
        for st in sorted(rd("stops.txt"), key=lambda r: r["stop_id"] not in KAUK_HUVUD):
            sid, name = st["stop_id"], st["stop_name"].strip()
            c = LAND_UNDANTAG.get(sid, land) if land == "GE" else ("GE" if sid in AM_I_GEORGIEN else "AM")
            if sid not in served or (land == "GE" and c == "AM") or re.search(r"cargo|marshalling|\bkm\b", name, re.I):
                continue                   # Armenien tas ur det armeniska flödet; godsbangårdar och kilometerplattformar hoppas över
            la, lo = float(st["stop_lat"]), float(st["stop_lon"])
            if any(abs(la - a) < 0.01 and abs(lo - b) < 0.013 for a, b in seen):
                continue                   # samma station i båda flödena
            seen.append((la, lo))
            names = KAUK_NAMN.get(sid, [re.sub(r"^sp ", "", name)])
            if sid.startswith("sp_") and any(o[1][0] == names[0] and o[2] == c for o in out):
                continue                   # hållplats ("sp") nära stationen med samma namn, t.ex. Ararat
            out.append([950000 + len(out), names, c, 0, 0, 1 if sid in KAUK_HUVUD else 0, 1, 0, 0, round(la, 4), round(lo, 4), 0, 0, len(names) - 1, 0, 0])   # lokalt namn = sista formen (Yerevan)
    return out


# Stationsnamn på fler språk. Trainline har spanska, franska, italienska, nederländska, tjeckiska, ungerska, polska,
# portugisiska och turkiska namn (utöver sv/en/nb/da/de). Övriga appspråk får städernas namn från Wikidata (CC0),
# hämtade med hamta_stadsnamn.py: stadens namn läggs till stationer inom 15 km vars namn är ett av stadens namn.
TL_LANGS = ("es", "fr", "it", "nl", "cs", "hu", "pl", "pt", "tr")
WD_JSON = pathlib.Path(__file__).resolve().parent.parent / "data" / "wikidata" / "stader.json"


# Sverige: Trainline saknar de flesta stationer norr om Skåne (Umeå, Luleå, Karlstad, Jönköping m.fl.).
# De tas från Wikidata (CC0, tools/hamta_se_stationer.py), sparade i ../data/se/stationer.json.
SE_JSON = DATA / "se" / "stationer.json"
SE_KEEP_S = ("ås", "fors", "näs", "ss", "us", "is", "os", "ös", "ys", "äs", "es", "ums")   # namn som slutar på s utan genitiv


def se_name(label):
    """'Karlstads centralstation' -> ('Karlstad Central', 'Karlstad'); 'Kiruna station' -> ('Kiruna station', 'Kiruna')."""
    m = re.match(r"^(.*?)\s+(centralstation|resecentrum|järnvägsstation|station|hållplats)$", label, re.I)
    if not m:
        return label, label
    stem, kind = m.group(1), m.group(2).lower()
    w = stem.split(" ")
    if len(w) > 1 and w[1].lower() in ("östra", "västra", "norra", "södra", "nedre", "övre", "central", "c"):
        k = 0                              # Sundsvalls västra -> Sundsvall västra
    else:
        k = len(w) - 1
    if w[k].endswith("s") and not w[k].lower().endswith(SE_KEEP_S):
        w[k] = w[k][:-1]                   # genitiv: Jönköpings -> Jönköping
    stem = " ".join(w)
    stem = stem[0].upper() + stem[1:]
    suffix = {"centralstation": "Central", "resecentrum": "resecentrum", "hållplats": "station"}.get(kind, "station")
    return f"{stem} {suffix}", stem


def se_stations(existing):
    if not SE_JSON.exists():
        return []
    out = []
    for st in json.load(open(SE_JSON, encoding="utf-8")):
        la, lo = st["la"], st["lo"]
        if any(abs(la - a) < 0.006 and abs(lo - b) < 0.012 for a, b in existing):
            continue                       # finns redan i Trainlines data
        name, town = se_name(st["n"])
        if any(o[1][0] == name and abs(o[9] - la) < 0.02 for o in out):
            continue                       # samma station två gånger i Wikidata (t.ex. Stockholm Odenplan)
        names = [name] + [v for v in (st["n"], town) if v != name]
        main = 1 if re.search(r"central|resecentrum", st["n"], re.I) else 0
        out.append([1000000000 + st["q"], names, "SE", 0, 0, main, 1, 0, 0, round(la, 4), round(lo, 4), 0, 0, 0, 0, 0])
    return out


def _norm(s):
    import unicodedata
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    s = s.replace("ø", "o").replace("æ", "ae").replace("ß", "ss")
    return re.sub(r"\s+", " ", re.sub(r"[’'`.,()\-/]", " ", s)).strip()


# landets språk (appens språkkoder) för att känna igen orten i Wikidata
COUNTRY_LANGS = {"SE": ("sv",), "NO": ("nb",), "DK": ("da",), "FI": ("fi", "sv"), "IS": ("is",), "EE": ("et",),
                 "LV": ("lv",), "LT": ("lt",), "DE": ("de",), "AT": ("de",), "CH": ("de", "fr", "it"), "LI": ("de",),
                 "FR": ("fr",), "BE": ("fr", "nl"), "NL": ("nl",), "LU": ("fr", "de"), "GB": (), "IE": (),
                 "ES": ("es", "ca"), "PT": ("pt",), "IT": ("it", "de"), "SM": ("it",), "MC": ("fr",), "PL": ("pl",),
                 "CZ": ("cs",), "SK": ("sk",), "HU": ("hu",), "SI": ("sl",), "HR": ("hr",), "BA": ("bs", "hr"),
                 "RS": ("sr", "hr", "bs"), "ME": ("sr", "hr", "bs"), "MK": ("mk",), "XK": ("sq",), "AL": ("sq",), "GR": ("el",),
                 "BG": ("bg",), "RO": ("ro",), "MD": ("ro",), "UA": ("uk",), "TR": ("tr",), "GE": ("ka",),
                 "AM": ("hy",), "AZ": (), "BY": ()}


TRANSLIT = {"GR", "BG", "MK", "RS", "ME", "UA", "GE", "AM", "AZ", "BY"}
REGION = re.compile(r"\b(City of|Metropolitan|Province|Municipality|District|County|Oblast|Region|Raion|Prefecture|"
                    r"Department|Canton|Urban|Commune of|Borough)\b", re.I)


def wikidata_names(compact):
    if not WD_JSON.exists():
        print("ingen", WD_JSON, "- hoppar över Wikidata-namn")
        return
    import math
    cities = json.load(open(WD_JSON, encoding="utf-8"))
    grid = {}
    for k, d in enumerate(compact):
        if d[9] is not None:
            grid.setdefault((int(d[9] * 5), int(d[10] * 5)), []).append(k)
    hit_st, hit_c, added = set(), 0, 0
    cities_norm = set()
    done = set()   # en stationspost får namn från den största orten som matchar
    for c in sorted(cities.values(), key=lambda c: -c["pop"]):
        if REGION.search(c["n"].get("en", "")):
            continue    # län, storstadsregioner, kommuner osv.
        labels = {l: v for l, v in c["n"].items() if l != "sv" and v and not re.search(r"\(|,| Q\d", v)}
        # orten måste heta som stationen på landets språk eller engelska (annars vinner län och regioner)
        own = {_norm(c["n"][l]) for l in COUNTRY_LANGS.get(c["c"], ()) + ("en",) if c["n"].get(l)}
        own.discard("")
        gy, gx = int(c["lat"] * 5), int(c["lon"] * 5)
        found = False
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                for k in grid.get((gy + dy, gx + dx), []):
                    d = compact[k]
                    if d[2] != c["c"]:
                        continue
                    dist = math.hypot((d[9] - c["lat"]) * 111, (d[10] - c["lon"]) * 111 * math.cos(math.radians(c["lat"])))
                    if dist > 15:
                        continue
                    local_raw = d[1][d[13] or 0]
                    local = _norm(local_raw)
                    # hela namnet ("Milano") eller ortsnamn + tillägg ("Wien Hbf" -> "Wiedeń Hbf")
                    suffix = None
                    matched = local
                    if local in own:
                        suffix = ""
                    elif c["c"] in TRANSLIT and any(_norm(a) in own for a in d[1]) and not any(
                            _norm(a) in cities_norm for a in d[1][:1]):
                        suffix = ""     # "Athina" = "Athens": lokala namnet är omskrivet till latin
                    else:
                        words = re.findall(r"[^\s-]+[\s-]*", local_raw)   # "Bruxelles-Midi" -> "Bruxelles-", "Midi"
                        for j in range(len(words) - 1, 0, -1):
                            if _norm("".join(words[:j])) in own:
                                matched = _norm("".join(words[:j]))
                                rest = re.sub(r"^\([^)]*\)\s*", "", "".join(words[j:]).strip())  # "(Main) Hbf" -> "Hbf"
                                suffix = " " + rest if rest else None
                                break
                    if suffix is None:
                        continue
                    found = True
                    if k in done:
                        continue
                    done.add(k)
                    hit_st.add(k)
                    while len(d) < 17:
                        d.append(0)
                    if not d[16]:
                        d[16] = {}
                    for l, v in labels.items():
                        if l in COUNTRY_LANGS.get(c["c"], ()) and c["c"] not in TRANSLIT:
                            continue    # på landets eget språk gäller stationens officiella namn
                        if _norm(v) == matched:
                            d[16].pop(l, None)    # samma som lokala namnet: visa det lokala
                            continue
                        # Wikidata går före Trainline (Trainline har enstaka fel, t.ex. polska "Firence");
                        # Trainlines namn ligger kvar som sökbart alias
                        v = v + suffix
                        if v not in d[1]:
                            d[1].append(v)
                            added += 1
                        d[16][l] = d[1].index(v)
                    if not d[16]:
                        d[16] = 0
        hit_c += found
    print("Wikidata:", hit_c, "av", len(cities), "städer kopplade till", len(hit_st), "stationer,", added, "nya namn")


def main(src, dst):
    rows = {}
    with open(src, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter=";"):
            rows[r["id"]] = r

    def rail_score(r):
        return sum(1 for c in RAIL if r.get(f"{c}_is_enabled") == "t")

    keep = {}
    for i, r in rows.items():
        if i in FORCE_KEEP:
            keep[i] = r
            continue
        if r["is_airport"] == "t":
            continue
        if r["country"] == "AD":
            continue                      # Andorra har ingen järnväg; Andorra la Vella och Pas de la Case är SNCF-busshållplatser
        nordbalt = r["country"] in NORDBALT
        if r["is_suggestable"] != "t":
            # Trainline markerar de flesta finska tågstationer (t.ex. Helsinki asema) som ej sökbara; ta med dem som har UIC
            if not (nordbalt and r["uic"]):
                continue
        score = rail_score(r)
        bus = any(r.get(f"{c}_is_enabled") == "t" for c in BUS)
        if nordbalt and r["is_city"] == "t":
            keep[i] = r                   # Tallinn, Tartu, Kaunas, Helsingfors finns bara som stadsposter; Transitous hittar stationen via läget
            continue
        if r["country"] == "CH" and not r["uic"]:
            continue                      # CFF listar även buss- och spårvagnshållplatser
        if not r["uic"] and score == 0 and bus and not nordbalt:   # Sofia saknar UIC och har bara bussbolag i Trainlines data
            continue                      # bara buss
        if BUS_NAME.search(r["name"]):
            continue                      # t.ex. norska bussterminaler som Entur listar
        keep[i] = r

    # Norge: Trainline markerar UIC-posterna som ej sökbara och har i stället Enturs poster ("Hamar stasjon").
    # Ofotbanen (Narvik, Katterat, Bjørnfjell) saknar Entur-post; ta med UIC-poster som inte har någon station i närheten.
    no_xy = [(float(r["latitude"]), float(r["longitude"])) for r in keep.values() if r["country"] == "NO" and r["latitude"]]
    for i, r in rows.items():
        if r["country"] == "NO" and r["is_suggestable"] != "t" and r["uic"] and r["is_airport"] != "t" and r["latitude"] and i not in keep:
            la, lo = float(r["latitude"]), float(r["longitude"])
            if not any(abs(la - a) < 0.012 and abs(lo - b) < 0.03 for a, b in no_xy):
                keep[i] = r
                no_xy.append((la, lo))

    # samlingsstationer som har minst en tågstation under sig
    parents = {r["parent_station_id"] for r in keep.values() if r["parent_station_id"]}
    for p in parents:
        r = rows.get(p)
        if r and r["is_suggestable"] == "t":
            keep[p] = r

    out = []
    for i, r in keep.items():
        if i in COORD_FIX:
            r = {**r, "latitude": COORD_FIX[i][0], "longitude": COORD_FIX[i][1]}
        names = []
        for key in ("info:sv", "name", "info:en", "info:nb", "info:da", "info:de") + tuple("info:" + l for l in TL_LANGS):
            v = (r.get(key) or "").strip()
            if v and v not in names:
                names.append(v)
        for v in SV_EXTRA.get(r["name"].strip(), []):
            if v not in names:
                names.insert(0, v)            # svenska namn som saknas i Trainlines data
        for v in ALIAS.get(r["name"].strip(), []):
            if v not in names:
                names.append(v)
        local = r["name"].strip()
        lang_idx = {}                        # appspråk -> index i names, bara där namnet skiljer sig från det lokala
        for l in ("en", "nb", "da", "de") + TL_LANGS:
            v = (r.get("info:" + l) or "").strip()
            if v and v != local and v in names:
                lang_idx[l] = names.index(v)
        out.append({
            "i": int(i),
            "n": names,                      # n[0] = visningsnamn (svenska om det finns)
            "c": r["country"],
            "p": int(r["parent_station_id"]) if r["parent_station_id"] in keep else 0,
            "t": 1 if r["is_city"] == "t" else 0,
            "m": 1 if r["is_main_station"] == "t" else 0,
            "s": rail_score(r),
            "h": 1 if r["country_hint"] == "t" else 0,
            "la": round(float(r["latitude"]), 4) if r["latitude"] else None,
            "lo": round(float(r["longitude"]), 4) if r["longitude"] else None,
            "u": int(r["uic"]) if r["uic"].isdigit() else 0,
            "l": names.index(r["name"].strip()) if r["name"].strip() in names else 0,   # index för det lokala namnet
            "f": (r.get("info:fr") or "").strip() if r["is_city"] == "t" and (r.get("info:fr") or "").strip() not in ("", r["name"].strip()) else 0,  # franskt stadsnamn (SNCF)
            "e": int(r["db_id"]) if (r.get("db_id") or "").isdigit() else 0,   # DB:s EVA-nummer, skiljer sig ibland från UIC
            "a": (r.get("atoc_id") or "").strip() if r["country"] == "GB" and len((r.get("atoc_id") or "").strip()) == 3 else 0,   # brittisk CRS-kod (National Rail)
            "x": lang_idx,
        })

    # antal tågstationer under varje samlingsstation, används för rangordning
    kids = {}
    for o in out:
        if o["p"]:
            kids[o["p"]] = kids.get(o["p"], 0) + 1
    for o in out:
        o["k"] = kids.get(o["i"], 0)

    # kompakt array-format: [id, namn[], land, förälder, stad, huvud, poäng, landshint, barn, lat, lon, uic, eva, lokalt namn-index,
    #                       franskt stadsnamn, CRS, {appspråk: namn-index}]
    compact = [[o["i"], o["n"], o["c"], o["p"], o["t"], o["m"], o["s"], o["h"], o["k"], o["la"], o["lo"], o["u"], o["e"], o["l"], o["f"], o["a"], o["x"]] for o in out]
    compact += tcdd_stations([(o["la"], o["lo"]) for o in out if o["c"] == "TR" and o["la"] is not None])
    se = se_stations([(o["la"], o["lo"]) for o in out if o["c"] == "SE" and o["la"] is not None])
    compact += se
    print(len(se), "svenska stationer ur Wikidata")
    kauk = kaukasus_stations()
    compact += kauk
    wikidata_names(compact)
    for d in compact:                         # tomt språkindex utelämnas för att hålla filen liten
        if len(d) > 16 and not d[16]:
            del d[16:]
    print(len(kauk), "stationer i Kaukasus;", {c: sum(1 for k in kauk if k[2] == c) for c in ("GE", "AM", "AZ")})
    with open(dst, "w", encoding="utf-8") as f:
        f.write("// Genererad ur trainline-eu/stations (ODbL), se ../data/raw/LICENCE.txt; turkiska stationer ur tcdd-gtfs (MIT); Georgien, Armenien och Azerbajdzjan ur Georgian Railways och South Caucasus Railways GTFS (am-railway: ODbL); svenska stationer utanför Trainlines data ur Wikidata (CC0)\n")
        f.write("const STATION_DATA=")
        json.dump(compact, f, ensure_ascii=False, separators=(",", ":"))
        f.write(";\n")
    countries = {}
    for o in out:
        countries[o["c"]] = countries.get(o["c"], 0) + 1
    print(len(out), "stationer;", sorted(countries.items(), key=lambda x: -x[1])[:25])


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

"""Veckokontroll av luckor i Transitous som vi väntar på.

1. Vivi (Lettland): står mdb-3385 i feeds/lv.json på GitHub, och hittar Transitous Vivi-tåg Riga -> Jelgava?
2. HŽ (Kroatien): hittar Transitous HŽ-tåg Zagreb -> Split? (HŽ:s nya tidtabell kom 13 dec 2026
   och ska komma in via GitLab-generatorn vekejsn/gtfs-generators automatiskt.)

Sökningarna görs en vecka fram. Kör:  python3 -I kolla_vivi.py
Resultatet skrivs till ~/tagresa/vivi-status.txt och ~/tagresa/hz-status.txt. Första gången en
kontroll blir klar visas en skrivbordsnotis.
"""
import datetime
import json
import pathlib
import subprocess
import urllib.parse
import urllib.request

UA = "tagresa-prototyp/0.1"                 # ingen personlig kontaktuppgift
LV_JSON = "https://raw.githubusercontent.com/public-transport/transitous/main/feeds/lv.json"
PLAN = "https://api.transitous.org/api/v5/plan"
HOME = pathlib.Path.home() / "tagresa"


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8")


def bolag_pa_strackan(fran, till):
    """Bolagsnamn för alla tågdelar Transitous föreslår en vecka fram."""
    dag = (datetime.date.today() + datetime.timedelta(days=7)).isoformat()
    q = urllib.parse.urlencode({"fromPlace": fran, "toPlace": till, "time": dag + "T04:00:00Z",
                                "transitModes": "RAIL", "numItineraries": "10"})
    j = json.loads(get(f"{PLAN}?{q}"))
    return dag, [l.get("agencyName", "") for it in j.get("itineraries", []) for l in it.get("legs", [])
                 if l.get("mode") != "WALK"]


def spara(fil, rader, klart, rubrik, text):
    tidigare_klart = fil.exists() and "KLART" in fil.read_text(encoding="utf-8")
    fil.write_text("\n".join(rader) + "\n", encoding="utf-8")
    print("\n".join(rader) + "\n")
    if klart and not tidigare_klart:
        subprocess.run(["notify-send", rubrik, text], check=False)


def kolla_vivi(now):
    rader = [f"Kontroll {now}"]
    try:
        i_listan = "mdb-3385" in get(LV_JSON)
        rader.append(f"Steg 2, Vivis flöde i feeds/lv.json: {'JA' if i_listan else 'nej'}")
    except Exception as e:                  # nätverksfel ska inte stoppa steg 3
        i_listan = None
        rader.append(f"Steg 2: kunde inte hämta lv.json ({e})")
    try:
        dag, bolag = bolag_pa_strackan("56.9467,24.1203", "56.6407,23.7320")   # Riga -> Jelgava
        vivi = sum(1 for b in bolag if b.strip().lower() == "vivi")
        rader.append(f"Steg 3, Riga–Jelgava {dag}: {vivi} Vivi-tåg av {len(bolag)} tåg "
                     f"(bolag: {', '.join(sorted(set(bolag))) or 'inga'})")
    except Exception as e:
        vivi = None
        rader.append(f"Steg 3: kunde inte fråga Transitous ({e})")
    klart = bool(i_listan) and bool(vivi)
    rader.append("KLART: Vivis tåg finns i Transitous." if klart else "Inte klart än.")
    spara(HOME / "vivi-status.txt", rader, klart, "Tågresa: Vivi finns i Transitous",
          "Vivis lettiska tåg syns nu i sökningen. Se ~/tagresa/vivi-status.txt")


def kolla_hz(now):
    rader = [f"Kontroll {now}"]
    try:
        # Zagreb Glavni kolodvor -> Split; stationsid kan ändras vid import, så sök på läge
        dag, bolag = bolag_pa_strackan("45.8045,15.9785", "43.5045,16.4415")
        hz = sum(1 for b in bolag if "putnički prijevoz" in b.lower() or b.strip().upper().startswith("HŽ"))
        rader.append(f"Zagreb–Split {dag}: {hz} HŽ-tåg av {len(bolag)} tåg "
                     f"(bolag: {', '.join(sorted(set(bolag))) or 'inga'})")
    except Exception as e:
        hz = None
        rader.append(f"Kunde inte fråga Transitous ({e})")
    klart = bool(hz)
    rader.append("KLART: HŽ:s inrikes tåg finns i Transitous." if klart else "Inte klart än.")
    spara(HOME / "hz-status.txt", rader, klart, "Tågresa: Kroatiens tåg finns i Transitous",
          "HŽ:s inrikes tåg syns nu i sökningen. Se ~/tagresa/hz-status.txt")


def main():
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    kolla_vivi(now)
    kolla_hz(now)


if __name__ == "__main__":
    main()

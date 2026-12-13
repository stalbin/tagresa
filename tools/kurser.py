"""Hämtar växelkurser (enheter per 1 euro) och skriver in dem i prototypens index.html.

Kör före bundle.py:  python3 -I kurser.py ../prototyp/index.html

- ECB:s referenskurser för de valutor ECB har (SEK, NOK, DKK, GBP, CHF, PLN, CZK, HUF, RON, TRY m.fl.).
- Bosnisk mark (BAM): fast kurs enligt lag, 1 EUR = 1,95583 BAM.
- Övriga valutor i länder appen täcker: respektive centralbanks officiella kurs mot euro.
  Nordmakedoniens centralbank (nbrm.mk) visade Cloudflares robotkontroll och används inte; MKD får ingen kurs.
Blocket mellan // ECB-KURSER-START och // ECB-KURSER-SLUT skrivs över. En källa som inte svarar hoppas över
(valutan saknar då kurs i appen). Appen använder bara kurser som är högst 3 dagar gamla.
"""
import datetime
import json
import re
import sys
import urllib.request

UA = "tagresa-prototyp/0.1"


def get(url, data=None, headers=None):
    req = urllib.request.Request(url, data=data, headers={"User-Agent": UA, **(headers or {})})
    return urllib.request.urlopen(req, timeout=60).read().decode("utf-8")


def dmy(s):
    return datetime.datetime.strptime(s, "%d.%m.%Y").date().isoformat()


def ecb():
    xml = get("https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml")
    date = re.search(r"time='(\d{4}-\d{2}-\d{2})'", xml).group(1)
    rates = {c: float(r) for c, r in re.findall(r"currency='([A-Z]{3})' rate='([\d.]+)'", xml)}
    if len(rates) < 20:
        sys.exit("ECB-filen såg konstig ut; inget ändrat")
    return date, rates


def uah():   # Nationalbanken i Ukraina
    j = json.loads(get("https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?valcode=EUR&json"))[0]
    return j["rate"], dmy(j["exchangedate"]), "Nationalbanken i Ukraina (NBU)"


def gel():   # Georgiens nationalbank
    c = json.loads(get("https://nbg.gov.ge/gw/api/ct/monetarypolicy/currencies/en/json/?currencies=EUR"))[0]["currencies"][0]
    return c["rate"] / c["quantity"], c["validFromDate"][:10], "Georgiens nationalbank (NBG)"


def amd():   # Armeniens centralbank, SOAP-tjänst
    body = ('<?xml version="1.0" encoding="utf-8"?><soap:Envelope xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/">'
            '<soap:Body><ExchangeRatesLatest xmlns="http://www.cba.am/" /></soap:Body></soap:Envelope>').encode()
    s = get("https://api.cba.am/exchangerates.asmx", body,
            {"Content-Type": "text/xml; charset=utf-8", "SOAPAction": '"http://www.cba.am/ExchangeRatesLatest"'})
    amount, rate = re.search(r"<ISO>EUR</ISO>.*?<Amount>([^<]+)</Amount>.*?<Rate>([^<]+)</Rate>", s, re.S).groups()
    return float(rate) / float(amount), re.search(r"<CurrentDate>(\d{4}-\d{2}-\d{2})", s).group(1), "Armeniens centralbank (CBA)"


def mdl():   # Moldaviens nationalbank
    d = datetime.date.today().strftime("%d.%m.%Y")
    s = get(f"https://www.bnm.md/en/official_exchange_rates?get_xml=1&date={d}")
    nominal, value = re.search(r"<CharCode>EUR</CharCode>\s*<Nominal>([^<]+)</Nominal>.*?<Value>([^<]+)</Value>", s, re.S).groups()
    return float(value) / float(nominal), dmy(re.search(r'ValCurs Date="([^"]+)"', s).group(1)), "Moldaviens nationalbank (BNM)"


def azn():   # Azerbajdzjans centralbank (publicerar kurslistan per datum; senaste vardag bakåt)
    for back in range(0, 6):
        d = (datetime.date.today() - datetime.timedelta(days=back)).strftime("%d.%m.%Y")
        try:
            s = get(f"https://www.cbar.az/currencies/{d}.xml")
        except Exception:
            continue
        m = re.search(r'<Valute Code="EUR">.*?<Nominal>([\d.]+)[^<]*</Nominal>.*?<Value>([^<]+)</Value>', s, re.S)
        if m:
            return float(m.group(2)) / float(m.group(1)), dmy(re.search(r'Date="([^"]+)"', s).group(1)), "Azerbajdzjans centralbank (CBAR)"
    raise RuntimeError("ingen kurslista")


def rsd():   # Serbiens nationalbank, mittkurs, via kurs.resenje.org som återger NBS kurslista
    j = json.loads(get("https://kurs.resenje.org/api/v1/currencies/eur/rates/today"))
    return j["exchange_middle"] / j["parity"], j["date_from"], "Serbiens nationalbank (NBS), via kurs.resenje.org"


def all_():  # Albaniens centralbank, tabellen "Lek per Foreign Currency Unit"
    s = get("https://www.bankofalbania.org/Markets/Official_exchange_rate/")
    t = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "|", s))
    i = t.index("Lek per Foreign Currency Unit")
    rate = re.search(r"\|EUR\|[ |]*([\d.]+)\|", t[i:]).group(1)
    return float(rate), dmy(re.search(r"(\d{2}\.\d{2}\.\d{4})", t).group(1)), "Albaniens centralbank (BoA)"


SOURCES = {"UAH": uah, "GEL": gel, "AMD": amd, "MDL": mdl, "AZN": azn, "RSD": rsd, "ALL": all_}


def main(path):
    date, rates = ecb()
    extra = {"BAM": {"rate": 1.95583, "date": "fast", "src": "fast kurs mot euro (Bosnien och Hercegovinas centralbank)"}}
    for cur, fn in SOURCES.items():
        try:
            r, d, src = fn()
            extra[cur] = {"rate": round(r, 6), "date": d, "src": src}
            print(f"{cur}: {r:.4f} per EUR, {d}, {src}")
        except Exception as e:
            print(f"{cur}: ingen kurs ({e})")
    html = open(path, encoding="utf-8").read()
    block = ("// ECB-KURSER-START (skrivs av tools/kurser.py; ändra inte för hand)\n"
             f"const ECB = {{date:\"{date}\", rates:{json.dumps(rates, separators=(',', ':'))}}};\n"
             f"const CB_RATES = {json.dumps(extra, ensure_ascii=False, separators=(',', ':'))};\n"
             "// ECB-KURSER-SLUT")
    new, n = re.subn(r"// ECB-KURSER-START.*?// ECB-KURSER-SLUT", lambda m: block, html, flags=re.S)
    if n != 1:
        sys.exit("hittade inte kursblocket i " + path)
    open(path, "w", encoding="utf-8").write(new)
    print("ECB-kurser", date, len(rates), "valutor; centralbanker:", ", ".join(extra))


if __name__ == "__main__":
    main(sys.argv[1])

# Tågresa

Prototyp till en gratis app för långa tågresor genom Europa. Appen hittar tågen mellan två stationer med öppna tidtabeller från [Transitous](https://transitous.org) och länkar till varje tågbolags egen sida för biljetten. Användaren skriver in priserna och appen räknar ihop resan i vald valuta och jämför med ett Interrailpass.

Appen säljer inga biljetter, tar ingen provision och samlar inte in några uppgifter om användaren. Se [integritetspolicyn](https://claraverba.com/tagresa/integritet/integritetspolicy.html).

## Innehåll

- `android/` – Android-skal som visar prototypen i en WebView (byggs av GitHub Actions, se nedan).
- `prototyp/` – appen som en webbsida: `index.html`, `stations.js` (genererad) och språkfiler i `lang/` (35 språk, svenska är källspråk).
- `tools/` – byggverktyg: stationsdata, ortnamn från Wikidata, växelkurser, språkkontroll och paketering till en fil.
- `data/` – källdata, checkas inte in (se `data/README.md`).
- `design-saljarval.md` – designunderlag: säljare, biljettlänkar, språk och öppna frågor.
- `infotext.md`, `valkomsttext.md` – appens svenska källtexter för välkomstrutan och infofliken.
- `integritetspolicy.html` – integritetspolicyn som ligger på claraverba.com.
- `transitous.md`, `motis-egen-server.md`, `bergen-madrid-prov.md` – utredningar.

## Bygga

```bash
cd tools
python3 -I build_stations.py ../data/raw/stations.csv ../prototyp/stations.js
python3 -I kurser.py ../prototyp/index.html
node kolla_sprak.js ../prototyp/lang
cd ../prototyp
python3 -I ../tools/bundle.py index.html stations.js dist/tagresa-prototyp.html
```

Prototypen kan också köras direkt med en lokal webbserver i `prototyp/`.

## Översättningar

Översättningarna är gjorda med AI och har inte granskats av modersmålstalare. Rättelser tas gärna emot på kontakt@claraverba.com.

## Licens

Koden: [GNU Affero General Public License v3.0](LICENSE). Stationsdatan i `prototyp/stations.js` bygger på Trainlines öppna stationsdata och omfattas av ODbL 1.0. Ortnamn från Wikidata är CC0.

© 2026, se [www.claraverba.com](https://www.claraverba.com).

## Testa på Android

Arbetsflödet **Android-test** (`.github/workflows/android-test.yml`) bygger en APK i GitHub Actions vid varje ändring i `prototyp/` eller `android/`, eller när det startas för hand. Ladda ner `tagresa-test.apk` från förhandsversionen "Test (senaste)" under Releases på telefonen och installera den (tillåt installation från okänd källa). Appen heter "Tågresa test" och kan ligga bredvid en framtida butiksversion.

Arbetsflödet **Kontroll** kör språkkontrollen och kontrollerar Python-verktygen vid varje push.

# Designunderlag: val av biljettlänk (säljarval)

*Version 0.7 – 13 december 2026 (valuta, Interrail, resenärer, klass, stationssökning, fas 1 utan intäkter). Gäller tågreseappen (arbetsnamn saknas).*

## 1. Problemet

Appen planerar långa resor genom flera länder och delar upp dem i **biljettdelar**, alltså de sträckor som måste köpas var för sig. Samma del kan ofta köpas hos flera **säljare**:
- **Omio** (affiliate, provision per vidarekoppling, har sök-API)
- **Trainline** (affiliate via Partnerize, provision per köp, inget sök-API)
- **Operatören själv** (till exempel vy.no, sj.se, bahn.de, sncf-connect.com, renfe.com, europeansleeper.eu), utan provision

Appen ska för varje biljettdel välja en **rekommenderad länk** och visa **alternativ**. Valet ska vara begripligt för användaren och redovisas öppet.

## 2. Principer, i prioritetsordning

1. **Den som kan sälja:** bara säljare som faktiskt kan sälja delen kommer i fråga.
2. **Färre kassor:** en säljare som täcker flera delsträckor i följd går före en som är något billigare.
3. **Pris, om det är känt:** totalpris inklusive bokningsavgift.
4. **Användarens preferens:** föredragen säljare och vad användaren brukar välja.
5. **Intäkt och konvertering:** används bara när allt ovan är lika.
6. **Öppenhet:** användaren ser alltid alternativen och appen påstår aldrig att något är billigast utan att ha jämfört.
7. **Bara faktiska priser:** appen visar bara priser som kommer från en säljare eller en publicerad prislista. Den räknar aldrig upp ett pris med en faktor för klass, ålder eller annat. Ett okänt pris visas som okänt.

## 3. Säljartabellen

Tabellen beskriver vem som kan sälja vad. Den lagras som data, i JSON i appen och uppdateras från servern, inte i koden.

**Status:**
- ✅ testat själv
- 📄 enligt källa (Seat61, operatör eller säljare)
- ❓ okänt, frågan finns i mejlen till Omio och Trainline
- ❌ säljs inte

| Operatör / segment | Omio | Trainline | Direkt | bahn.de |
|---|---|---|---|---|
| Vy (Norge, även Oslo–Göteborg) | 📄 | ❓ | vy.no 📄 | ❌ ✅ |
| SJ (Sverige) | ❓ | ❓ | sj.se 📄 | delvis ✅ |
| Snälltåget | 📄 | ❓ | snalltaget.se 📄 | ❓ |
| RDC nattåg Stockholm–Hamburg–Berlin | ❓ | ❓ | nachtexpress.de 📄 | ❓ |
| DSB/DB Köpenhamn–Hamburg | ❓ | 📄 | dsb.dk | ✅ |
| DB inrikes och Hamburg–Paris | ❓ | 📄 | bahn.de ✅ | ✅ |
| European Sleeper | ❓ | ❓ | europeansleeper.eu 📄 | ❓ |
| SNCF (TGV, även Paris–Barcelona) | ❓ | 📄 | sncf-connect.com 📄 | delvis 📄 |
| Renfe | ❓ | 📄 | renfe.com 📄 | ❌ ✅ |
| Iryo / Ouigo Spanien | ❓ | 📄 | iryo.eu / ouigo.com 📄 | ❌ |

bahn.de är ingen affiliatesäljare men tas med som direktsäljare, eftersom den säljer sträckor i flera länder.

**Fält per rad:**

| Fält | Innehåll |
|---|---|
| `operator` | Operatörskod, helst UIC eller GTFS-agency |
| `scope` | Hela operatören, ett visst land eller en viss relation |
| `seller` | Omio, Trainline eller en direktsäljare |
| `canSell` | true, false eller unknown |
| `bookingHorizonDays` | Hur långt i förväg säljaren öppnar bokningen |
| `fee` | Bokningsavgift, fast eller i procent, om den är känd |
| `deepLinkTemplate` | Mall för djuplänk med förifylld sökning |
| `verifiedAt` | När raden senast kontrollerades |
| `source` | Varifrån uppgiften kommer |

## 4. Algoritmen

```
indata:  resa = [del1, del2, …, delN]   (biljettdelar i ordning)
         prefs (föredragen säljare, historik)

1. kandidater[i] = säljare där canSell(del_i) == true
   (unknown räknas med men får lägre poäng; tom lista ger "ingen känd säljare")

2. Gruppera i block: välj den uppdelning av resan i block (del_i..del_j),
   varje block med en gemensam säljare, som minimerar
       antal block * KASSA_KOSTNAD + summa(känt pris + avgift)   (allt omräknat till EUR, se avsnitt 7)
   (dynamisk programmering över N delar; N är litet, oftast högst 8)

3. Inom varje block: poäng per kandidat
       + pris känt och lägst          (bara Omio-API eller egna prisdata)
       + användarens föredragna säljare
       + historisk konvertering för rutten/operatören
       + intäkt (litet tal, tie-breaker)
       − okänd säljförmåga, kort bokningshorisont

4. Rekommenderad = högst poäng; alternativ = övriga kandidater
   (direktsäljaren alltid med som alternativ om den finns)
```

**Startvärden att justera:**
- `KASSA_KOSTNAD` cirka 15 €, det vill säga hur mycket ett extra köp ”kostar” i krångel.
- Användarens preferens väger mer än en prisskillnad under 10 %.

**Om priset är okänt:** jämför inte och visa inget prismärke. Texten blir ”Pris visas hos säljaren”.

**Om bokningen inte har öppnat än:**
- Visa när den öppnar (”Bokning öppnar cirka 15 jan”).
- Erbjud en påminnelse i stället för en köpknapp.
- Om bokningshorisonterna skiljer sig mycket mellan delarna, varna för att köpa första delen innan resten går att boka.

## 5. Gränssnittet

**Per biljettdel:**

```
Hamburg → Paris        ICE + TGV · 7 h 36 min
Från ≈ 1 090 kr (95 €) hos Omio
[ Köp hos Omio ]
Jämför: Trainline · bahn.de (direkt)
```

**Översikt för hela resan:**

```
Bergen → Madrid · 3 dagar · 4 köp · ≈ totalt 3 450 kr
1. Bergen → Göteborg        vy.no            ≈ 620 kr (590 NOK)   (bokning öppen)
2. Göteborg → Paris         Trainline        pris hos säljaren    (3 tåg i ett köp)
3. Paris → Madrid           Omio             1 480 kr             (öppnar 12 jan)
```

Summan räknar bara med kända priser. Om något pris är okänt står det i stället ”≈ minst 2 100 kr + 1 okänt”.

**Inställningar:**
- Visningsvaluta: standard är valutan i telefonens region. Se avsnitt 7.
- Föredragen biljettsajt: Ingen, Omio, Trainline eller ”Direkt hos tågbolaget när det går”.
- Visa operatörens egen sajt först: på eller av.

**Öppenhet**, synlig under knapparna och i en ”Så väljer vi”-sida:
- Texten: ”Vi kan få provision när du köper via Omio eller Trainline. Rekommendationen bygger i första hand på vem som kan sälja hela sträckan, antal köp och pris.”
- Det krävs av EU:s konsumentregler (Omnibusdirektivet), som kräver att huvudparametrarna för rangordningen och eventuell betald placering redovisas.

## 6. Djuplänkar och spårning

- **Omio:** affiliate-ID i länken, med förifylld sökning för från, till, datum och resenärer. Format och mobilstöd är en fråga i mejlet.
- **Trainline:** Partnerize-länk som omsluter en förifylld söklänk. Om spårningen fungerar från en app är en fråga i mejlet.
- **Direktsäljare:** förifyllda söklänkar där sajten stöder det, till exempel bahn.de:s sök-URL. Annars startsidan och instruktionen ”Sök X → Y den Z”.

**Öppna länkar** i extern webbläsare eller i säljarens app (Android App Links, iOS Universal Links), inte i en inbyggd WebView. Det behövs för spårningen och för att användaren ska känna igen säljaren.

**Logga i appen** utan personuppgifter: vilken del, vilken säljare, om det var rekommendationen eller ett alternativ och tidpunkt. Säljarnas rapporter i Impact och Partnerize ger sedan konverteringen per säljare.

## 7. Valuta: visning och jämförelse i användarens valuta

**Problemet:** priserna kommer i olika valutor.
- vy.no säljer i NOK, sj.se och Snälltåget i SEK och dsb.dk i DKK.
- bahn.de, SNCF och Renfe säljer i EUR.
- Omio och Trainline kan ofta visa och ta betalt i flera valutor. Omios sökformulär har till exempel ett fält `user_currency`.

Användaren vill se och jämföra allt i en valuta som hen väljer själv.

**Regler:**
1. **Visningsvaluta:**
   - Användaren väljer i inställningarna, till exempel SEK, NOK, DKK, EUR, GBP, CHF eller PLN.
   - Standard är valutan i telefonens region (`Locale`).
2. **Ursprungspriset:** spara alltid priset i den valuta säljaren angav. Konvertera först när priset visas.
3. **Jämförelse:** algoritmen i avsnitt 4 jämför och summerar i en intern basvaluta, EUR. Då beror rangordningen inte på vilken visningsvaluta användaren valt.
4. **Visning när valutorna skiljer sig:**
   - Om säljarens valuta skiljer sig från användarens visas båda, med det omräknade priset som ungefärligt: `≈ 1 090 kr (95 €)`.
   - Utan `≈` får det aldrig se ut som ett exakt pris.
5. **Fråga säljaren i användarens valuta när det går:**
   - Gäller Omios sök-API och djuplänkar med valuta.
   - Priset blir då exakt och betalningen sker i den valutan.
   - Då visas inget `≈`.
6. **Summan för hela resan:** visas i användarens valuta som `≈ totalt 3 450 kr`, med en rad om att delarna betalas i olika valutor (”2 köp i EUR, 1 i NOK”).

**Växelkurser:**
- **Källa:** Europeiska centralbankens referenskurser, som är gratis och publiceras varje bankdag vid 16:00 CET. Valutorna jämförs mot EUR och SEK, NOK, DKK, GBP, CHF, PLN, CZK, HUF och RON finns med. Det täcker hela Europa utom några enstaka valutor.
- **Hämtning:** via appens egen server, en gång per dag, med cache i appen. Appen fungerar offline med gårdagens kurs. Visa kursdatum i detaljvyn: ”Kurs från ECB 13 dec”.
- **Om kursen är äldre än 3 dagar:** visa endast originalvalutan och dölj det omräknade priset.

**Varning för korttillägg:**
- Banken lägger ofta på 1–2 % när kortet belastas i en främmande valuta.
- Säljarens valutaomräkning vid betalning (DCC) är ofta dyrare än så.
- Visa en kort info-text: ”Betala i säljarens valuta, inte i kronor, om kassan frågar.”
- Tillägget räknas inte in i jämförelsen, eftersom det beror på användarens bank. Däremot kan en känd fast valutaavgift hos en säljare räknas in.

**Jämförelse mellan säljare i olika valutor:** om Omio visar 1 090 kr och tågbolaget 95 € räknas båda om till EUR före jämförelsen. Är skillnaden mindre än cirka 2 % anses priserna lika, eftersom växelkursens osäkerhet är större än så. Då avgör nästa princip i avsnitt 2.

### Prislistan: användarens egna priser per köp (prototyp 13 dec 2026)
Appen har inga priser från säljarna. När en resa kräver köp hos flera bolag bygger användaren därför upp sin egen prislista:
1. **En prisruta under varje "Se priser hos …":** belopp plus valuta. Valutan är förvald efter säljarens sajt (SBB → CHF, MÁV → HUF, CFR → RON, PKP → PLN, Georgian Railway → GEL osv.), annars efter landet där delen börjar, annars EUR.
2. **Tillbaka från säljaren:** appen minns vilken länk som öppnades. När användaren kommer tillbaka till appen hamnar markören i just den prisrutan, med frågan "Vilket pris hittade du hos …?". En ruta inne på säljarens egen sajt går inte att göra, eftersom sajten är en annan webbplats. I den riktiga appen öppnas säljaren i en Custom Tab (Android) eller SFSafariViewController (iOS) och när den stängs visas ett bottenark med prisrutan.
3. **"Din prislista":** en rad per köp med originalpriset och det omräknade priset, "Hittills, 1 av 2 köp" och till slut "Totalt" i användarens valuta. Raderna går att trycka på för att komma till rutan.
4. **Flera valutor:** visar "Du betalar i 2 valutor: 1 köp i HUF, 1 i RON" och rådet att betala i säljarens valuta. Bankens påslag på 1–2 % räknas inte in.
5. **Kurser:** ECB:s referenskurser. Prototypen bakar in dagens kurser vid bygget (tools/kurser.py, ECB:s eurofxref-daily.xml, som inte går att hämta direkt från webbläsaren) och försöker hämta nyare via Frankfurter (frankfurter.dev, återger ECB:s kurser, inga personuppgifter skickas). Kurser äldre än 3 dagar används inte. De tidigare exempelkurserna är borttagna.
6. **Valutor utan ECB-kurs:** centralbankernas officiella kurser mot euro, hämtade av tools/kurser.py med eget datum och källa per valuta (13 dec 2026): GEL Georgiens nationalbank (JSON, 2,8029), AMD Armeniens centralbank (SOAP, 389,12), UAH Ukrainas nationalbank (JSON, 48,9931), MDL Moldaviens nationalbank (XML, 20,1876), AZN Azerbajdzjans centralbank (XML, 1,8315), RSD Serbiens nationalbanks mittkurs via kurs.resenje.org (117,7042), ALL Albaniens centralbank (HTML-tabell, 89,43). BAM har fast kurs enligt lag, 1 EUR = 1,95583 BAM. MKD saknar kurs: Nordmakedoniens centralbank (nbrm.mk) visade Cloudflares robotkontroll. Priset sparas och visas då, men räknas inte om ("det finns ingen kurs för makedonska denarer i appen") och Interrail-jämförelsen görs inte. Forex Banks kurser övervägdes men användes inte: de är säljkurser för kontanter, 5–14 % över de officiella kurserna och saknar GEL, AMD, MDL och AZN. Under prislistan står vilka kurser som använts ("Omräknat med Georgiens nationalbank (NBG) 2026-12-12; ECB:s referenskurs 2026-12-11"). Testat: Budapest–Bukarest, MÁV 16 990 HUF + CFR 245,50 RON = ≈ 1 038 kr; Tbilisi–Batumi 125 GEL = ≈ 503 kr.
7. **Lagring:** priserna finns bara i minnet under sessionen. Den riktiga appen bör spara dem lokalt per resa, så att listan finns kvar om appen stängs mellan köpen.

## 8. Jämförelse med Interrailpass

**Syfte:** för varje resealternativ visas om ett Interrailpass med platsbiljetter blir billigare än vanliga biljetter.

**Beräkning:**
1. **Resdagar:**
   - Räkna de kalenderdagar som innehåller tågresor.
   - Ett direkt nattåg som avgår efter 19:00 räknas bara på ankomstdagen.
   - Bergen–Madrid med nattåg använder 2 resdagar; dagtågsalternativet använder 4.
2. **Pass:** välj det minsta Global Pass som räcker, till exempel 4 eller 7 resdagar inom 1 månad, i användarens ålderskategori.

   Ordinarie priser från interrail.com (”Regular Passes”), avlästa 13 december 2026, 2 klass / 1 klass. Kampanjpriser, till exempel vinterrean −25 % till och med 15 december 2026, hämtas aktuellt och visas separat:

   | Pass | Vuxen | Ungdom | Senior |
   |---|---|---|---|
   | 4 resdagar | 283 € / 367 € | 212 € / 275 € | 255 € / 330 € |
   | 5 resdagar | 318 € / 413 € | 239 € / 309 € | 286 € / 371 € |
   | 7 resdagar | 381 € / 495 € | 286 € / 371 € | 343 € / 445 € |

   Priserna kommer från en tabell som uppdateras, inte från koden.
3. **Platsbiljetter:**
   - Lägg till obligatoriska platsbiljetter per tåg, till exempel nattåg, TGV mellan Frankrike och Spanien, AVE och Iryo.
   - Lägg också till Interrails bokningsavgift, 2 € per tåg.
   - Avgifterna lagras per operatör och tågtyp i säljartabellen, med markeringen ”uppskattat” när de inte är bekräftade.
4. **Jämförelse:** jämför i EUR med vanliga biljetter, enligt avsnitt 7.
   - Det billigare alternativet markeras först när skillnaden är större än 5 %. Annars visas ”ungefär lika”.
   - Om något biljettpris är okänt säger appen det i stället för att utse en vinnare.

**Visas för användaren:**
- **Resultatlistan:** en rad per alternativ, till exempel ”Med Interrail ≈ 3 941 kr · ungefär lika”.
- **Biljettvyn:** två rutor bredvid varandra, ”Vanliga biljetter” och ”Interrail”, plus ”Så räknar vi” med passet, varje platsbiljett och avgifterna.
- **Resdagar som blir över:** ”2 resdagar blir över och räcker till hemresan”. En tur och retur ändrar ofta kalkylen till passets fördel.
- **Platser för passresenärer:** varning när det finns få sådana platser, till exempel TGV Frankrike–Spanien och vissa nattåg.
- **Hemlandsregeln:** passet får bara användas för en utresa och en hemresa i bosättningslandet. Texten anpassas efter användarens land:
  - **Bosättningsland:** en inställning. Standard är regionen i telefonens språkinställning (`Locale`, till exempel hu-HU → Ungern), annars Sverige. Landet hämtas inte från IP-adress eller position, eftersom det är var man bor som gäller, inte var man befinner sig.
  - **Varje sträcka märks med länderna** den går från och till. Appen avgör sedan om resan börjar i hemlandet (utresa), slutar där (hemresa), passerar det (en av de två resorna) eller inte berör det alls (ingen påverkan).
  - **Landets namn och sträckan** står i texten, till exempel: ”I ditt bosättningsland, Ungern, får passet bara användas för en utresa och en hemresa. Den här resan går inte genom Ungern, så regeln påverkar inte resan.”
  - **Bor utanför Europa:** valet ”Utanför Europa” ger texten om Eurail i stället, utan hemlandsregel.
- **Interrail eller Eurail:** Interrail är för den som bor i Europa, Eurail för övriga.

**Senare:**
- Jämförelse av tur och retur med samma pass.
- One Country Pass när resan mest går i ett land.
- Länk till Interrails affiliateprogram, om ett sådant finns. Det är inte undersökt.

### Interrail på resultatkorten (ändrat 13 dec 2026)
Resultatkorten visade tidigare en Interrail-rad på varje alternativ ("1 resdag (pass för 4) · 3 113 kr"). Den var oftast likadan på alla kort, kunde inte jämföras med något eftersom appen saknar biljettpriser där och ett högt passpris bredvid en kort resa kunde läsas som resans pris. Nu gäller:
- **Standard ("Jag köper vanliga biljetter"):** ingen Interrail-rad på korten. Jämförelsen med Interrail finns i biljettvyn, under användarens prislista, där priserna finns.
- **Inställningen "Jag reser med Interrail-pass":** korten visar det som skiljer alternativen åt för en passresenär: resdagar som går åt och platsbiljett ("1 resdag · ingår i passet, ingen platsbiljett krävs", "platsbiljett krävs på 2 tåg (nattåg, höghastighetståg i Frankrike, Italien eller Spanien)") eller "Passet gäller inte i Georgien och Armenien". Inställningen sparas.

## 9. Resenärer och klass

**Problemet:** tågbolagen har olika åldersgränser för barn-, ungdoms- och seniorpris och Interrail har egna. En fast kategori som ”barn” eller ”senior” blir därför fel hos någon säljare.

**Lösningen: appen lagrar åldern, inte kategorin.**
- **Vuxna 28–59 år** anges bara som antal. Där ger alla säljare och Interrail fullpris, så åldern behövs inte.
- **Barn och ungdomar 0–27 år** och **seniorer 60+ år** anges som antal plus ålder per person (vid resan).
- Varje säljare och Interrail räknar själva fram sin kategori ur åldern. Säljartabellen får fält för åldersgränser per operatör och vid sökning skickas åldrarna till Omio och Trainline där API:t stöder det.
- Användaren får en förklaring: ”Tågbolagen har olika åldersgränser … med åldern kan appen räkna rätt pris hos varje bolag.”

**Interrails egna regler i jämförelsen:**

| Ålder | Pass |
|---|---|
| Under 4 år | Gratis, ingen platsbiljett |
| 4–11 år | Gratis med en vuxen, en senior eller en ungdom som är minst 18 år, högst 2 barn per person; övriga barn får ungdomspass. Barnen reser i samma klass som den vuxna. |
| 12–27 år | Ungdomspass |
| 28–59 år | Vuxenpass |
| 60+ år | Seniorpass |

- Platsbiljetter och bokningsavgift betalas per person, utom för barn under 4 år.
- Barn under 12 år får inte resa med Interrail utan en vuxen, en senior eller en ungdom som är minst 18 år.
- Global Plus Pass inkluderar platsavgiften på de flesta tåg och bör jämföras som ett eget alternativ senare.

**Klass:** 1 eller 2 klass väljs på startsidan. Valet styr både biljettpriser och Interrailpass.
- **Inga uppräkningsfaktorer:** appen räknar aldrig fram ett pris för 1 klass (eller för en viss ålder) ur ett annat pris.
- **Var priserna kommer ifrån:** varje säljaralternativ har ett eget pris per klass, hämtat från säljaren. Interrailpassen har publicerade priser per klass.
- **Om priset saknas** för vald klass visas ”Pris visas hos säljaren” och delen räknas som okänd i totalsumman.
- **Jämförelsen med Interrail** säger då ”Går inte att avgöra än – ett biljettpris saknas”, om inte skillnaden redan är tydlig med de kända priserna.
- **I prototypen** är biljettpriserna per klass påhittade men inlagda var för sig. Åldersrabatterna på biljetter är fortfarande platshållare. I skarp app skickas åldrarna till säljaren, som svarar med pris.
- Nattåg har egna nivåer (sittplats, liggvagn, sovvagn) som bör bli ett separat val per nattåg i resplanen.

**Senare:**
- Rabattkort, till exempel BahnCard, SJ Prio eller Vy-rabatter.
- Bära med cykel och husdjur.
- Rullstolsplats och assistans.

## 10. Datamodell (Kotlin, delad i Compose Multiplatform)

```kotlin
enum class SellerId { OMIO, TRAINLINE, VY, SJ, DB, SNCF, RENFE, EUROPEAN_SLEEPER, RDC, OTHER }
enum class SellCapability { YES, NO, UNKNOWN }

data class SellerRule(
    val operator: String,           // UIC/GTFS agency id
    val scope: String?,             // land eller relation, null = allt
    val seller: SellerId,
    val canSell: SellCapability,
    val bookingHorizonDays: Int?,
    val fee: Money?,
    val deepLinkTemplate: String?,
    val verifiedAt: String,
    val source: String,
)

data class TicketPart(val legs: List<Leg>, val operator: String, val from: Station, val to: Station, val date: LocalDate)

// Belopp i minsta enhet (öre, cent) för att undvika avrundningsfel med Double
data class Money(val amountMinor: Long, val currency: String)   // ISO 4217, t.ex. "SEK"

data class ExchangeRates(val base: String = "EUR", val date: LocalDate, val rates: Map<String, Double>) {
    fun convert(m: Money, to: String): Money { /* via EUR */ TODO() }
}

data class DisplayPrice(
    val original: Money,             // som säljaren angav
    val converted: Money?,           // i användarens valuta, null om samma valuta eller kursen är för gammal
    val approximate: Boolean,        // true visas med "≈"
    val rateDate: LocalDate?,
)

data class SellerOption(val seller: SellerId, val coversParts: IntRange, val price: Money?, val score: Double, val url: String)

data class PurchasePlan(val blocks: List<SellerOption>, val alternatives: Map<IntRange, List<SellerOption>>)
```

## 11. Stationer och stationssökning

**Källa:** [trainline-eu/stations](https://github.com/trainline-eu/stations), Trainlines öppna stationslista.
- **Licens:** ODbL, källhänvisning krävs och egna ändringar i datan ska publiceras.
- **Aktualitet:** uppdaterad 10 december 2026.
- **Innehåll:** UIC-kod, land, koordinater, samlingsstation (`parent_station_id`), sökbarhet (`is_suggestable`), landshint och tågbolagens egna id:n med bokningsbarhet.
- **I projektet:**
  - `data/raw/stations.csv`: originalet.
  - `tools/build_stations.py`: bygger en kompakt lista, cirka 24 000 tågstationer på cirka 1 MB.
  - `tools/bundle.py`: bakar in listan i prototypen.

**Urval:**
- Sökbara stationer som inte är flygplatser.
- Hållplatser som bara trafikeras av buss tas bort och namn som ”bussterminal” filtreras bort.
- I Schweiz krävs UIC-kod, eftersom CFF:s id även täcker buss- och spårvagnshållplatser.
- Samlingsstationer som ”Paris” och ”Wien” tas med när de har tågstationer under sig.

**Sökning:**
- **Okänslig för diakritiska tecken:** ”goteborg” hittar Göteborg och ”munchen” hittar München.
- **Svenska och lokala namn:** sökningen träffar svenska namn, originalnamn och engelska, norska, danska och tyska namn. ”København” hittar Köpenhamn och ”Vienna” hittar Wien.
- **Rangordning:**
  1. Exakt namn.
  2. Början av namnet.
  3. Början av ett ord i namnet.
  - Inom samma nivå går samlingsstationer först, sedan stationer med många underliggande stationer, huvudstationer och stationer som är bokningsbara hos många tågbolag. Det är en tumregel för långväga trafik.
- **Resultat:** ”Bergen” ger norska Bergen först. Varje förslag visar landet, ”Alla stationer (37)” för samlingsstationer och det lokala namnet om man sökt på det.

**Kända luckor:**
- **Sverige:** bara cirka 80 stationer i datan, eftersom många svenska orter bara är markerade som busshållplatser. Finland, Grekland och Balkan har också få stationer.
- **Komplettering i skarp app:** Trafiklab (GTFS Sverige) och respektive lands NeTEx- och GTFS-data, kopplade på UIC-kod. Ändringar i Trainline-datan ska publiceras enligt ODbL, till exempel som bidrag till originalprojektet.
- **Pålitlighet:** `is_main_station` och `is_city` beskrivs som opålitliga i datan, så rangordningen bör på sikt bygga på verklig trafik, till exempel antal långväga avgångar enligt tidtabellerna.

**Reseplanering mellan valfria stationer (nästa stora del):**
- Kräver en reseplaneringsmotor på egen server, till exempel MOTIS (används av Transitous) eller OpenTripPlanner, med Europas öppna tidtabeller.
- Svaret delas upp i biljettdelar och säljare enligt avsnitt 3–4.
- Prototypen visar bara exempelresan Bergen → Madrid. Andra sträckor ger ett meddelande om att reseplaneraren saknas.

## 12. Fas 1: gratis app utan intäkter (beslut 13 dec 2026)

Appen startar **gratis och utan provision**, så att reseplaneringen kan använda Transitous publika API (MOTIS 2). Det publika API:et kräver att projektet är icke-kommersiellt, öppen källkod och sparsamt med resurser (se transitous.md).

- **Öppen källkod:** koden ligger publikt under en copyleft-licens, förslagsvis AGPL-3.0, så att kopior också måste vara öppna. Ta bara emot bidrag med ett bidragsavtal (CLA), så att en senare licensändring går att göra.
- **Biljettlänkar utan affiliate:** appen länkar till Omio, Trainline, bahn.de, SJ, Interrail med flera som vanliga länkar utan spårning. Säljarvalet (avsnitt 4) gäller oförändrat, men steget "intäkt" i rangordningen används inte.
- **Transitous villkor:** User-Agent med appnamn, version och kontakt (webbplats eller projektets mejl, inte privat mejl). Attribution med länk till transitous.org/sources och OpenStreetMap. Filtrera på tåg (`transitModes=RAIL,…`). Upp till cirka 720 sökningar per dygn; därutöver kontaktas Transitous.
- **Öppenhet:** berätta för Transitous att en senare övergång till egen server och intäkter är möjlig.
- **Övergång till fas 2 (intäkter):** när appen växer förbi Transitous nivåer, eller när affiliate eller betalning införs, byter appen till en egen MOTIS-server. API:et är detsamma, så bara adressen ändras. Före bytet krävs en licensgenomgång per datakälla och en provimport för att välja server (se motis-egen-server.md, cirka 99 €/månad exklusive moms för 64 GB).
- **Mejlen till Omio, Trainline och Interrail** kan vänta eller skickas med beskedet att appen startar utan intäkter.

## 13. Öppna frågor

- **Väntar på svar från Omio och Trainline:** vilka operatörer var och en kan sälja, djuplänkformat, om spårningen fungerar från en app och om sök-API:t ger priser.
- **Var biljettdelarna gränsar:** hur avgör appen var en biljettdel slutar? Utgångspunkten är byte av operatör eller land. Det behöver kontrolleras mot vad säljarna faktiskt kan kombinera; Trainline kan till exempel sälja vissa resor med flera operatörer som ett köp.
- **Egna prisdata:** ska appen samla in priser till en cache? Det kräver att säljarnas villkor tillåter det.
- **Förfrågningar mot Omios sök-API:** ska de gå direkt från appen eller via en egen server? En server skyddar API-nyckeln och kan cacha. Det är troligen nödvändigt.
- **Krav från Apple och Google innan appen skickas in (ej granskat mot aktuella riktlinjer):** integritetspolicy (https://claraverba.com/tagresa/integritet/integritetspolicy.html, upplagd 13 dec 2026, länkad från infotextens avsnitt "Integritet"), supportadress (kontakt@claraverba.com, skapad 13 dec 2026 och visas sist i infotextens avsnitt "Om projektet"), Apples "App Privacy" och Googles "Data safety" (sökningen går till Transitous och växelkurserna till Frankfurter, med IP-adress), handlarstatus enligt EU:s DSA, Apples krav på minsta funktionalitet (riktlinje 4.2, inte bara en inslagen webbsida) och privacy manifest, Googles slutna test (12 testare i 14 dagar för nya personliga konton) och mål-API-nivå. Biljettlänkarna kräver inte butikernas betalsystem, eftersom tågresor används utanför appen.

## 14. Nästa steg

1. Fas 1: välj licens och skapa ett publikt kodförråd. Mejlen till Omio och Trainline kan vänta till fas 2.
   - *Klart 13 dec, prislänkar:* "Se priser" per biljettdel med ifylld sträcka och datum för SJ, DB (bahn.de), SBB, Eurostar, Vy, Renfe och NS (inrikes Nederländerna). För SNCF går länken till sidan för sträckan och för VR, SNCB och Trenitalia till webbplatsen. DSB (inrikes Danmark) tar inte emot förifyllda sökningar, inte ens från Rejseplanens egen köpknapp. Länken går därför till Rejseplanen med sträcka, datum och tid ifyllda, där Rejsekort-priset visas under "Prisinfo & køb billet" (testat 13 dec). DSB och NS över gränsen till Tyskland går via bahn.de. Östeuropa och Österrike (testat 13 dec), när resan inte rör Tyskland: PKP Intercity via ebilet.intercity.pl med DB:s EVA-koder, datum och tid, med pris direkt. MÁV via jegy.mav.hu med koden "00"+UIC och datum (fungerar även från Wien); man trycker själv på Search. ČD och RegioJet via IDOS (idos.cz) med namn, datum och tid, med pris direkt; ČD:s egen sökning kräver CSRF-token. ÖBB:s biljettshop stoppas av Cloudflares robotkontroll och kan inte länkas, men SBB (sbb.ch) visar fullpris för ÖBB-resor inom Österrike (Wien–Salzburg från CHF 66), så de går dit. ÖBB-resor från Österrike till andra länder utan Tyskland (t.ex. Wien–Venedig) saknar pris även hos SBB och går till bahn.de. Omvägar för Trenitalia och SNCB (testat 13 dec): SBB visar pris för Trenitalias Frecciarossa/-argento/-bianca inom Italien (Rom–Milano från CHF 60–72), så sådana delar länkas dit; italienska regionaltåg saknar pris hos SBB och går till trenitalia.com. För SNCB:s egna tåg inom Belgien visar varken SBB eller bahn.de pris (bara ICE får pris) och belgiantrain.be har fortfarande Cloudflare-captcha; SNCB behåller webbplatslänken. Finland och Baltikum (testat 13 dec): VR Finland via vr.fi med VR:s stationskoder från Transitous stopId (t.ex. HKI, TPE) och datum, med pris direkt. LTG Link (Litauen, Vilnius–Riga, mot Polen) via bilietas.ltglink.lt med LTG:s egna stations-id (190 stationer inbakade i appen, data/ltg_stops.json) och datum, med pris direkt. Elron (Estland) går inte att fylla i via länk och får webbplatslänken. Tidigare gick även finska VR-tåg felaktigt till svenska vrresa.se. Stationsdatan har kompletterats: Trainline markerar de flesta finska tågstationer som ej sökbara och har Tallinn, Tartu, Kaunas och Helsingfors bara som stadsposter; byggskriptet tar nu med finska stationer med UIC och stadsposterna i FI/EE/LV/LT, plus svenska namn som Helsingfors. Lettland (13 dec): Vivis inrikes tåg saknas i Transitous, eftersom Vivi-turerna i det sammanställda flödet pieturas (mdb-2337) bara gäller 13 dec efter tidtabellsskiftet. Vivis officiella flöde (mdb-3385, CC0, med priser) finns; utkast till pull request till Transitous ligger i transitous-pr/ och skickas av Staffan. Portugal (13 dec): Transitous täcker CP väl (Lissabon–Porto, –Faro, Porto–Braga, –Coimbra) och stationsdatan räcker. CP:s nya sajt sparar sökningen i webbläsaren (localStorage), inte i adressen, så den kan inte fyllas i via länk; SBB visar CP-tåg utan pris och Trainline säljer inte CP. CP får länk till cp.pt/en. Slovakien (13 dec): Transitous täcker ZSSK. Resor inom Slovakien länkar till cp.sk (samma system som IDOS) med namn, datum och tid och pris direkt (Bratislava–Košice 9,60 €). IDOS används för resor inom Tjeckien och mellan Tjeckien och Slovakien (Prag–Bratislava 635 Kč); andra gränsresor går till respektive lands regel, eftersom IDOS och cp.sk inte känner igen alla utländska stationsnamn (t.ex. "Wien Hauptbahnhof"). Rumänien och Moldavien (13 dec): Transitous täcker CFR Călători, Ferotrafic TFI och CFM (Iași/Ungheni–Chișinău) och stationsdatan har kompletterats med RO/MD (Bukarest, Iași, Chișinău). CFR länkar till sidan för sträckan med datum (bilete.cfrcalatori.ro/en-GB/Train-itineraries/Från/Till?DepartureDate=dd.mm.åååå); fälten fylls i men sajten visar Cloudflares robotkontroll, som användaren klickar i själv. Ferotrafic kör samma biljettsystem och tar en vanlig GET-sökning med namn och datum utan robotkontroll, men butiken hittade inga tåg alls den 13 dec (inte ens på sin egen exempelsträcka), troligen för att tidtabellen efter skiftet inte är inlagd. Transitous namn "București Nord Gr.A" kortas till "București Nord". CFM:s webbplatser (cfm.md, railway.md) har certifikat som inte godkänns, så CFM får ingen länk utan en notis om biljettkassa eller konduktör. Bulgarien (13 dec): Transitous täcker BDŽ (flödet bdz; Sofia–Plovdiv direkt, Sofia–Varna med byte i Sofia Sever) med kyrilliska stationsnamn. Sofia saknade UIC i Trainlines data och sorterades bort som busshållplats; BG räknas nu bland de glesa länderna i byggskriptet. BDŽ:s biljettsajt bileti.bdz.bg är en React-app som sparar sökningen i sessionStorage och visar pris först efter val av tåg, så den kan inte fyllas i via länk. bdz.bg:s egen sökning skickar till tidtabellen razpisanie.bdz.bg/en/{id}/{id}/{dd.mm.åååå}; BDŽ:s stationskoder är desamma som i Transitous stopId (bg-bdz_160002 = sofia) och kod-till-id-tabellen (701 stationer, data/bdz/) är inbakad. Tidtabellssidan nekades i testwebbläsaren och är därför inte öppnad; om den visar pris är okänt. Västra Balkan (13 dec): Transitous har tåg för Slovenien (SŽ), Bosnien (ŽFBiH, Sarajevo–Mostar), Montenegro (ŽPCG, även Bar–Belgrad), Nordmakedonien (MŽT) och Kosovo (Trainkos). Kroatiens inrikes tåg saknas tillfälligt: Transitous läser HŽ via en GitLab-generator (url-override i feeds/hr.json, vekejsn/gtfs-generators), vars fil från natten 12–13 dec gäller till 13 dec 2026. HŽ:s egen fil (hzpp.hr/GTFS_files.zip) uppdaterades 13 dec kl. 01:01 UTC och gäller 7 dec 2026–12 dec 2027; generatorn kör varje natt 23:33 UTC, så felet bör rätta sig självt inom ett par dagar. Inget ärende till Transitous behövs. Serbiens inrikes tåg saknas också i praktiken: Srbijavoz-flödet gäller till dec 2027 men Transitous hittar inga resor (inte ens Belgrad–Subotica) och Belgrad–Novi Sad finns inte i flödet. Stationsdata: BA, MK, ME och RS räknas nu bland de glesa länderna (Sarajevo, Mostar och Skopje saknade UIC); Trainlines Skopje låg 4 km fel och har fått rätt läge; Prishtina/Peja och Belgrad har fått namn. Länkar: SŽ:s tidtabell tar SŽ:s koder (UIC utan 79) och datum, men sidan visade Cloudflares robotkontroll, så pris är okänt; SBB visar inga priser för slovenska tåg. HŽ:s butik (prodaja.hzpp.hr) läser inte sökningen ur adressen. ŽPCG:s tidtabell tar namn och datum och har köpknapp per tåg till tickets-zpcg.me. ŽFBiH:s priskalkylator är POST med kontrollkod. MŽT har ingen nätbutik men en prislista per sträcka. Trainkos har varken butik eller priser och linjen Prishtina–Skopje är avstängd. Irland (13 dec): Transitous täcker Irish Rail (Dublin–Cork, –Galway) och Enterprise Dublin–Belfast, som körs av Irish Rail. NI Railways inrikes tåg i Nordirland (t.ex. Belfast–Derry) saknas i Transitous; Nordirlands flöde gav bara bussar i testet. Irish Rails reseplanerare (journeyplanner.irishrail.ie, HAFAS) tar stationsnamn och datum i adressen (?S=..&Z=..&date=dd.mm.åååå&start=1) och visar pris per avgång (Low/Medium/Full/First), även för Enterprise: Dublin Heuston–Cork från €21,49, Connolly–Belfast från €13,99 för 20–21 dec. Tiden fylls inte i. Stationsdata: "Belfast Central" (Lanyon Place, där Enterprise stannar) visas som Belfast och Londonderry/Derry har tagits med. Storbritannien (13 dec): Transitous täcker alla brittiska tågbolag (LNER, Lumo, GWR, Avanti, ScotRail m.fl.). Tidigare hade appen ingen regel för inrikes brittiska tåg, som bara länkade till bolagets startsida. Nu länkar de till National Rails reseplanerare med CRS-koder (från Trainlines atoc_id, 2 625 stationer), datum och tid; den visar pris per avgång för alla bolag (London Kings Cross–Edinburgh 20 dec: Standard från £90,90, First från £181,00). Eftersom en brittisk biljett gäller hela resan oavsett bolag slås följande brittiska tågdelar ihop till ett köp. Rättat samtidigt: Transitous listar vissa Eurostar-tåg under bolaget "NS International"; appen känner nu igen dem på linjenamnet, både för prislänken och för Interrails platsbokning. Eurostar-länken använder alltid St Pancras (7015400) för London, eftersom Transitous läge för St Pancras hamnade närmast King's Cross; Bryssel–London 20 dec visade från £185. Cypern, Grekland och Turkiet (13 dec): Cypern har ingen järnväg; Transitous har bara bussar där. Island har ingen järnväg. Grekland: Transitous täcker Hellenic Train (Aten–Thessaloniki, Thessaloniki–Larissa) med grekiska stationsnamn; Aten–Patras ger inga tågresor (sträckan Kiato–Patras körs med buss). Hellenic Trains biljettsajt tar emot sökningen via samma handoff-adress som hellenictrain.gr:s formulär (engelskt stationsnamn, datum, timme) och visar pris direkt (Aten–Thessaloniki 20 dec: € 43,00). Transitous grekiska namn översätts till Hellenic Trains engelska namn via deras stationslista (265 stationer, data/hellenic/): koden är oftast de fyra första bokstäverna i det grekiska namnet, för förortsstationer med Π framför. GR räknas nu bland de glesa länderna, så stadsposten Aten finns med. Turkiet: Transitous täcker TCDD (Ankara–İstanbul, Ankara–Konya m.fl.). Trainline har bara tre turkiska stationer, så 493 stationer med trafik har lagts till från TCDD-flödet som Transitous använder (tcdd-gtfs, MIT-licens, data/tcdd/). TCDD:s biljettsajt är en app som inte läser sökningen ur adressen och får en länk till startsidan. Ukraina (13 dec): Transitous har Ukrzaliznytsias tåg (Kyiv–Lviv, –Kharkiv, –Odesa) och tågen från Polen och Ungern, men tåg inom Ukraina står ofta under bolaget "PKP Intercity" eller "MÁV" (från det polska och det ungerska flödet). Därför avgör landet: tågdelar med båda ändar i Ukraina går till Ukrzaliznytsia. booking.uz.gov.ua visade Cloudflares robotkontroll och app.uz.gov.ua hänvisar bara till appen, så länken går till bokningssajten utan ifylld sökning, med en notis om appen. Tåg från Polen till Ukraina går som förut till PKP Intercity, som visar pris direkt även för Warszawa–Kyiv (20 dec: 509,86 PLN, 2 kl.). Stationsdata: UA räknas nu bland de glesa länderna (160 stationer, bl.a. Kyiv, Lviv, Odessa, Kharkiv); Kyiv visas som Kyiv med Kiev som sökbart alias; Kharkivs stadspost låg 5 km från stationen och har fått stationens läge. Georgien och Armenien (13 dec): Transitous täcker Georgian Railway (flödet georgian-railway från georailway.com, gäller 7 dec 2026–7 jun 2027: Tbilisi–Batumi, –Kutaisi, –Zugdidi, –Poti m.fl.), South Caucasus Railway (flödet am-railway, ODbL, gäller till jun 2027: Jerevan–Gjumri, –Araks och nattåget Tbilisi–Jerevan varannan dag, 371/372) och Azerbajdzjans tåg Tbilisi–Baku (37/39). Sökning på koordinater i stället för stations-id gav inga träffar i första testet. Trainline har inga stationer i Georgien, Armenien eller Azerbajdzjan, så 128 stationer har lagts till ur de två flödena (data/ge/, data/am/; 77 GE, 45 AM, 6 AZ), med svenska namn som Jerevan, Gjumri och Etjmiadzin. Länkar: Georgian Railways biljettsajt (gr.com.ge) tar sökningen i adressen (/en/search?startStationCode=&endStationCode=&departureDateFrom=åååå-mm-dd) med järnvägens femsiffriga stationskoder (57 stationer avlästa ur sajtens stationsval) och visar pris direkt: Tbilisi–Batumi 125 GEL (business), Tbilisi–Jerevan 21 dec från 129,20 GEL (liggvagn) till 244,15 GEL (sovvagn), Jerevan–Tbilisi 20 dec från 129,20 GEL. Den säljer alltså även nattåget till och från Armenien, men inte armeniska inrikesresor. Armeniska lokaltåg länkar till pass.railway.am (/search?startStation=&endStation=&lowDate=&highDate=, sajtens stations-id 26–76 i listans ordning, dygnet i ms med armenisk tid); sökningen visar tågen (Jerevan–Araks 21 dec: fyra tåg) men sajtens etiketter laddades inte i testet, så priset är okänt. Azerbajdzjans biljettsajt ticket.ady.az visade Cloudflares robotkontroll och får bara en länk. Ett direktanrop till gr.com.ge:s stations-API nekades i testmiljön och användes inte; koderna lästes ur formuläret. Georgiska och armeniska namn (t.ex. Tbilisis lokaltrafik) latiniseras: georgiska med nationella systemet utan apostrofer, armeniska med BGN/PCGN och på svenska med svenska ljudtecken (Jerevan, Gjumri). Interrail gäller inte i Georgien, Armenien, Azerbajdzjan, Ukraina, Moldavien, Belarus eller Ryssland. Appen visade tidigare ett passpris även för sådana resor; nu står det att passet inte gäller där och ingen jämförelse görs. Albanien, Andorra, Malta, Liechtenstein och San Marino (13 dec): Andorra, Malta och San Marino har ingen järnväg. Albanien har inga persontåg just nu: banan Durrës–Tirana byggs om, arbetet ska vara klart dec 2026 och trafiken väntas starta 2027 (enligt HSH i feb 2026) och Transitous har bara bussar där. Trainlines Andorra la Vella och Pas de la Case är SNCF-busshållplatser och har tagits bort ur stationsdatan, eftersom de bara gav "Inga tåg hittades". Söker man nu på en ort eller ett land utan tåg (Andorra, Malta, San Marino, Albanien, Island, Cypern) visar sökrutan en förklaring och föreslår närmaste tågstationer: L’Hospitalet-près-l’Andorre och Puigcerdà för Andorra, Pozzallo och Catania (färja) för Malta, Rimini för San Marino. Liechtenstein: Transitous har ÖBB:s S-tåg Feldkirch–Schaan-Vaduz–Nendeln–Buchs SG och stationerna fanns redan. Tågen räknades som lokaltrafik (läge SUBURBAN) med "fast pris"; nu räknas de som vanliga tåg i Liechtenstein, även för Interrail. SBB säljer och visar pris (Schaan-Vaduz–Zürich HB 21 dec från CHF 26,20, Schaan-Vaduz–Feldkirch från CHF 5,00). Schaan-Vaduz och Nendeln saknar UIC i Trainlines data, så SBB-länken tar numret ur Transitous schweiziska stopId (8101243, 8101242) när Trainline saknar det. SBB-delar som rör Liechtenstein slås ihop med intilliggande SBB-delar till ett köp (Schaan-Vaduz–Buchs–Zürich). Söker man på "Liechtenstein" föreslås Schaan-Vaduz och Nendeln. Kyrilliska namn (13 dec): Transitous ger stations-, bolags- och tågnamn på kyrilliska för Bulgarien, Ukraina, Serbien, Montenegro, Bosnien och Nordmakedonien. Appen latiniserar dem när svaret kommer, enligt appspråket (APP_LANG). Svenska använder svensk transkribering (ж zj, ч tj, ш sj, х ch: Charkiv, Plovdiv, Gorna Orjachovitsa). Kommande appspråk med latinska bokstäver använder det officiella systemet för varje källspråk (Ukrainas nationella, Bulgariens officiella, makedonsk romanisering: Kharkiv, Gorna Oryahovitsa). Serbiska skrivs alltid med serbisk latinska skrift (Niš, Beograd centar), som är officiell i Serbien. Språket avgörs av bokstäverna (і/ї/є → ukrainska, ђ/ћ → serbiska, ѓ/ќ/ѕ → makedonska) och annars av landet där stationen ligger. Vedertagna namn går före transkriberingen: på svenska Kyiv, Odessa, Sofia, Skopje, Belgrad och BDŽ, internationellt Kyiv, Odesa och Beograd. Originalnamnet sparas (nameOrig) och säljarreglerna matchar fortfarande på originalet. BDŽ-länkarna bygger på stationskoder och påverkas inte. Testat i prototypen: Sofia–Varna ("EV 201 · BDŽ – Patnitjeski prevozi"), Kyiv–Charkiv, Kyiv–Odessa och Skopje–Gevgelija. Grekiska namn (13 dec): latiniseras enligt ELOT 743 (ISO 843), samma system för alla appspråk (Thiva, Livadeia, Palaiofarsalos; μπ/ντ i början av ord blir b/d, αυ/ευ blir av/ev eller af/ef). Vedertagna svenska namn går först: Aten, Pireus, Patras, Korinth. Hellenic Train-länken bygger på originalnamnet och fungerar som förut (testat Aten–Thessaloniki). Rättat 13 dec: SBB-länkarna har nu reduction=none; utan den visar SBB Halbtax-pris, alltså halva priset (Zürich–Bern 17,40 i stället för 30,80 CHF). Lokaltrafik (RER, metro, S-Bahn) visas som en informationsrad. Följder av delar slås ihop till ett köp hos bahn.de, men bara där bahn.de visar pris direkt. Testat: Stockholm–München, Hamburg–Wien, Hamburg–Paris, Köln–London och Linköping–Bryssel ger pris direkt. Hamburg–Lyon, alltså med fortsättning inom Frankrike, ger bara "Determine price". Regeln är därför:
     - minst en del rör Tyskland;
     - delarna är Eurostar, gränståg som inte går vidare in i Frankrike, eller inrikestrafik i Sverige eller Danmark;
     - båda ändar har DB:s stationsnummer.

     Bergen–Madrid: 8 → 6 köp, med delarna kvar som alternativ.
   - *Klart 13 dec, Interrail för riktiga resor:* varje resultatkort har en Interrail-rad med resdagar, passpris (ordinarie 2026 från interrail.com, per resenär och klass) och antal tåg med platsbiljett.
     - **Resdagar** räknas ur resplanen; nattåg efter 19:00 räknas bara på ankomstdagen.
     - **Platskrav** följer Interrails egen regel: nattåg och Eurostar, höghastighetståg i Frankrike, Italien och Spanien; andra höghastighetståg markeras "kan krävas". Avgifterna visas som "tillkommer", aldrig som påhittade belopp.
     - **"Fyll i priset du såg":** användaren skriver in priset från varje säljares sida. Appen summerar och jämför med passet och anger brytpunkten för platsavgifterna, med enbart riktiga siffror.
     - **Hemlandsregeln** räknas fram ur länderna längs resan.
     - **Länkar** till passet och till platsbokning på interrail.com.
   - *Klart 13 dec:* prototypen hämtar riktiga tåg från Transitous (geocode + `/api/v5/plan`, bara tåglägen, minsta bytestid 10 min, upp till 72 h restid). Städer matchas via sin största station och tunnelbanebyten i början och slutet kortas bort. Appens egna regler markerar nattåg, natt på station och korta byten mellan bolag och sorterar efter önskemål. Priser saknas ("Pris okänt") och biljettlänkarna går utan provision till tågbolagens webbplatser.
2. Gör stickprov på 10–20 typiska rutter och notera vem som säljer vad, så att ❓ blir ✅ eller ❌.
3. Bygg en prototyp av algoritmen i delad Kotlin, med säljartabellen som JSON och enhetstester för Bergen–Madrid och några andra rutter.

## 15. Språk (prototyp 13 dec 2026)

Prototypen finns på 35 språk: svenska (källspråket) och engelska, tyska, franska, spanska, italienska, portugisiska, nederländska, danska, norska (bokmål), finska, isländska, estniska, lettiska, litauiska, polska, tjeckiska, slovakiska, ungerska, rumänska, bulgariska, grekiska, kroatiska, slovenska, serbiska (kyrilliska, ekavisk), bosniska, makedonska, albanska, turkiska, ukrainska, georgiska, armeniska, maltesiska, katalanska och arabiska. Riktigt små språk (sorbiska, färöiska, rätoromanska m.fl.) och ryska, iriska och luxemburgska är inte med.

- **Översättningarna är maskinöversatta** och behöver granskas av modersmålstalare innan appen släpps. Kroatiska, bosniska och serbiska är egna filer: kroatiska använder vlak/kolodvor, bosniska och serbiska voz/stanica.
- **Teknik:** texterna ligger i `prototyp/lang/<kod>.js` (230 nycklar per språk) och hämtas med `t(nyckel, värden)`. Plural följer `Intl.PluralRules` (t.ex. polska one/few/many, slovenska one/two/few/other, maltesiska fem former). Saknas en nyckel används engelska, sedan svenska. Landsnamn, valutanamn, listor, datum och restider kommer från `Intl`. Meningar med landsnamn skrivs så att namnet står i grundform ("…: {list}", "({name})"), eftersom många språk böjer namn.
- **Kontroll:** `node tools/kolla_sprak.js prototyp/lang` jämför varje språk med svenskan: samma nycklar, samma platshållare och de pluralformer språket behöver.
- **Språkval:** sparat val, annars webbläsarens språk (no/nn → nb), annars engelska. Valet finns under Inställningar och laddar om sidan.
- **Säljarnotiserna** är förenklade till korta texter per säljare (n_*). Testdetaljerna (vad som provats och när) står kvar i kodkommentarerna och i avsnitt 14.
- **Exempelresan Bergen → Madrid** finns bara på svenska. Fältet för föredragen biljettsajt visas bara på svenska.
- **Stationsnamn:** på svenska visas de svenska namnen, på övriga språk stationens namn på appspråket om det finns, annars det lokala namnet. Namnen kommer från Trainlines info-fält (en, nb, da, de, es, fr, it, nl, cs, hu, pl, pt, tr) och från Wikidata (CC0) för orter med minst 30 000 invånare på alla 34 appspråk plus arabiska. `tools/hamta_stadsnamn.py` hämtar orterna och namnen via QLever (en öppen SPARQL-tjänst över Wikidata, eftersom Wikidatas egen frågetjänst hade driftstörning och API:et spärrade anrop utan kontaktadress) till `data/wikidata/stader.json`. `build_stations.py` kopplar en ort till stationer inom 15 km vars lokala namn är ortens namn på landets språk eller engelska, eller börjar med det: "Wien Hbf" blir "Wiedeń Hbf" på polska och "Відень Hbf" på ukrainska. Län och regioner (engelskt namn med "City of", "Province", "Metropolitan" osv.) hoppas över. På landets eget språk gäller stationens officiella namn ("Frankfurt (Main) Hbf" på tyska), utom i länder där stationsdatan har latinsk omskrift (Grekland, Bulgarien, Serbien, Ukraina, Kaukasus m.fl.), där landets skriftspråk används. Ungefär 4 450 stationer har fått namn från 2 750 orter och stationsfilen växte från 2,1 till 3,3 MB. Alla namn är också sökbara.
- **Egen skrift:** appspråk med egen skrift latiniserar inte den skriften i resultaten (kyrilliska för uk/bg/mk/sr, grekiska för el, georgiska för ka, armeniska för hy). Sökningar med kyrilliska, grekiska, georgiska eller armeniska bokstäver translittereras innan de jämförs med stationsdatan (Київ → Kyiv, Београд → Beograd, Θεσσαλονίκη → Thessaloniki, თბილისი → Tbilisi, Երևան → Yerevan).
- **Kända luckor:** orter under 30 000 invånare och stationer vars namn inte börjar med ortens namn visas med lokalt namn. Valutalistan för inmatade priser är oförändrad och MKD saknar kurs.
- **Bygge:** `tools/bundle.py` bakar nu in alla lokala skript (stations.js och lang/*.js) i den färdiga filen.
- **Välkomstruta och infoflik:** välkomstrutan (nycklar wTitle, w1–w4, wOk) visas första gången appen öppnas och sparar `tagresa-welcomed` i localStorage. ⓘ i sidhuvudet öppnar den längre infotexten (iT1–iT13 rubriker, iB1–iB13 text; rader som börjar med "- " blir punkter och *text* blir kursiv). Svensk källtext: `valkomsttext.md` och `infotext.md`. Landslistan i infotexten (saknade tidtabeller) är skriven för hand och måste hållas aktuell.
- **Arabiska** (lang/ar.js, modern standardarabiska med alla sex pluralformer) visas höger till vänster: `dir="rtl"` och logiska CSS-egenskaper (border-inline-start m.m.) speglar layouten. Siffror är latinska (`ar-u-nu-latn`). Pilen i "A → B" visas som ← omgiven av RLM-tecken, så att ordningen läses rätt från höger även när stationsnamnen är latinska. Chevroner (›) blir ‹ och tillbaka-knappen får →. Sökningen tar bort arabiska vokaltecken och slår ihop alif-varianter, ى/ي och ة/ه. Stationsnamnen på arabiska kommer från Wikidata; resultatlistan visar Transitous namn, som för andra språk.

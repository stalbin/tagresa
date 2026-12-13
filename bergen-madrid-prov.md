# Prov: Bergen–Madrid med tåg (13 december 2026)

Första prov inför en egen app för långa internationella tågresor. Inget köptes, ingen inloggning gjordes och inga personuppgifter fylldes i.
Källor: Seat61, operatörernas och EU:s sidor via webbsökning, och sökningar direkt på int.bahn.de med resdatum 10–12 februari 2027.

## 1. Rutten

Rimligaste vägen, cirka 2,5 dygn och 7–11 byten:

| Sträcka | Operatör | Restid / avgångar | Bokas hos |
|---|---|---|---|
| Bergen–Oslo | Vy (Bergensbanen), dagtåg eller nattåg (VY606 23:01–06:27) | cirka 7–7,5 h | vy.no, entur.no |
| Oslo–Göteborg | Vy | cirka 3,5 h, några avgångar per dag (t.ex. 06:11–09:46) | vy.no, Omio |
| Göteborg–Köpenhamn | SJ / Öresundståg | cirka 3–3,5 h | sj.se m.fl. (bahn.de: delvis, se nedan) |
| Köpenhamn–Hamburg | DSB/DB EuroCity via Jylland (inte via Fehmarn) | cirka 5 h, t.ex. 14:13–19:03 | bahn.de, dsb.dk |
| Hamburg–Paris | DB ICE + Eurostar/TGV (dagtid) **eller** European Sleeper (nattåg 3 dagar/vecka från Hamburg-Harburg, framme Paris Nord på förmiddagen) | 7,5–8,5 h på dagen | bahn.de (dag), europeansleeper.eu (natt) |
| Paris–Barcelona | SNCF TGV INOUI (direkt) | cirka 6,5 h | sncf-connect.com, Trainline |
| Barcelona–Madrid | Renfe AVE, Iryo eller Ouigo | cirka 2,5–3,5 h | renfe.com, iryo.eu, ouigo.com, Trainline |

**Alternativ via Stockholm:** Oslo–Stockholm (SJ, cirka 5–6 h) och sedan nattåget Stockholm–Hamburg(–Berlin).
- RDC kör nattåget sedan september 2026, med SJ som försäljningspartner. Avgångar från Stockholm tisdag, torsdag och lördag på eftermiddagen, med ankomst till Hamburg cirka 05:45.
- Bokas på nachtexpress.de. Pris från 44,90 € för en liggplats.
- Snälltåget kör dessutom Stockholm–Berlin på natten via Hamburg.
- Vägen sparar en hotellnatt men ger färre avgångsdagar.

**Ett realistiskt upplägg:**
- **Dag 1:** Bergen–Oslo med dagtåg, övernattning i Oslo. Alternativt nattåget direkt.
- **Dag 2:** Oslo–Göteborg–Köpenhamn–Hamburg. Sedan nattåg Hamburg–Paris eller hotell i Hamburg.
- **Dag 3:** Paris–Barcelona och vidare till Madrid samma kväll, eller övernattning i Barcelona.

bahn.de:s snabbaste förslag var Bergen 08:08 → Madrid 17:26 tredje dagen, 57 h 18 min med 7 byten.

Att känna till:
- **Fehmarnbälttunneln** blir försenad. Vägtunneln öppnar tidigast cirka 2031 och järnvägen ännu senare. Köpenhamn–Hamburg går därför via Jylland och tar cirka 5 h under överskådlig tid.
- **Banarbete 20 mars–2 juli 2027:** buss ersätter tåget mellan Padborg och Köpenhamn. Snälltåget Hamburg–Malmö är då ett alternativ.
- **Ingen direkt Paris–Madrid:** det finns varken direkttåg eller nattåg på sträckan. Renfe har dragit in sitt AVE Barcelona–Paris, men kör fortfarande Barcelona–Lyon och Barcelona/Madrid–Marseille.

## 2. Går det att boka allt på ett ställe? Test på int.bahn.de

| Sökning | Tidtabell | Pris och bokning |
|---|---|---|
| **Bergen–Madrid (hela resan)** | ✅ 57–59 h, 7–11 byten, både dag- och nattalternativ | ❌ ”No price information available” på alla förslag |
| Bergen–Oslo | ✅ | ❌ inget pris |
| Oslo–Göteborg | ✅ | ❌ inget pris |
| Göteborg–Köpenhamn | ✅ | ⚠️ pris bara på 1 av 5 förslag (från 21,72 €) |
| Stockholm–Hamburg | ✅ | ✅ från cirka 56 € |
| Köpenhamn–Hamburg | ✅ | ✅ från 49,99 € |
| Hamburg–Paris | ✅ | ✅ 94,99–198,99 € |
| Paris–Madrid | ✅ (11 h 21 min, 1 byte) | ❌ inget pris |
| Barcelona–Madrid | ✅ | ❌ inget pris |

**Slutsatser:**
- **Tidtabellen:** bahn.de har den bästa reseplaneraren och hittar hela vägen från Bergen till Madrid.
- **Försäljningen:** bahn.de säljer bara ungefär sträckan Göteborg/Stockholm–Köpenhamn–Hamburg–Paris. Norge, Frankrike–Spanien och Spanien inrikes saknar pris.
- **UX-brist:** sökordet ”Bergen” ger först Bergen auf Rügen och Bergen (Oberbay). Norska Bergen kommer på sjätte plats som ”Bergen(N)”. Stavningen ”Goteborg C” ger en gata i München.

**Andra försäljare (enligt källorna, inte testat i dag):**
- **Trainline:** säljer SNCF, Renfe, Iryo och Ouigo bra, och DB, men har sämre täckning i Norden.
- **Omio:** säljer Vy och Snälltåget, men flera källor beskriver resan som flera separata biljetter.
- **SJ:** säljer Skandinavien och nattåget till Hamburg/Berlin, men inte Frankrike och Spanien.
- **Interrail/Eurail:** passet täcker allt, men obligatoriska platsbiljetter behövs på bland annat TGV, AVE, Eurostar och nattåg. De bokas hos varje operatör, och kvoterna för passresenärer är små.
- **European Sleeper:** bokas i praktiken direkt hos operatören. Rail Europe säljer inte deras tåg.

**Var det går sönder:**
1. **Norge (Vy)** saknas i DB:s försäljning.
2. **Gränsen Frankrike–Spanien och spanska tåg** säljs inte av DB. Trainline eller SNCF/Renfe krävs.
3. **Nattågen** (RDC, European Sleeper, Snälltåget) har egna bokningssystem, säljer biljetter i block och har ofta kort bokningshorisont.
4. **Ingen genomgående biljett:** med 3–5 separata biljetter missar man en anslutning på egen risk. Resenärsrättigheterna (förordning 2021/782) gäller bara inom en och samma biljett.
5. **Olika bokningshorisonter:**

   | Försäljare | Bokningen öppnar |
   |---|---|
   | SNCF | cirka 4 månader före |
   | Renfe | 15 dagar–9 månader före |
   | Nattåg | i block |
   | DB | cirka 6 månader före |

   Hela resan går alltså sällan att boka samtidigt.

## 3. API:er och öppna data

**Tidtabeller (bra läge, mest öppet):**
- **Norge, Entur:** NeTEx och GTFS som dagliga dumpar under NLOD-licens, GTFS-RT för realtid, plus ett öppet reseplanerar-API (GraphQL, byggt på OpenTripPlanner).
- **Sverige, Trafiklab:** GTFS Sverige 2 och regionala GTFS-flöden, realtids-API:er och reseplanering via Resrobot. Licens CC-BY.
- **Danmark, Rejseplanen:** GTFS som också täcker gränståg till Tyskland, Sverige och Österrike, plus ett API.
- **Tyskland, DB:** API Marketplace (developers.deutschebahn.com) med Timetables, StaDa med flera. bahn.de:s egna webb-API:er är inofficiella.
- **Frankrike, SNCF:** GTFS, GTFS-RT och NeTEx på transport.data.gouv.fr, plus Navitia-API.
- **Spanien, Renfe:** öppen dataportal och GTFS för AVE/Larga Distancia. Vissa flöden kräver token.
- **Hela Europa:** OpenTripPlanner, Transitous och MOTIS kan kombinera flödena till en europeisk reseplanerare.

**Biljetter (det svåra):**
- **OSDM** (UIC:s Open Sales and Distribution Model) är branschstandarden för att sälja andra operatörers biljetter.
  - DB säljer redan Eurostar, ÖBB, SBB och SNCF via OSDM.
  - DB:s mål är att alla stora grannbanor ska vara anslutna i slutet av 2026. Enligt UIC i juli 2026 var införandet nästan klart.
  - Standarden är i praktiken öppen bara för licensierade återförsäljare och operatörer, med avtal och certifiering per järnväg. En liten app kommer inte att få direkt OSDM-åtkomst i första taget.
- **Grossist-API:er:**
  - Trainline Partner Solutions (Global API: 270+ operatörer, cirka 12 veckors integration).
  - Omio B2B (Meta Search API och Booking API).
  - Travelfusion, Distribusion, Rail Europe och SilverRail.
  - Kräver kommersiellt avtal men är den realistiska vägen till en kassa.
- **EU-förslaget om tågbiljetter (13 maj 2026), COM(2026) 232 och 233:**
  - Dominerande operatörer ska tvingas öppna sin försäljning för tredje part.
  - Genomgående rättigheter ska gälla även vid ”single ticket” över flera operatörer.
  - Förslaget ligger fortfarande hos rådet och parlamentet, och branschorganisationen CER är emot.
  - Om det går igenom förändras läget kraftigt, men först om några år.

## 4. Vad det betyder för en egen app

1. **Planering:** reseplaneraren går att bygga i dag med öppna data (Entur, Trafiklab, Rejseplanen, SNCF, Renfe och DB). Den kan bli bättre än bahn.de:s för just den här typen av resa: nattåg med i sökningen, övernattningsförslag, rimliga marginaler vid byten och sökning som klarar ”Bergen” och ”Goteborg”.
2. **Köp:** det är där luckan finns. Det realistiska första steget är en ”reseplanerare + djuplänkar”:
   - Appen delar upp resan i biljettsegment.
   - Den visar var varje del ska köpas (vy.no, bahn.de, europeansleeper.eu, sncf-connect, renfe/iryo) och när bokningen öppnar.
   - Den djuplänkar med förifyllda sökningar.
3. **Steg två:** affiliate- eller grossistavtal med Trainline eller Omio, så att större delen kan köpas i appen. Norge och nattågen blir troligen fortfarande separata köp.
4. **Mervärde som saknas hos alla i dag:**
   - Bevakning av när bokningen öppnar för varje segment.
   - En samlad ”reseplan” med alla biljetter.
   - Stöd vid missade byten mellan separata biljetter, med hjälp av realtidsdata från GTFS-RT och Entur.
5. **Bevaka:** EU:s biljettförordning och vem som får OSDM-åtkomst. Det avgör om en liten aktör någonsin kan sälja hela resan som en biljett.

## Källor (urval)

- Seat61: Hamburg–Stockholm med sovvagn, Trains from Madrid, Norway (läst 13/12 2026)
- europeansleeper.eu (Paris/Brussels–Hamburg–Berlin)
- nachtzug.net (Bergen–Oslo VY606)
- EU-kommissionen 13/5 2026, ”One journey, one ticket, full rights”; Transport & Environment; CER
- DB i Bundestags lobbyregister och UIC:s nyhetsbrev 10/7 2026 (OSDM)
- developer.entur.no, trafiklab.se, transport.data.gouv.fr, datos.gob.es, mobilitydatabase.org (Rejseplanen GTFS)
- tps.thetrainline.com, omio.com/corporate/omio-b2b
- Femern/Sund & Bælt och heise.de (Fehmarnbälttunneln)
- Egen sökning på int.bahn.de, resdatum 10–12 februari 2027

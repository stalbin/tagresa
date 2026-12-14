# Platsbiljetter för Interrail-resenärer – utredning

Kontrollerat 13 december 2026. Källor: Interrails egna sidor om platsbokning och bolagens egna webbplatser.
Inget har bokats och ingen inloggning eller personuppgift har använts.
Avgifterna nedan är Interrails egna uppgifter, "indicative only and subject to change".

## Kort svar

Det går att låta passläget i Locomotion leda direkt till rätt ställe att boka platsbiljett. Hur det fungerar skiljer sig mellan bolagen:

- **Bästa fallet, testat:** **DB (bahn.de)**. En länk kan öppna DB:s flöde för passinnehavare med sträcka, datum och "Book seat only" ifyllda. Resultatet visar riktiga platsbiljettpriser, till exempel 5,50 € för ICE Berlin–München och 19 € i passinnehavarpris för ICE/TGV Frankfurt–Paris.
- **Ifyllbar länk, inte provad hela vägen:** **European Sleeper** har en länk med passagerartypen "Interrail reservation". Priserna är fasta efter sträcka: Budget 11–21 €, Classic 64–74 € och Comfort Plus Single 159–179 €.
- **Bolagets egen sida, men resenären väljer passet själv:** **SJ** (sträcka och datum fylls i, men resenären lägger själv till periodkortet "Interrail eller Eurail" med passnumret), **Nightjet/ÖBB** (rabatten "Interrail/Eurail - Globalpass") och **LTG Link** (rutan "Turiu Eurail/Interrail pasą").
- **Bara via Interrail eller ombud:** SNCF (TGV, Intercités, OUIGO), Trenitalia (Frecce), Renfe, iryo och Eurostar. Interrails bokningstjänst kräver inloggning och kostar 2 € per person och tåg. SNCB:s b-europe.com/EN/Booking/Pass är ett alternativ för Eurostar, TGV, Lyria, European Sleeper, Nightjet och Frecciarossa, med 4 € i avgift per bokning.
- **Inte möjligt online:** **Portugal** (Alfa Pendular/Intercidades, bara på stationer), **Grekland** (bara på stationer, men gratis), **Finland/VR** (bara per telefon till kundtjänst).

## Per bolag

| Bolag / tåg | Krävs för passinnehavare | Avgift enligt Interrail | Var man bokar online | Kan appen fylla i länken? |
|---|---|---|---|---|
| DB ICE/IC/EC inom Tyskland | Valfri | 5,50 € (2 kl) / 6,90 € (1 kl) | bahn.de, flöde för passinnehavare | **Ja, testat:** `et=PASSZUSCHLAG&ar=true` |
| DB ICE/TGV Tyskland–Frankrike | Obligatorisk, passinnehavarpris | 19 € | bahn.de, flöde för passinnehavare (`ar=false`) | **Ja, testat** |
| Nightjet / EuroNight (ÖBB) | Obligatorisk | sittplats 4,90–24,90 €, liggvagn 19,90–94,90 €, sovvagn upp till 479,90 € per kupé (rörliga priser) | nightjet.com: rabatten "Interrail/Eurail - Globalpass" | Delvis: bara till bokningssidan. DB visar också nattåg, men bara med sittplatspris. |
| European Sleeper | Obligatorisk | 11–21 € (Budget) | booking.europeansleeper.eu | **Ja:** `passengerTypes=44`. Inrikesresor i NL, BE, FR, IT, CH och CZ kan inte bokas. |
| SJ Snabbtåg | Obligatorisk | 6,50 € / 14,40 € | sj.se och SJ-appen | Sträcka och datum ja. Passet väljer resenären själv (kräver passnumret). |
| SJ Regional, Intercity | Valfri på vissa tåg | 3,50 € | sj.se | Som ovan |
| Snälltåget | Obligatorisk | 4,50 € / 13 € | Interrail, telefon | Nej |
| Vy, SJ Norge, Go-Ahead | Visas som valfri, men Interrail råder att alltid boka | 4,30–6 € | Interrail, entur.no | Inte undersökt |
| VR (Finland) | Ej angivet | från 3 € | **Bara per telefon** till VR:s kundtjänst | Nej |
| DSB | Krävs på t.ex. København–Hamburg på sommaren | – | dsb.dk, om passet är köpt hos DSB | Nej |
| SNCF TGV INOUI / Intercités / OUIGO | Obligatorisk | TGV 10–20 €, OUIGO 5–20 € | Interrail, b-europe, SNCF:s kundtjänst | Nej (SNCF Connect gick inte att undersöka automatiskt) |
| Eurostar (även f.d. Thalys) | Obligatorisk, **begränsat antal passplatser** | 27–43 € | Interrail, b-europe | Nej |
| Trenitalia Frecce | Obligatorisk | 10–13 € | Interrail, b-europe, ÖBB, kundtjänst. Trenitalia hänvisar själv till Interrail. | Nej |
| Trenitalia Intercity | Obligatorisk | 3 € | som ovan | Nej |
| Italo | – | – | Interrail gäller inte | – |
| Renfe AVE/Alvia, iryo | Obligatorisk | 6,50–23,50 € | Interrail. Renfe bara per telefon eller på stationer. | Nej |
| CP Alfa Pendular / Intercidades | Obligatorisk | 5 € | **Bara på stationer i Portugal** | Nej |
| PKP EIP | Obligatorisk | 10 € | Interrail, intercity.pl, Polrail | Inte provat |
| PKP EIC/IC/TLK | Rekommenderad | 0,70 € | som ovan | Inte provat |
| ČD SC / IC Praha–Ostrava | Obligatorisk | 2,90–3,60 € | Interrail, cd.cz | Inte provat |
| RegioJet | Obligatorisk | 1,30–2,80 € | regiojet.com | Inte provat |
| MÁV IC | Obligatorisk | 1,70–5 € | Interrail, jegy.mav.hu | Inte provat |
| CFR IR/IC | Obligatorisk | 1,20 € | Interrail, stationer | Nej |
| HŽ | Valfri, obligatorisk på IC Zagreb–Budapest | 1–3,60 € | Interrail (bara internationellt), e-post, stationer | Nej |
| Hellenic Train IC | Obligatorisk, gratis | 0 € | **Bara på stationer** | Nej |
| LTG Link | Obligatorisk på namngivna sträckor | 3–5 € | ltglink.lt och appen | Inte provat |
| SBB IC | Valfri | 4,40 € | Interrail, SBB per telefon | Nej (sbb.ch spärrade automatiska anrop) |
| TGV Lyria | Obligatorisk | 25 € / 35 € | Interrail, b-europe | Nej |

## Förslag för appen

1. **I passläget ersätts biljettlänken** för tåg som kräver platsbiljett. I stället för vanlig biljett visas "Platsbiljett krävs" och en länk till bästa stället att boka:
   - DB-sålda tåg: DB:s flöde för passinnehavare, ifyllt. Priset syns direkt.
   - European Sleeper: ifylld länk med "Interrail reservation".
   - SJ: den vanliga ifyllda länken plus en rad om att välja "Interrail eller Eurail" som periodkort.
   - Nightjet: nightjet.com plus en rad om att välja rabatten "Interrail/Eurail - Globalpass".
   - SNCF, Trenitalia, Renfe, Eurostar och Lyria: Interrails bokningstjänst, med b-europe som alternativ.
   - Portugal, Grekland och VR: texten "Kan inte bokas online: på stationen" respektive "per telefon".
2. **Tåg som inte kräver platsbiljett** får texten "Ingår i passet" och ingen köplänk, med valfri platsbiljett som tillval där det finns, t.ex. DB.
3. **Eurostar:** varna att passplatserna är begränsade och att man bör boka tidigt (som vi redan gör för TGV Frankrike–Spanien).
4. **Avgifterna** visas inte som belopp i appen, eftersom de ändras och ofta är rörliga. Vi hänvisar till priset hos bokningsstället och för DB syns det riktiga priset direkt i länken.

**Inbyggt 13 december 2026:** jämförelserutan på resans sida har nu avsnittet "Boka platsbiljetterna" med en länk eller anvisning per tåg som kräver platsbiljett (funktionen `resWhere` i prototyp/index.html), på alla 35 språk. Punkt 2 (valfri DB-platsbiljett för tåg som inte kräver det) är inte gjord.

Ordning: DB och European Sleeper först (fungerar redan med länk), därefter texterna för SJ, Nightjet, Interrail och stationsbolagen.
Alla nya texter behöver översättas till de 35 språken.

## Inte undersökt eller inte klart

- SNCF Connect, SBB, Eurostar och iryo spärrar automatiska anrop. Deras egna flöden för passinnehavare är inte kontrollerade.
- PKP, ČD, MÁV, RegioJet, Vy/Entur och LTG Link: flödena är inte provade i webbläsaren.
- Om DB:s pris för nattåg verkligen avser Nightjets sittvagn eller bara en anslutande ICE är oklart.
- SJ:s guide för Interrail (sj.se/kundservice/fragor-och-svar/313/eurail) gav serverfel.

## Tillägg 14 december 2026: bara platsbiljett via bahn.de

bahn.de:s bokning för passinnehavare ("Book seat only", `et=PASSZUSCHLAG&ar=true`) prövades för den 16 december på en sträcka per land.
Inget köptes och ingen inloggning användes.

| Sträcka | Tåg | Bara platsbiljett hos bahn.de |
|---|---|---|
| Köpenhamn–Hamburg, Köpenhamn–Aarhus | DSB (IC, ICL), RJ, ECE | **Ja, 5,50 €** (DSB säljer annars bara i sin egen app) |
| Wien–Salzburg | ÖBB IC, RJX | **Ja, 5,50 €** |
| Praha–Brno | ČD IC, RJ | **Ja, 5,50 €** |
| Warszawa–Kraków | PKP EIC | **Ja, 5,50 €**; EIP: nej |
| Zürich–Bern | SBB IC, IR | **Ja, 5,50 €** |
| Budapest–Wien | ÖBB/MÁV RJX, EC | **Ja, 5,50 €** |
| Bratislava–Košice | ZSSK Ex | **Ja, 5,50 €** |
| Zagreb–Split | HŽ IC | **Ja, 5,50 €** |
| Ljubljana–Maribor | SŽ IC | **Ja, 5,50 €** |
| Stockholm–Göteborg | SJ X2000 | Nej |
| Paris–Lyon | TGV, Frecciarossa | Nej |
| Milano–Roma | Frecciarossa | Nej |
| Bryssel–Paris | Eurostar | Nej |
| Bergen–Oslo | Vy | Inga tåg hittades |

**Inbyggt i appen:** i passläget länkar appen till bahn.de för tåg helt inom DE, DK, AT, CZ, CH, LI, SK, HR, SI, HU och PL (utom PKP EIP, RegioJet och Leo Express).
Fjärrtåg utan krav på platsbiljett i de länderna visas som "Frivillig platsbiljett" med samma länk (punkt 2 i förslagen ovan).
För SNCF, Trenitalia, Eurostar och Lyria visas Interrail och b-europe som två likvärdiga knappar, utan avgiftsuppgifter.

### Fler prov samma dag

| Vad | Resultat |
|---|---|
| bahn.de, Helsingfors–Tammerfors | **Ja, 5,50 €** för VR:s IC-tåg; inte för Pendolino (S) |
| bahn.de, Budapest-Keleti–Szeged (MÁV inrikes) | Nej, "No price information available" (MÁV IC kräver platsbiljett) |
| bahn.de, Aten–Thessaloniki | Inga tåg hittades |
| bahn.de, Lissabon–Porto | Nej |
| PKP EIP | PKP:s egna anvisningar: logga in på ebilet.intercity.pl eller i PKP:s app, lägg till passet under "Season tickets" och välj det vid sökningen. Kräver inloggning, så inte prövat hela vägen. |
| MÁV, jegy.mav.hu | Cookierutan måste godkännas först, så inte prövat. Enligt resenärsforum finns valet "I only need seat reservation" eller rabatten "Bérlet (pl. InterRail)"; ingen officiell bekräftelse hittades. |
| RegioJet | Interrails sidor: platsbiljett krävs, 30 % rabatt för passinnehavare inrikes; Interrails tjänst bokar bara 1 klass. regiojet.com:s eget flöde inte bekräftat. |
| Vy/Entur | Inga uppgifter om platsbiljett för pass hittades. |
| HŽ | Interrail: inrikes IC bara på stationen, men bahn.de säljer platsbiljett för HŽ IC (se ovan). |

Inbyggt: VR:s IC-tåg via bahn.de, Ungern bara tillsammans med ett annat land, PKP EIP till ebilet.intercity.pl med anvisning om periodbiljetten.
PKP IC hos bahn.de: **ja, 5,50 €** (IC 13100, IC 103); Leo Express: nej. EIP räknas nu som "krävs".
Inte prövat: DSB:s app.

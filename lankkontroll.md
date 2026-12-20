# Kontroll av köplänkarna per tågbolag

Kontrollerat 14 december 2026. Länkarna kommer från riktiga sökningar i prototypen för den 18 december 2026, och varje länk är öppnad i webbläsaren.
Inget har köpts, ingen inloggning har gjorts och inga cookierutor har godkänts.

Förklaring: **Ja** = fylls i, **Nej** = fylls inte i, **–** = går inte att kontrollera.

## Länkar som fyller i sökningen

| Bolag / länk | Exempel | Från | Till | Datum | Tid | Anmärkning |
|---|---|---|---|---|---|---|
| DB (bahn.de) | Berlin–München | Ja | Ja | Ja | **Ja** | Listan börjar på avgången, med pris |
| SBB (även Österrike, Italiens Frecce, Liechtenstein) | Zürich–Bern, Wien–Salzburg, Roma–Firenze | Ja | Ja | Ja | **Ja** | |
| NS | Amsterdam–Utrecht | Ja | Ja | Ja | **Ja** | Visar även några tidigare avgångar |
| Rejseplanen (DSB) | København–Aarhus | Ja | Ja | Ja | **Ja** | |
| PKP Intercity | Warszawa–Kraków | Ja | Ja | Ja | **Ja** | Med pris |
| IDOS (ČD, RegioJet) | Praha–Brno | Ja | Ja | Ja | **Ja** | Cookieruta först |
| cp.sk (ZSSK) | Bratislava–Košice | Ja | Ja | Ja | **Ja** | Cookieruta först |
| National Rail | London–Edinburgh | Ja | Ja | Ja | **Ja** | |
| Vy | Oslo–Bergen | Ja | Ja | Ja | **Ja** | Listan börjar tio minuter före avgången |
| Irish Rail | Dublin–Cork | Ja | Ja | Ja | **Ja** | |
| Hellenic Train | Athen–Thessaloniki | Ja | Ja | Ja | Timme | Bara timmen skickas med |
| South Caucasus Railway | Jerevan–Gjumri | Ja | Ja | Ja | **Ja (rättat)** | Listan börjar nu tio minuter före avgången |
| SJ | Stockholm–Göteborg | Ja | Ja | Ja | Nej | Rättat 14 dec: SJ:s exakta stationsnamn. Hela dagen visas. |
| Eurostar | Paris–London | Ja | Ja | Ja | Nej | Hela dagen visas |
| Renfe | Madrid–Barcelona | Ja | Ja | Ja | Nej | Hela dagen visas, med pris |
| MÁV | Budapest–Szeged | Ja | Ja | Ja | Nej | En dold parameter för tid finns i MÁV:s kod, men den kunde inte verifieras bakom cookierutan |
| VR (Finland) | Helsingfors–Tammerfors | Ja | Ja | Ja | Nej | `outboundTime` ignoreras |
| LTG Link | Vilnius–Kaunas, Riga–Daugavpils | Ja | Ja | Ja | Nej | |
| Georgian Railway | Tbilisi–Batumi | Ja | Ja | Ja | Nej | Bara två tåg om dagen |
| ŽPCG | Bar–Podgorica | Ja | Ja | Ja | Nej | Tidtabell med köpknapp per tåg |
| BDŽ | Sofia–Plovdiv | Ja | Ja | Ja | Nej | Tidtabell, inte biljettköp |
| CFR Călători | București–Brașov | Ja | Ja | Ja | Nej | Robotkontroll först |
| SŽ (Slovenien) | Ljubljana–Maribor | – | – | – | Nej | Cloudflare stoppar automatiska besök. Rättat 14 dec: används nu för alla tåg inom Slovenien (förut gick länken till oebb.at). |
| SNCF Connect | Paris–Lyon | Ja | Ja | Nej | Nej | Bara en sida per sträcka med lägsta pris per dag |

## Bolag utan ifylld sökning

De här bolagen tar inte emot sökningar i adressen, så länken går till startsidan. Avgångstiden står vid knappen i appen.

CP (Portugal), Elron (Estland), SNCB (Belgien), Trenitalia (utom Frecce, som går via SBB), HŽ (Kroatien), TCDD (Turkiet),
Ukrzaliznytsia, ŽFBiH, MŽT, Trainkos, ADY och VR:s svenska sajt.

## Rättat i samband med kontrollen

1. **Paris RER** (t.ex. Gare du Nord–Gare de Lyon) räknades som ett SNCF-tåg och gav länken `sncf-connect.com/train/trajet/paris/paris`. Nu räknas RER och Transilien som lokaltrafik.
2. **Slovenien:** Transitous anger ibland ÖBB som bolag för Ljubljana–Maribor. Länken gick då till oebb.at utan sökning. Nu används SŽ:s tidtabell för alla tåg inom Slovenien.
3. **South Caucasus Railway:** listan börjar nu strax före avgången i stället för vid midnatt.

## Inte kontrollerat

- Zagreb–Split gav inga resor hos Transitous, så HŽ:s länk prövades inte.
- Ferotrafic (Rumänien) har en parameter för minut på dygnet (`MinutesInDay`), men ingen Ferotrafic-resa ingick i proven.
- Paris–Lyon med Trenitalias Frecciarossa går till trenitalia.com utan ifylld sökning.

## Språk i länkarna (14 december 2026)

Länken öppnar bolagets sajt på användarens språk om sajten har det, annars på engelska. Kontrollerat i webbläsaren:

| Bolag | Språk som används | Hur |
|---|---|---|
| DB | de (bahn.de), en, fr, it, nl, pl, cs, da, es | int.bahn.de/{språk}/… |
| SJ | sv, annars en | sj.se/en/search-journey/choose-journey/… |
| SBB | de, fr, it, en | sbb.ch/{språk}?… |
| Eurostar | fr, nl, de, annars en | search/fr-fr, nl-nl, de-de, uk-en |
| NS | nl, annars en | ns.nl/en/journeyplanner/ |
| Rejseplanen | da, de, en | query.exe/mn, dn, en |
| IDOS | cs, de, sk, en | idos.cz/{språk}/… |
| cp.sk | sk, de, en | cp.sk/{språk}/… |
| VR | fi, sv, en | olika sökvägar per språk |
| LTG Link | lt, annars en | `&lang=en` |
| Vy | nb, annars en | vy.no/en/see-travel-suggestions |
| Hellenic Train | el, annars en | `lang=el` |
| Georgian Railway | ka, annars en | gr.com.ge/ka/… |
| ŽPCG | sr, bs, hr får /me, annars en | zpcg.me/en/timetable |
| BDŽ | bg, annars en | razpisanie.bdz.bg/bg/… |
| SNCF Connect | fr, de, es, annars en | /en-en/train/route/… (it och nl översätter stadsnamnen i adressen, så de får engelska) |
| PKP, MÁV | pl/hu, annars `lang=en` | sajterna visade engelska i provet, men de kan också följa webbläsarens språk |

Oförändrat: Renfe (sajten stannade på spanska trots språkparameter), SŽ (spärrar automatiska besök), CFR och Ferotrafic (alltid engelska), National Rail och Irish Rail (engelska).
Startsidorna (ÖBB, Trenitalia, Italo, SNCB, ČD, DSB, CP, Elron m.fl.) går till engelsk version om användarens språk inte är bolagets eget.

## Färjor (14 december 2026)

**Färjor i sökningen.** `FERRY` ingår nu i sökningen hos Transitous. Färjeben får ⛴️, räknas inte som nattåg och ingår inte i Interrail-passets resdagar.
En resa med färja visas bara om den är högst 25 % längre än den snabbaste resan.
I praktiken ger det färjor främst i Norge (Hurtigruten, Bodø–Lofoten). Viking Line Stockholm–Åbo finns hos Transitous men väljs inte i vanliga sökningar mellan stationer, troligen för att terminalerna saknar gångväg till stationerna.

**Tips om färjelinjer.** En lista med 133 linjer och 28 rederier (Finnlines Malmö–Świnoujście tillagd 20 dec; Göteborgs två Stena-linjer var av misstag bortkommenterade lokalt och är återställda) visas under resultaten när omvägen via hamnarna är högst 30 % längre än fågelvägen.
Öhamnar (Rønne, Palma, Bastia, Olbia, Porto Torres) visas bara när resan börjar eller slutar nära ön.
Rederiernas startsidor svarade vid kontrollen. TT-Line, Viking Line (utom .se) och Baleària stoppar automatiska besök, så där används bara startsidan.
I pass-läget länkar rutan till Interrails förmåner (interrail.com/en/interrail-passes/deals).

| Sökning | Linjer som visas |
|---|---|
| Stockholm–Berlin | Ystad–Świnoujście, Trelleborg–Świnoujście, Trelleborg–Rostock, Gedser–Rostock |
| London–Amsterdam | Harwich–Hoek van Holland, Dover–Dunkerque, Dover–Calais |
| Paris–London | Dieppe–Newhaven, Calais–Dover, Dunkerque–Dover |
| Oslo–Kiel | Oslo–Frederikshavn, Oslo–Kiel, Langesund–Hirtshals, Göteborg–Kiel |
| München–Wien | inga |

**Buss till hamnen (20 december 2026).** Transitous saknar de stora internationella färjorna (bl.a. Scandlines Gedser–Rostock och Rødby–Puttgarden, Finnlines Malmö–Travemünde och TT-Lines linjer från Trelleborg), så bussar ger inga färjeresor i sökningen.
I stället har färjerutan länkar som "Från Nykøbing Falster St. till hamnen i Gedser". De hämtar samma dags bussar, spårvagnar och lokaltåg mellan stationen och terminalen när man klickar.
Hamnar med länk (26): Malmö (buss 35 till hållplatsen Norra Hamnen Verkö vid Finnlines terminal), Gedser, Rødby, Puttgarden, Rostock, Świnoujście (från Centrum, där tågen från Tyskland stannar), Karlskrona, Karlshamn, Kapellskär, Naantali, Langesund, Göteborg, Stockholm (Stadsgården för Viking Line, Värtahamnen för Tallink Silja, Frihamnen för Riga), Helsingfors, Riga, Oslo, Dover, Calais, Caen, Hull, Newcastle, Amsterdam (IJmuiden), Belfast, Cairnryan, Cherbourg och Plymouth.
Umeå (Holmsund) och Vasa: bussen finns inte i Transitous, så länken går till Wasalines sidor om anslutningsbussen (förbokad buss från Ålidhem och centrum i Umeå; Wasabus linje 13 från Resecentrum i Vasa).
DFDS (20 dec 2026): Kiel Ostuferhafen (buss 11/X60 från Kiel Hbf), Klaipėda (buss 1/3/9), Köpenhamn Dampfærgevej (S-tåg/metro), Oslo Vippetangen (buss 60 till hållplatsen Vippetangen vid terminalen, 11 min, eller promenad cirka 17 min; även för Stena), Dieppe (buss T/1). Color Line i Oslo går från Hjortneskaia (buss 31). Paldiski har ingen kollektivtrafik till hamnen i Transitous; Newhaven Harbour har eget tåg.
Stena Line (20 dec 2026): Göteborg har två terminaler, Masthugget/Danmarksterminalen för Frederikshavn (spårvagn 1/11, cirka 18 min) och Majnabbe/Tysklandsterminalen för Kiel (spårvagn 3/9, cirka 25 min). Gdynia (buss från Gdynia Główna), Dublin Port (buss 53/853 från Connolly), Liverpool Twelve Quays i Birkenhead (Wirral-tåg från Lime Street plus promenad), Trelleborg, Frederikshavn och Nynäshamn (gångavstånd). Harwich, Hoek van Holland, Holyhead, Fishguard och Rosslare har tåg ända fram; Kiel Schwedenkai ligger vid Hbf. Ventspils saknar tågstation.
Storbritannien och Irland (20 dec 2026): bara linjer som tar fotgängare. Borttaget: Portsmouth–Le Havre och Poole–Cherbourg (nedlagda hösten 2026), P&O Liverpool–Dublin (nedlagd), DFDS och Irish Ferries på Dover–Calais samt DFDS Dover–Dunkerque (inga fotgängare), Stena Rosslare–Cherbourg. Tillagt: Brittany Portsmouth–Cherbourg, Plymouth–Santander, Cork (Ringaskiddy)–Roscoff, Rosslare–Bilbao; Steam Packet till Douglas från Heysham, Liverpool, Larne och Dublin; Kanalöarna (Condor till Guernsey, DFDS till Jersey). Hamnbussar: Cork 225, Liverpool Pier Head (Wirral-tåg), Portsmouth (buss 8/X4/PR1), Roscoff (buss 29 från Morlaix). Ej tillagt: DFDS Rosslare–Dunkerque (inga fotgängare), Hibernia Cork–Boulogne (nedlagd 26 nov 2026).
Västra Medelhavet (20 dec 2026): Korsika från Marseille (Corsica Linea, La Méridionale), Toulon, Nice, Savona, Genua och Piombino; Bonifacio–Santa Teresa; Sardinien från Genua, Civitavecchia, Neapel och Palermo; Sicilien från Civitavecchia, Salerno och Livorno; Pozzallo–Valletta; Tunisien, Algeriet och Marocko; fler Balearlinjer; Ancona–Zadar. Rättat: GNV på Palma-linjerna, Grimaldi i stället för GNV på Civitavecchia–Olbia, Grimaldi i stället för Tirrenia på Napoli–Palermo, SNAV på Ancona–Split. Hamnbussar: Marseille (metro M2 + tåg/buss), Toulon, Nice (spårvagn), Algeciras. Korsika saknar stationer i appens data, så de linjerna syns först om korsikanska stationer läggs till. Ny regel: en färja föreslås bara om resan börjar närmare avgångshamnen och slutar närmare ankomsthamnen.
Grekland och Albanien (20 dec 2026): Venedig (Fusina)–Igoumenitsa/Patras, Bari/Ancona–Durrës; Minoan kör inte Ancona–Patras. Italienska stadsbussar till hamnarna saknas i Transitous.
När en sökt resa innehåller en färja (t.ex. Tallinn–Helsingfors) visas busslänken under färjesträckan för den hamn med känd buss som ligger inom 3 km från kajen; listan rullar till tiden efter ankomsten (eller cirka 3 timmar före avgången). Om Transitous bara föreslår promenad visar appen gångtiden. Listan visar alla avgångar under resdagen (lokal tid) i en rullbar ruta; frågan görs utan linjegeometri (detailedLegs=false) så att svaret blir mindre (Göteborg C–Masthugget cirka 2,6 MB, Gedser cirka 0,3 MB).
Utan länk, eftersom Transitous inte hittar någon kollektivtrafik till terminalen: Paldiski, Gdańsk, Dunkerque och Rotterdam (Europoort).

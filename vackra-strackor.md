# Vackra sträckor (14 december 2026)

Önskemål från en medlem i Facebookgruppen Tågsemester. Appen markerar 45 kända vackra eller turistiska sträckor (listan SCENIC i prototyp/index.html).

**Så fungerar det.** Varje sträcka anges med två eller tre stationer längs banan.
En resa räknas när linjedragningen för dess tåg hos Transitous går inom 3 km från alla punkterna (Lötschberg 1,5 km).
Därför räknas inte tåg genom bastunnlarna (Gotthard, Lötschberg) eller på nybyggda höghastighetsbanor (Köln–Frankfurt) som den gamla bergsbanan.

**I appen.** Resultatlistan visar en grön etikett med sträckans namn, till exempel "🏞️ Bergensbanen".
Resvyn visar "Vacker sträcka" under tåget med typ (berg, kust och hav, floddal, sjöar).
Vid Oberalp och Bernina står att panoramatågen Glacier Express och Bernina Express kräver platsbiljett och kostar extra, men att vanliga tåg på samma bana inte gör det.

## Prov med riktiga sökningar (17 december)

| Sökning | Markering |
|---|---|
| Bergen–Oslo | Bergensbanen |
| Kiruna–Narvik | Ofotbanen |
| Chur–Tirano | Albulabahn + Berninabahn (med Bernina Express-raden) |
| München Hbf–Verona Porta Nuova | Brennerbahn |
| Montreux–Zweisimmen | GoldenPass |
| Wien–Graz | Semmeringbahn |
| Zürich–Innsbruck | Arlbergbahn |
| Salzburg–Villach | Tauernbahn |
| Praha–Dresden | Elbtal |
| Glasgow–Fort William | West Highland Line |
| Leeds–Carlisle | Settle–Carlisle (bara tåg som går den vägen) |
| Genova–La Spezia | Cinque Terre |
| Lausanne–Brig | Lavaux |
| Köln–Mainz | Mittelrheintal för tåg längs Rhen, inget för ICE på nya banan |
| Kandersteg–Brig | Lötschberg-Bergstrecke |
| Zürich–Milano, Bern–Brig | inget (bastunnlar), som det ska vara |


En sträcka får delas på flera tåg i samma resa (Brenner: Innsbruck–Brennero och Brennero–Fortezza). Sträckan visas vid det första tåget som går längs den.

## Alla sträckor provade (14 december 2026)

Varje sträcka söktes mellan sina två ändstationer hos Transitous den 17 december.

- **Markeras rätt (43 av 45):** alla utom Inlandsbanan och Lika, som inte gick att prova. Flera stationslägen rättades (bland andra Hallstatt, Balaton, Train Jaune, Elbtal och Kolašin) och två stationsnamn (Mo i Rana stasjon, Bingen (Rhein) Hbf).
- **Brenner** markerades inte först, eftersom resan delas vid Brennero. Rättat med matchning över hela resan.
- **Inlandsbanan:** ingen trafik i december (sommartrafik). Kunde inte provas.
- **Kyle Line:** Achnasheen–Kyle gav inga resor, men Inverness–Kyle markeras rätt.
- **Lika (Zagreb–Split):** Transitous har inga tåg Zagreb–Split. Finns kvar för markering men föreslås inte som via-väg.
- **Borttagna:** Wachau (Spitz saknas, sommartrafik) och Vinschgaubahn (Mals har bara buss hos Transitous, banan byggs om).

## Önskemålet "Vackra sträckor"

Nytt val under Önskemål på söksidan. Resor längs en vacker sträcka räknas som bäst.
Appen väljer bara bland resorna Transitous ger. Köln–Mainz: med "Nattåg är okej" blev ICE på nya banan bäst (1 h 43 min), med "Vackra sträckor" ett tåg längs Rhen (1 h 45 min).

## Vackrare vägar (via-sökning)

Under resultaten föreslås upp till tre vackra sträckor som inte finns bland resorna men ligger nära, när omvägen via sträckans ändar är högst 40 % längre än fågelvägen.
Knappen söker om resan via sträckans två ändstationer (Transitous parameter `via`, kommaseparerad; en upprepad parameter räknar bara den första).
Överst står "Via Gotthard-Bergstrecke · Visa vanliga resor".

| Sökning | Förslag | Efter klick |
|---|---|---|
| Zürich–Milano | Gotthard-Bergstrecke, Oberalp, Brünigbahn | Gotthard: alla resor över bergsbanan (snabbaste 5 h 46 min) |
| München–Zürich | Arlbergbahn, Karwendelbahn | ej provat |

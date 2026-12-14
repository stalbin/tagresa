# Alternativ när ett tåg är fullbokat (14 december 2026)

Önskemål från en medlem i Facebookgruppen Tågsemester. Appen vet inte vilka tåg som är fullbokade, eftersom bolagen inte lämnar ut det. Resenären talar om det själv.

**I resvyn** har varje tåg (inte lokaltrafik eller färja) en hopfällbar rad "Fullbokat? Visa alternativ". Öppnad visar den:

1. **Andra direkta tåg på samma delsträcka samma dag**, hämtade från Transitous med `maxTransfers=0`.
   - De börjar efter föregående tågs ankomst plus vald bytestid, och för första tåget även upp till sex timmar tidigare.
   - Samma tåg från två tidtabellskällor (t.ex. Öresundståg från Skånetrafiken och Rejseplanen) slås ihop efter avgångstid.
   - ✅ "hinner till nästa tåg" när tåget kommer fram minst bytestiden före nästa tåg i resan. Annars ⚠️ "kräver senare anslutningar".
2. **Knappen "Sök resor utan det här tåget"**. Den söker om hela resan med fler resultat (10) och tar bort resor med just det tåget. Blir färre än fyra kvar hämtas upp till två sidor till (`pageCursor`).
   Överst står "Utan 05:21 519 · Visa alla resor". Ett tåg känns igen på tripId eller på samma avgångstid och tågnummer, eftersom samma tåg kan ha olika id i olika källor.

Transitous har också `numLegAlternatives`, men de alternativen tar ingen hänsyn till resten av resan (t.ex. nattåget 22:16 som alternativ till ett morgontåg), så appen använder egna sökningar.

## Prov (Stockholm–Hamburg, 17 december, bytestid 60 min)

| Delsträcka | Resultat |
|---|---|
| Stockholm–Malmö (första tåget, 519) | Åtta senare tåg (SJ och Snälltåget), alla "kräver senare anslutningar" |
| Malmö–København (1057) | 11:20 hinner till nästa tåg; senare tåg kräver senare anslutningar |
| Ringsted–Hamburg (sista tåget) | 16:44 hinner (inget tåg efter) |
| Sök utan 519 | 7 resor, ingen med tåg 519; "Visa alla resor" ger tillbaka den |

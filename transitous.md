# Transitous – undersökning (13 dec 2026)

## Vad det är
Transitous är en gemenskapsdriven, fri reseplanerare för hela Europa (och mer) byggd på MOTIS 2. Den samlar öppna tidtabeller (GTFS/NeTEx), i vissa fall realtid, och erbjuder ett öppet API på `https://api.transitous.org/api/`.

## Villkor (transitous.org/api)
- Får användas av projekt som är **öppen källkod**, **icke-kommersiella** och **snåla med resurser**.
- "Commercial use is not allowed", på grund av datakällornas licenser och resursprioritering. Välgörenhetsorganisationer kan be om undantag.
- Mer än cirka 720 `/plan`-anrop per dygn kräver kontakt med projektet.
- User-Agent ska innehålla appnamn, version och kontakt (mejl eller webbplats). I webbläsare räcker Referer.
- Attribution krävs, med länk till https://transitous.org/sources/ och OpenStreetMap.
- Staging får inte användas av appar.

**Slutsats:** en app med affiliate-provision från Omio, Trainline eller Interrail är kommersiell. Transitous publika API får alltså **inte** användas i den skarpa appen. Det går bra att använda i prototypen för egen testning och utvärdering, med låg volym.

## Test: Bergen → Madrid, 16 dec 2026 (gjort i webbläsaren på api.transitous.org)
**Utan lägesfilter** föreslog den flyg Bergen–Oslo, FlixBus via Köpenhamn och Berlin, TGV och sedan buss till Madrid, med cirka 45–47 timmars restid. För en tågapp måste lägena alltså filtreras.

**Med `transitModes=RAIL,SUBWAY,TRAM`** blev svaret rimligt. Alla tider är UTC.

| Sträcka | Tåg | Avgång | Ankomst |
|---|---|---|---|
| Bergen–Oslo | Vy (nattåg F4) | 16/12 22:01 | 17/12 05:27 |
| Oslo–Göteborg | Vy RE20 | 07:14 | 10:46 |
| Göteborg–Malmö | Skånetrafiken | 10:55 | 13:48 |
| Malmö–Hamburg | Snälltåget | 14:55 | 20:55 |
| Hamburg–Köln | DB ICE | 21:20 | 18/12 02:05 |
| Köln–Bryssel | Eurostar | 05:39 | 07:35 |
| Bryssel–Lyon | SNCF TGV | 09:17 | 13:00 |
| Lyon–Barcelona | Renfe AVE | 13:35 | 18:23 |
| Barcelona–Madrid | Renfe AVE | 18:25 | 21:27 |

Total restid är cirka 47 timmar med 8 byten. Ett alternativ gick via ÖBB Nightjet Hamburg–Basel och sedan Mulhouse, Montpellier och Portbou.

### Iakttagelser
- **Bra:** hela kedjan Norge–Sverige–Tyskland–Belgien–Frankrike–Spanien hittas i ett och samma anrop, inklusive nattåg (Vy, ÖBB) och gränsöverskridande AVE.
- **Bytestiden är orimligt kort:** 2 minuter i Barcelona-Sants mellan två AVE. Appen behöver egna minsta bytestider för långdistans och för byte mellan bolag.
- **Kvalitetsranking saknas:** svaret väljer inte självklart de bästa nattågen (SJ/RDC Stockholm–Hamburg eller European Sleeper) och har ett väntetidsglapp i Köln från 02:05 till 05:39. Appen behöver egen efterbehandling: nattåg först, färre byten, rimliga övernattningar.
- **Geokodning fungerar:** "Bergen stasjon" ger Entur-id och "Madrid Puerta de Atocha" ger Renfe-id.
- **Täckningsluckor:** Iryo syns inte och OUIGO España är inaktuell (senast uppdaterad 2 juli). Svenska data kommer via Trafiklab.

## Teknik
- **API:** MOTIS 2 (`/api/v5/plan`, `/api/v1/geocode`). OpenAPI-specifikation finns.
- **Klient:** `motis-ktor-client` (Kotlin Multiplatform, Apache-2.0) passar en Compose Multiplatform-app.
- **Egen drift:** källdatasetet kan laddas ner, så vi kan köra MOTIS på egen server. Då gäller varje källas licens för sig, till exempel att DELFI (DE) är CC-BY-4.0 och European Sleeper ODbL, medan andra kan ha egna villkor. Det kräver en licensgenomgång per källa före kommersiell användning, plus serverkostnad (Europa-MOTIS behöver gott om RAM).

## Rekommendation
1. **Nu (prototyp):** testa enstaka sökningar manuellt via Transitous webbgränssnitt, utan automatiserade anrop från appen.
2. **Skarp app:** kör egen MOTIS med samma typ av öppna data, efter licensgenomgång. Alternativt: fråga Transitous om villkor för affiliate-finansierade appar, eller välj en kommersiell tidtabellsleverantör.
3. **Oavsett väg:** lägg till appens egna regler ovanpå: lägesfilter (tåg), minsta bytestider, nattågspreferens och rangordning.

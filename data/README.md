# Källdata

Källdatan checkas inte in. Den laddas ner eller hämtas lokalt och används av `tools/build_stations.py`, som bygger `prototyp/stations.js`.

| Mapp | Innehåll | Källa | Licens |
|---|---|---|---|
| `raw/stations.csv` | Europas stationer | [trainline-eu/stations](https://github.com/trainline-eu/stations) | ODbL 1.0 |
| `wikidata/stader.json` | Ortnamn på appens språk | Wikidata via QLever, `tools/hamta_stadsnamn.py` | CC0 |
| `se/stationer.json` | Svenska järnvägsstationer som saknas hos Trainline | Wikidata via QLever, `tools/hamta_se_stationer.py` | CC0 |
| `tcdd/` | Turkiska stationer | tcdd-gtfs | MIT |
| `ge/`, `am/` | Georgien, Armenien, Azerbajdzjan | Georgian Railway, South Caucasus Railway (GTFS) | se respektive källa (am-railway: ODbL) |
| `bdz/` | Bulgariska stationskoder | BDŽ | används för länkar |
| `ecb/` | Växelkurser | ECB och centralbanker, `tools/kurser.py` | |

`prototyp/stations.js` är en bearbetning av Trainlines data och omfattas därför av ODbL 1.0.

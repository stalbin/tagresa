# MOTIS på egen server – resurser och pris (13 dec 2026)

## Hur tung är MOTIS?
MOTIS 2 publicerar inga officiella krav på RAM, disk eller CPU. Projektet säger bara att det är byggt för "låg minnesanvändning" och att en hel planet går att köra på "överkomlig hårdvara". De bästa konkreta siffrorna kommer från Transitous, som kör MOTIS för hela sin täckning (Europa och mer, alla trafikslag, gator från OSM):

| Maskin | RAM | Disk | Roll |
|---|---|---|---|
| Rotserver "crunchy" | 190 GB | ~1 TB NVMe | skarpa API:et (MOTIS 2) |
| VM "vm-motis" | 70 GB | 1 TB SATA | staging-API |
| VM "vm-motis-import" | 1 GB | 20 GB | webbgränssnitt för import |
| Universitetsserver | 400 GB | – | bara OSM-importen |

Källa: Transitous wiki, sidan "Hardware Resources" (senast ändrad 16 apr 2026). Transitous kör importen dagligen och hämtar realtidsdata varje minut. Själva tidtabellsimporten tar "ungefär en halvtimme även på kraftfull hårdvara".

Äldre anteckningar från Transitous säger att en import av sex länder klarades på högst 64 GB RAM. Ett försök att importera hela Europas OSM-gatunät misslyckades däremot även med 100 GB RAM.

## Vad vår app behöver
Vi behöver mycket mindre än Transitous:
- **Bara tåg.** Vi tar med fjärrtåg, nattåg och regionaltåg, men inte stadsbussar, spårvagnar eller flyg. Det är den stora besparingen, eftersom lokaltrafiken står för merparten av alla hållplatser och turer.
- **Inget, eller ett begränsat, gatunät.** Resan går station till station, så vi behöver inte gångvägar från dörren. OSM-steget är det som drar mest minne och kan antagligen hoppas över eller begränsas till gångavstånd kring stationer.
- **Låg trafik i början.** Några tusen sökningar per dag är lätt för en server.

**Uppskattning (inte testad):** Europa med bara tåg och utan fullt gatunät ryms troligen i **32–64 GB RAM** och några hundra GB disk. Det här måste bekräftas med en provimport.

## Pris (Hetzner, exkl. moms, 13 dec 2026)
| Alternativ | CPU | RAM | Disk | Per månad | Startavgift |
|---|---|---|---|---|---|
| Hetzner AX42 (dedikerad) | 8 kärnor Ryzen 7 PRO | 64 GB | 2×512 GB NVMe | 99 € | 49 € |
| Hetzner EX63 (dedikerad) | 20 kärnor Core Ultra 7 | 64 GB | 2×1 TB NVMe | 149 € | 74 € |
| Hetzner AX102 (dedikerad) | 16 kärnor Ryzen 9 | 128 GB | 2×1,92 TB NVMe | 259 € | 129 € |
| Hetzner serverauktion, begagnad | i7-6700 | 64 GB | 2×4 TB HDD | ca 87 € | 0 |
| Hetzner serverauktion, begagnad | Xeon E5-1650v3 | 128 GB | 2×2 TB HDD | ca 128 € | 0 |
| Hetzner Cloud CCX33 | 8 vCPU | 32 GB | 240 GB | ca 118 € (Helsingfors) | 0 |
| Hetzner Cloud CCX43 | 16 vCPU | 64 GB | 360 GB | ca 235 € (Helsingfors) | 0 |

Som privatperson i Sverige tillkommer 25 % moms. Med företag och momsregistrering gäller omvänd skattskyldighet. OVH och Scaleway kontrollerades inte färdigt.

**Rimlig start:** AX42 för cirka 99 €/månad (≈124 € med moms), alltså ungefär 1 400 kr/månad. Uppgradering till 128 GB vid behov kostar cirka 259 €/månad. Cloud är dyrare per GB RAM men kan köras några timmar för en provimport och sedan raderas, då man betalar per timme.

## Andra kostnader och arbete
- **Daglig import** av tidtabeller från Entur, Trafiklab, DELFI, SNCF, Renfe med flera. Kan köras på samma maskin på natten.
- **Licensgenomgång per datakälla** för kommersiell användning, inklusive krav på attribution.
- **Drift:** uppdateringar, övervakning och säkerhetskopiering. Hetzner sköter bara hårdvaran.
- **Egen logik ovanpå:** minsta bytestider, nattågspreferens och rangordning.

## Nästa steg
1. Gör en provimport av enbart tåg för några länder på en Hetzner Cloud-maskin per timme (några euro), mät RAM och disk och radera sedan maskinen.
2. Välj servernivå utifrån mätningen.

Källor: github.com/motis-project/motis, github.com/public-transport/transitous/wiki/Hardware-Resources, transitous.org/doc, hetzner.com/dedicated-rootserver, hetzner.com/sb, hetzner.com/cloud.

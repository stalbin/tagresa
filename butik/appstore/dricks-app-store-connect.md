# Dricksknappen i iOS-appen – det här görs i App Store Connect

Appen visar dricksknapparna under ⓘ → "Om projektet" först när produkterna nedan finns och är godkända.
Innan dess syns ingenting, så appen fungerar som förut.

## 1. Avtal, bank och skatt (en gång)
- **Business → Agreements**: godkänn **Paid Apps Agreement**.
- Fyll i **bankuppgifter** och **skatteformulär** (W-8BEN för Sverige).
- Valfritt men rekommenderat: ansök om **App Store Small Business Program** (Apple tar då 15 % i stället för 30 %).

## 2. Tre köp i appen
**Apps → Locomotion → Monetization → In-App Purchases → +**, typ **Consumable** (förbrukningsbar), tre gånger:

| Product ID (måste vara exakt så här) | Reference Name | Pris (bas Finland) |
|---|---|---|
| `com.claraverba.tagresa.tip.small`  | Liten dricks  | 0,99 € |
| `com.claraverba.tagresa.tip.medium` | Mellan dricks | 1,99 € |
| `com.claraverba.tagresa.tip.large`  | Stor dricks   | 4,99 € |

För varje köp:
- **Price Schedule**: välj **Finland (EUR)** som bas (base storefront). Finns exakt 1,00 € som nivå går det också bra för den lilla. Apple räknar automatiskt om till varje lands valuta och prisnivå (euro, złoty, pund osv.), och appen visar priset så som App Store visar det i användarens land.
- **App Store Localization**: Display Name (visas på knappen), till exempel "Liten dricks", och en kort beskrivning, till exempel "En frivillig dricks som stöder utvecklingen. Låser inte upp något i appen." Lägg gärna till engelska också.
- **Review Information**: en skärmbild av dricksrutan och en anteckning, till exempel "Optional tip. Unlocks nothing; the app is fully free."

## 3. Skicka med nästa version
- Köpen granskas tillsammans med nästa version (1.1). På versionssidan finns rutan **In-App Purchases and Subscriptions** – välj de tre köpen där innan du skickar in.

## Testa före inskickning
- Bygget i TestFlight kan köpa med sandlådekonto, utan riktiga pengar.

# Locomotion på iPhone – TestFlight

iOS-appen är ett tunt skal (ios/LocomotionApp.swift) runt samma prototyp som Android-appen.
Den byggs på en Mac hos GitHub (arbetsflödet **iOS**), så ingen egen Mac behövs. Uppsättningen är densamma som för Snometer.

- Paket-id (Bundle ID): **com.claraverba.tagresa**, samma som i Google Play.
- Namn under ikonen: **Locomotion**. Endast iPhone, stående läge, iOS 16 eller senare.

## 1. Skapa appen i App Store Connect (en gång)

1. **Certificates, Identifiers & Profiles → Identifiers → +**: App IDs → App, beskrivning "Locomotion",
   Bundle ID *Explicit* `com.claraverba.tagresa`. Inga extra funktioner behövs.
2. **App Store Connect → Appar → + → Ny app**: iOS, namn t.ex. "Locomotion - European trains"
   (måste vara unikt i App Store), primärt språk svenska, Bundle ID `com.claraverba.tagresa`, SKU t.ex. `locomotion`.

## 2. Lägg in nyckeln i GitHub (en gång)

Samma App Store Connect-nyckel (.p8) som Snometer använder fungerar, eftersom den gäller hela utvecklarkontot.
Hemligheterna är per repo, så de behöver läggas in även i tagresa. Varje kommando frågar efter värdet.

```bash
gh secret set ASC_TEAM_ID -R stalbin/tagresa
```

```bash
gh secret set ASC_KEY_ID -R stalbin/tagresa
```

```bash
gh secret set ASC_ISSUER_ID -R stalbin/tagresa
```

```bash
gh secret set ASC_KEY_P8 -R stalbin/tagresa < sökväg/till/AuthKey_XXXXXXXXXX.p8
```

## 3. Bygg och ladda upp

GitHub → Actions → **iOS** → Run workflow. Arbetsflödet körs också av sig självt när prototypen eller ios/ ändras.
Med hemligheterna arkiveras appen, signeras och laddas upp till TestFlight. Utan dem görs bara ett kontrollbygge.
Efter några minuters behandling syns bygget i App Store Connect under **TestFlight**.

## 4. TestFlight

- **Exportregler**: appen deklarerar att den inte använder egen kryptering (ITSAppUsesNonExemptEncryption = false), så frågan ska inte dyka upp.
- **Externa testare** (t.ex. från Facebookgruppen): skapa en extern grupp, lägg till bygget och fyll i
  testinformation (vad som ska testas, kontaktadress). Första bygget granskas av Apple, oftast inom ett dygn.
  Därefter kan du dela en **offentlig länk** som vem som helst med iPhone kan öppna i appen TestFlight.
- Apple har inget krav på 12 testare i 14 dagar; appen kan skickas till granskning för App Store när du vill.

## Bra att veta

- Byggen på Mac räknas tio gånger hårdare mot GitHubs gratisminuter i privata repon. Ett bygge tar några minuter.
- Integritetsfilen (PrivacyInfo.xcprivacy) anger att appen inte samlar in några data.
- För App Store behövs senare skärmbilder från iPhone (6,9 tum, t.ex. 1320 × 2868) och samma integritetspolicy som i Play.

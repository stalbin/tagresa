# Locomotion i Google Play – stängt test

Paketnamn: **com.claraverba.tagresa** (går inte att ändra efter första uppladdningen).
Namn i Play: **Locomotion - European trains** (28 av högst 30 tecken). Namn under ikonen: **Locomotion**.
Testappen på telefonen heter "Locomotion test" (com.claraverba.tagresa.test) och kan ligga kvar bredvid.

## 1. Skapa uppladdningsnyckeln (en gång)

Kör själv i en terminal. Du väljer och skriver lösenordet; det visas inte och ska inte skickas till någon.
Lägg nyckeln **utanför** ~/tagresa och säkerhetskopiera den (t.ex. på ett USB-minne) tillsammans med lösenordet.

```bash
mkdir -p ~/nycklar && keytool -genkeypair -v -keystore ~/nycklar/locomotion-upload.jks -alias upload -keyalg RSA -keysize 2048 -validity 10000 -dname "CN=Clara Verba Kultur, O=Clara Verba Kultur, C=SE"
```

(Vill du använda Snometers uppladdningsnyckel i stället, använd den filen, aliaset och lösenordet i steg 2.)

## 2. Lägg in nyckeln som hemligheter i GitHub (en gång)

`gh secret set` frågar efter värdet; det skickas krypterat till GitHub och syns aldrig igen.

```bash
base64 -w0 ~/nycklar/locomotion-upload.jks | gh secret set KEYSTORE_BASE64 -R stalbin/tagresa
```

```bash
gh secret set KEYSTORE_PASSWORD -R stalbin/tagresa
```

```bash
gh secret set KEY_PASSWORD -R stalbin/tagresa
```

```bash
echo upload | gh secret set KEY_ALIAS -R stalbin/tagresa
```

KEY_PASSWORD är samma lösenord som KEYSTORE_PASSWORD om keytool inte frågade efter ett separat.

## 3. Bygg .aab-filen

GitHub → Actions → **Android-Play** → Run workflow. När körningen är klar: ladda ner **locomotion-aab** under "Artifacts"
(heter den *locomotion-aab-osignerad* saknas hemligheterna och filen går inte att ladda upp).
Varje körning får ett nytt versionsnummer, så kör arbetsflödet igen för varje ny uppladdning.

## 4. Play Console

1. **Skapa app**: namn "Locomotion - European trains", standardspråk svenska, App, Gratis. Godkänn deklarationerna.
2. **Testning → Stängd testning**: skapa ett spår (t.ex. "Tågsemester").
   - Testare: skapa en **Google-grupp** som medlemmarna i Facebookgruppen går med i, och lägg in gruppens adress.
     Då behöver du inte samla in deras mejladresser.
   - Ny version → ladda upp .aab-filen. Godkänn **Play App Signing** (Google sparar den slutliga signeringsnyckeln).
3. **Appinnehåll** (alla måste vara ifyllda innan testet kan granskas):
   - Integritetspolicy: https://claraverba.com/tagresa/integritet/integritetspolicy.html
   - Datasäkerhet: appen samlar inte in och delar inte användardata (inget konto, ingen analys; inställningar sparas bara på enheten).
     Anropen till Transitous och Frankfurter innehåller inga personuppgifter.
   - Annonser: nej. Appåtkomst: allt tillgängligt utan inloggning.
   - Innehållsklassificering: fyll i frågeformuläret (inget våld, inga köp i appen; länkar till externa biljettsajter).
   - Målgrupp: 18 år och äldre (eller 13+). Appen riktar sig inte till barn.
   - Nyhetsapp, hälsa, finans, myndighet: nej.
4. **Butiksinformation**: kort beskrivning (högst 80 tecken), lång beskrivning, ikon 512 × 512 PNG,
   funktionsgrafik 1024 × 500 och minst två skärmbilder från telefon.
5. Skicka till granskning. När den är godkänd får du en **opt-in-länk** som testarna öppnar för att gå med och installera.

## 5. Inbjudan i Facebookgruppen

Inlägget behöver två länkar: Google-gruppen (gå med först) och opt-in-länken. Testarna måste använda samma
Google-konto som på telefonen.

**Bra att veta:** ett privat utvecklarkonto som skapats efter november 2023 måste ha haft minst 12 testare i ett
stängt test i 14 dagar i följd innan appen får publiceras för alla. Gäller ditt konto (det som Snometer ligger i)
kan du se det under Översikt i Play Console.

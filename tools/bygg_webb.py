#!/usr/bin/env python3
"""Bygger hemsidan för claraverba.com/tagresa/ i mappen webb/tagresa/.

  python3 -I tools/bygg_webb.py

Resultat:
  webb/tagresa/index.html      presentationssida (språk efter webbläsaren)
  webb/tagresa/bilder/         ikon och skärmbilder
  webb/tagresa/app/            själva appen (kopia av prototyp/)
Mappen integritet/ på servern rörs inte.
"""
import json, os, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qr
from PIL import Image

ROT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UT = os.path.join(ROT, "webb", "tagresa")
PLAY = os.path.join(ROT, "butik", "play")

APP_STORE = "https://apps.apple.com/app/id6846842854"
GOOGLE_PLAY = "https://play.google.com/store/apps/details?id=com.claraverba.tagresa"
INTEGRITET = "https://www.claraverba.com/tagresa/integritet/integritetspolicy.html"

# webbläsarspråk -> (mapp i butik/play, appens språkkod, språknamn, "Använd i webbläsaren")
SPRAK = {
 "sv": ("sv-SE", "sv", "Svenska", "Använd i webbläsaren"),
 "en": ("en-GB", "en", "English", "Use in your browser"),
 "de": ("de-DE", "de", "Deutsch", "Im Browser nutzen"),
 "fr": ("fr-FR", "fr", "Français", "Utiliser dans le navigateur"),
 "es": ("es-ES", "es", "Español", "Usar en el navegador"),
 "it": ("it-IT", "it", "Italiano", "Usa nel browser"),
 "pt": ("pt-PT", "pt", "Português", "Usar no navegador"),
 "nl": ("nl-NL", "nl", "Nederlands", "Gebruik in de browser"),
 "da": ("da-DK", "da", "Dansk", "Brug i browseren"),
 "no": ("no-NO", "nb", "Norsk", "Bruk i nettleseren"),
 "fi": ("fi-FI", "fi", "Suomi", "Käytä selaimessa"),
 "is": ("is-IS", "is", "Íslenska", "Nota í vafranum"),
 "et": ("et", "et", "Eesti", "Kasuta brauseris"),
 "lv": ("lv", "lv", "Latviešu", "Lietot pārlūkā"),
 "lt": ("lt", "lt", "Lietuvių", "Naudoti naršyklėje"),
 "pl": ("pl-PL", "pl", "Polski", "Użyj w przeglądarce"),
 "cs": ("cs-CZ", "cs", "Čeština", "Použít v prohlížeči"),
 "sk": ("sk", "sk", "Slovenčina", "Použiť v prehliadači"),
 "hu": ("hu-HU", "hu", "Magyar", "Használat böngészőben"),
 "ro": ("ro", "ro", "Română", "Folosește în browser"),
 "bg": ("bg", "bg", "Български", "Използвай в браузъра"),
 "el": ("el-GR", "el", "Ελληνικά", "Χρήση στο πρόγραμμα περιήγησης"),
 "hr": ("hr", "hr", "Hrvatski", "Koristi u pregledniku"),
 "sl": ("sl", "sl", "Slovenščina", "Uporabi v brskalniku"),
 "sr": ("sr", "sr", "Српски", "Користи у прегледачу"),
 "mk": ("mk-MK", "mk", "Македонски", "Користи во прелистувачот"),
 "sq": ("sq", "sq", "Shqip", "Përdore në shfletues"),
 "tr": ("tr-TR", "tr", "Türkçe", "Tarayıcıda kullan"),
 "uk": ("uk", "uk", "Українська", "Користуватися в браузері"),
 "ka": ("ka-GE", "ka", "ქართული", "გამოიყენეთ ბრაუზერში"),
 "hy": ("hy-AM", "hy", "Հայերեն", "Օգտագործել բրաուզերում"),
 "ca": ("ca", "ca", "Català", "Fes-la servir al navegador"),
 "ar": ("ar", "ar", "العربية", "استخدمه في المتصفح"),
}

SKANNA = {"sv": "Skanna med mobilen så öppnas App Store eller Google Play", "en": "Scan with your phone to open the App Store or Google Play", "de": "Mit dem Handy scannen, um den App Store oder Google Play zu öffnen", "fr": "Scannez avec votre téléphone pour ouvrir l'App Store ou Google Play", "es": "Escanea con el móvil para abrir App Store o Google Play", "it": "Scansiona con il telefono per aprire l'App Store o Google Play", "pt": "Leia com o telemóvel para abrir a App Store ou o Google Play", "nl": "Scan met je telefoon om de App Store of Google Play te openen", "da": "Scan med mobilen for at åbne App Store eller Google Play", "no": "Skann med mobilen for å åpne App Store eller Google Play", "fi": "Skannaa puhelimella, niin App Store tai Google Play avautuu", "is": "Skannaðu með símanum til að opna App Store eða Google Play", "et": "Skanni telefoniga, et avada App Store või Google Play", "lv": "Noskenējiet ar tālruni, lai atvērtu App Store vai Google Play", "lt": "Nuskenuokite telefonu, kad atsidarytų App Store arba Google Play", "pl": "Zeskanuj telefonem, aby otworzyć App Store lub Google Play", "cs": "Naskenujte telefonem a otevře se App Store nebo Google Play", "sk": "Naskenujte telefónom a otvorí sa App Store alebo Google Play", "hu": "Szkenneld be a telefonoddal, és megnyílik az App Store vagy a Google Play", "ro": "Scanează cu telefonul pentru a deschide App Store sau Google Play", "bg": "Сканирайте с телефона, за да отворите App Store или Google Play", "el": "Σαρώστε με το κινητό για να ανοίξει το App Store ή το Google Play", "hr": "Skenirajte mobitelom i otvorit će se App Store ili Google Play", "sl": "Skenirajte s telefonom in odpre se App Store ali Google Play", "sr": "Скенирајте телефоном и отвориће се App Store или Google Play", "mk": "Скенирајте со телефонот за да се отвори App Store или Google Play", "sq": "Skanoje me telefon për të hapur App Store ose Google Play", "tr": "App Store veya Google Play'i açmak için telefonunuzla tarayın", "uk": "Скануйте телефоном, щоб відкрити App Store або Google Play", "ka": "დაასკანერეთ ტელეფონით App Store-ის ან Google Play-ის გასახსნელად", "hy": "Սկանավորեք հեռախոսով՝ App Store-ը կամ Google Play-ը բացելու համար", "ca": "Escaneja amb el mòbil per obrir l'App Store o Google Play", "ar": "امسح الرمز بهاتفك لفتح App Store أو Google Play"}
SIDA = "https://www.claraverba.com/tagresa/?hamta"
VANTAR = {"sv": "Android-appen väntar på godkännande hos Google Play. Använd webbläsaren så länge.", "en": "The Android app is awaiting approval on Google Play. Use the browser version for now.", "de": "Die Android-App wartet noch auf die Freigabe bei Google Play. Nutze so lange die Browserversion.", "fr": "L'application Android attend son approbation sur Google Play. Utilisez la version navigateur en attendant.", "es": "La app para Android está pendiente de aprobación en Google Play. Mientras tanto, usa la versión del navegador.", "it": "L'app Android è in attesa di approvazione su Google Play. Nel frattempo usa la versione per browser.", "pt": "A app para Android aguarda aprovação no Google Play. Entretanto, use a versão no navegador.", "nl": "De Android-app wacht nog op goedkeuring in Google Play. Gebruik zolang de browserversie.", "da": "Android-appen venter på godkendelse i Google Play. Brug browserversionen så længe.", "no": "Android-appen venter på godkjenning i Google Play. Bruk nettleserversjonen så lenge.", "fi": "Android-sovellus odottaa hyväksyntää Google Playssa. Käytä sillä välin selainversiota.", "is": "Android-appið bíður samþykkis á Google Play. Notaðu vafraútgáfuna á meðan.", "et": "Androidi rakendus ootab Google Plays heakskiitu. Seni kasuta brauseriversiooni.", "lv": "Android lietotne gaida apstiprinājumu Google Play. Pagaidām izmantojiet pārlūka versiju.", "lt": "Android programėlė laukia patvirtinimo Google Play. Kol kas naudokite naršyklės versiją.", "pl": "Aplikacja na Androida czeka na zatwierdzenie w Google Play. Do tego czasu korzystaj z wersji w przeglądarce.", "cs": "Aplikace pro Android čeká na schválení v Google Play. Zatím používejte verzi v prohlížeči.", "sk": "Aplikácia pre Android čaká na schválenie v Google Play. Zatiaľ používajte verziu v prehliadači.", "hu": "Az Android-alkalmazás jóváhagyásra vár a Google Playen. Addig használd a böngészős változatot.", "ro": "Aplicația pentru Android așteaptă aprobarea în Google Play. Până atunci, folosește versiunea din browser.", "bg": "Приложението за Android очаква одобрение в Google Play. Дотогава използвайте версията в браузъра.", "el": "Η εφαρμογή Android περιμένει έγκριση στο Google Play. Μέχρι τότε χρησιμοποιήστε την έκδοση για πρόγραμμα περιήγησης.", "hr": "Aplikacija za Android čeka odobrenje na Google Playu. Dotad koristite verziju u pregledniku.", "sl": "Aplikacija za Android čaka na odobritev v Google Play. Do takrat uporabljajte različico v brskalniku.", "sr": "Апликација за Android чека одобрење на Google Play. Дотле користите верзију у прегледачу.", "mk": "Апликацијата за Android чека одобрување на Google Play. Дотогаш користете ја верзијата во прелистувачот.", "sq": "Aplikacioni për Android pret miratimin në Google Play. Deri atëherë përdorni versionin në shfletues.", "tr": "Android uygulaması Google Play'de onay bekliyor. Şimdilik tarayıcı sürümünü kullanın.", "uk": "Застосунок для Android чекає на схвалення в Google Play. Поки що користуйтеся версією в браузері.", "ka": "Android-ის აპი Google Play-ში დამტკიცებას ელოდება. მანამდე გამოიყენეთ ბრაუზერის ვერსია.", "hy": "Android հավելվածը սպասում է Google Play-ի հաստատմանը։ Մինչ այդ օգտագործեք բրաուզերի տարբերակը։", "ca": "L'app per a Android està pendent d'aprovació a Google Play. Mentrestant, fes servir la versió del navegador.", "ar": "تطبيق أندرويد بانتظار الموافقة على Google Play. استخدم نسخة المتصفح في الوقت الحالي."}
SKANNA_IOS = {"sv": "Skanna med iPhonen så öppnas App Store", "en": "Scan with your iPhone to open the App Store", "de": "Mit dem iPhone scannen, um den App Store zu öffnen", "fr": "Scannez avec votre iPhone pour ouvrir l'App Store", "es": "Escanea con el iPhone para abrir App Store", "it": "Scansiona con l'iPhone per aprire l'App Store", "pt": "Leia com o iPhone para abrir a App Store", "nl": "Scan met je iPhone om de App Store te openen", "da": "Scan med din iPhone for at åbne App Store", "no": "Skann med iPhonen for å åpne App Store", "fi": "Skannaa iPhonella, niin App Store avautuu", "is": "Skannaðu með iPhone til að opna App Store", "et": "Skanni iPhone'iga, et avada App Store", "lv": "Noskenējiet ar iPhone, lai atvērtu App Store", "lt": "Nuskenuokite iPhone, kad atsidarytų App Store", "pl": "Zeskanuj iPhone'em, aby otworzyć App Store", "cs": "Naskenujte iPhonem a otevře se App Store", "sk": "Naskenujte iPhonom a otvorí sa App Store", "hu": "Szkenneld be az iPhone-oddal, és megnyílik az App Store", "ro": "Scanează cu iPhone-ul pentru a deschide App Store", "bg": "Сканирайте с iPhone, за да отворите App Store", "el": "Σαρώστε με το iPhone για να ανοίξει το App Store", "hr": "Skenirajte iPhoneom i otvorit će se App Store", "sl": "Skenirajte z iPhonom in odpre se App Store", "sr": "Скенирајте iPhone-ом и отвориће се App Store", "mk": "Скенирајте со iPhone за да се отвори App Store", "sq": "Skanoje me iPhone për të hapur App Store", "tr": "App Store'u açmak için iPhone'unuzla tarayın", "uk": "Скануйте iPhone, щоб відкрити App Store", "ka": "დაასკანერეთ iPhone-ით App Store-ის გასახსნელად", "hy": "Սկանավորեք iPhone-ով՝ App Store-ը բացելու համար", "ca": "Escaneja amb l'iPhone per obrir l'App Store", "ar": "امسح الرمز بجهاز iPhone لفتح App Store"}
PLAY_PUBLIK = False   # sätt True när appen syns publikt på Google Play

def las(p):
    with open(p, encoding="utf-8") as f:
        return f.read().strip()

def integritet_rubrik(app_lang):
    s = las(os.path.join(ROT, "prototyp", "lang", app_lang + ".js"))
    i = s.find('iT11:"')
    return s[i + 6:s.index('"', i + 6)] if i >= 0 else "Privacy"

def main():
    if os.path.exists(UT):
        shutil.rmtree(UT)          # byggmapp som skapas om varje gång
    os.makedirs(os.path.join(UT, "bilder"))

    # Appen
    app = os.path.join(UT, "app")
    os.makedirs(os.path.join(app, "lang"))
    for f in ("index.html", "stations.js"):
        shutil.copy(os.path.join(ROT, "prototyp", f), app)
    for f in os.listdir(os.path.join(ROT, "prototyp", "lang")):
        if f.endswith(".js"):
            shutil.copy(os.path.join(ROT, "prototyp", "lang", f), os.path.join(app, "lang"))

    # Bilder: ikon och skärmbilder (utan prototyp-raden längst ned)
    ikon = Image.open(os.path.join(PLAY, "grafik", "ikon-512.png")).convert("RGBA")
    ikon.resize((192, 192), Image.LANCZOS).save(os.path.join(UT, "bilder", "ikon-192.png"), optimize=True)
    ikon.resize((32, 32), Image.LANCZOS).save(os.path.join(UT, "bilder", "ikon-32.png"), optimize=True)
    # Delningsbild för Facebook m.fl. (1200x630) av Play-funktionsgrafiken
    fg = Image.open(os.path.join(PLAY, "grafik", "funktionsgrafik-1024x500.png")).convert("RGB")
    fg = fg.resize((1200, round(fg.height * 1200 / fg.width)), Image.LANCZOS)
    og = Image.new("RGB", (1200, 630), fg.getpixel((5, 5)))
    og.paste(fg, (0, (630 - fg.height) // 2))
    og.save(os.path.join(UT, "bilder", "dela-1200x630.png"), optimize=True)
    bilder = []
    for f in ("1-sok", "2-resultat", "3-resplan", "4-interrail"):
        # skärmbilder 420x860 tagna i appen (butik/webb-bilder)
        im = Image.open(os.path.join(ROT, "butik", "webb-bilder", f + ".jpg")).convert("RGB")
        im.save(os.path.join(UT, "bilder", f + ".jpg"), quality=85, optimize=True, progressive=True)
        bilder.append((f + ".jpg", im.width, im.height))

    # Texter per språk
    T = {}
    for k, (mapp, app_lang, namn, webb) in SPRAK.items():
        d = os.path.join(PLAY, mapp)
        T[k] = {"name": namn, "title": las(os.path.join(d, "title.txt")),
                "short": las(os.path.join(d, "short_description.txt")),
                "full": las(os.path.join(d, "full_description.txt")),
                "web": webb, "scan": (SKANNA if PLAY_PUBLIK else SKANNA_IOS)[k], "wait": VANTAR[k], "privacy": integritet_rubrik(app_lang), "app": app_lang}

    sidan = MALL.replace("__TEXTER__", json.dumps(T, ensure_ascii=False, separators=(",", ":")))
    sidan = sidan.replace("__BILDER__", "".join(
        f'<img src="bilder/{f}" width="{w}" height="{h}" alt="" loading="lazy">' for f, w, h in bilder))
    sidan = sidan.replace("__QR__", qr.svg(SIDA, 3)).replace("__PLAY_PUBLIK__", "true" if PLAY_PUBLIK else "false")
    for a, b in (("__APP_STORE__", APP_STORE), ("__GOOGLE_PLAY__", GOOGLE_PLAY), ("__INTEGRITET__", INTEGRITET)):
        sidan = sidan.replace(a, b)
    with open(os.path.join(UT, "index.html"), "w", encoding="utf-8") as f:
        f.write(sidan)

    storlek = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(UT) for f in fs)
    print(f"{UT}: {len(T)} språk, {storlek/1e6:.1f} MB")

MALL = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Locomotion – European trains</title>
<meta name="description" content="Find trains across Europe and the right tickets. Compare with Interrail. Free, no ads, no account.">
<link rel="icon" href="bilder/ikon-32.png">
<link rel="apple-touch-icon" href="bilder/ikon-192.png">
<meta property="og:title" content="Locomotion – European trains">
<meta property="og:description" content="Find trains across Europe and the right tickets. Compare with Interrail. Free, non-commercial, in 35 languages.">
<meta property="og:type" content="website">
<meta property="og:url" content="https://www.claraverba.com/tagresa/">
<meta property="og:image" content="https://www.claraverba.com/tagresa/bilder/dela-1200x630.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Locomotion – European trains">
<meta name="twitter:card" content="summary_large_image">
<style>
:root{--bg:#f6f7f5;--card:#fff;--text:#1c2420;--muted:#5d6b64;--accent:#1f6b4f;--line:#dde3df}
@media (prefers-color-scheme:dark){:root{--bg:#121614;--card:#1b211e;--text:#e8ede9;--muted:#9fb0a7;--accent:#5fc49a;--line:#2c3430}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--text);font:17px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
main{max-width:860px;margin:0 auto;padding:20px 18px 40px}
.top{display:flex;justify-content:flex-end}
select{font:inherit;font-size:14px;padding:4px 8px;border-radius:8px;border:1px solid var(--line);background:var(--card);color:var(--text)}
.hero{display:flex;gap:18px;align-items:center;margin:10px 0 18px}
.hero img{width:84px;height:84px;border-radius:20px;flex:none}
h1{font-size:28px;line-height:1.2;margin:0}
.short{color:var(--muted);margin:4px 0 0}
.btns{display:flex;flex-wrap:wrap;gap:10px;margin:18px 0 26px}
.btn{display:inline-block;padding:12px 18px;border-radius:12px;text-decoration:none;font-weight:600;border:1px solid var(--line);background:var(--card);color:var(--text)}
.btn.main{background:var(--accent);border-color:var(--accent);color:#fff}
@media (prefers-color-scheme:dark){.btn.main{color:#0d1a14}}
.wait{margin:-10px 0 22px;padding:10px 14px;border-radius:12px;background:var(--card);border:1px solid var(--line);color:var(--muted);font-size:15px}
.qr{display:none;align-items:center;gap:14px;margin:-8px 0 24px;color:var(--muted);font-size:15px}
.qr svg{width:111px;height:111px;border-radius:8px;flex:none}
@media (hover:hover) and (pointer:fine) and (min-width:700px){.qr{display:flex}}
.shots{display:flex;gap:12px;overflow-x:auto;padding-bottom:8px;scroll-snap-type:x mandatory}
.shots img{height:500px;width:auto;border-radius:14px;border:1px solid var(--line);scroll-snap-align:start;flex:none}
.full{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:6px 20px;margin-top:22px}
.full ul{padding-left:1.2em}
.full li{margin:4px 0}
a{color:var(--accent)}
footer{color:var(--muted);font-size:14px;margin-top:22px;display:flex;flex-wrap:wrap;gap:6px 18px}
[hidden]{display:none!important}
[dir=rtl] .top{justify-content:flex-start}
</style>
</head>
<body>
<main>
<div class="top"><select id="lang" aria-label="Language"></select></div>
<div class="hero"><img src="bilder/ikon-192.png" alt=""><div><h1 id="title">Locomotion</h1><p class="short" id="short"></p></div></div>
<div class="btns">
 <a class="btn main" id="web" href="app/">Use in your browser</a>
 <a class="btn" href="__APP_STORE__" rel="noopener">App Store</a>
 <a class="btn" id="gplay" href="__GOOGLE_PLAY__" rel="noopener">Google Play</a>
</div>
<p class="wait" id="wait" hidden></p>
<div class="qr">__QR__<span id="scan">Scan with your phone to get the app</span></div>
<div class="shots">__BILDER__</div>
<div class="full" id="full"></div>
<footer><a id="privacy" href="__INTEGRITET__">Privacy</a><a href="https://github.com/stalbin/tagresa">GitHub</a><span>Clara Verba</span></footer>
</main>
<script>
// QR-koden går hit med ?hamta: iPhone/iPad till App Store, Android till Google Play (när appen är publik där)
if(new URLSearchParams(location.search).has("hamta")){
  const ua=navigator.userAgent;
  if(/iPhone|iPad|iPod/.test(ua)||(/Macintosh/.test(ua)&&navigator.maxTouchPoints>1)) location.replace("__APP_STORE__");
  else if(__PLAY_PUBLIK__&&/Android/.test(ua)) location.replace("__GOOGLE_PLAY__");
}
const T=__TEXTER__;
const sel=document.getElementById("lang");
for(const [k,v] of Object.entries(T)){const o=document.createElement("option");o.value=k;o.textContent=v.name;sel.appendChild(o);}
function pick(){
  const saved=localStorage.getItem("tagresa-site-lang"); if(saved&&T[saved]) return saved;
  for(const l of (navigator.languages||[navigator.language||"en"])){
    let k=l.toLowerCase().split("-")[0]; if(k==="nb"||k==="nn") k="no"; if(k==="bs") k="hr";
    if(T[k]) return k;
  }
  return "en";
}
function show(k){
  const v=T[k]; document.documentElement.lang=k; document.documentElement.dir=k==="ar"?"rtl":"ltr";
  sel.value=k; document.title=v.title;
  document.getElementById("title").textContent=v.title;
  document.getElementById("short").textContent=v.short;
  document.getElementById("web").textContent=v.web;
  document.getElementById("scan").textContent=v.scan;
  if(!__PLAY_PUBLIK__){ document.getElementById("gplay").hidden=true; const w=document.getElementById("wait"); w.textContent=v.wait; w.hidden=false; }
  document.getElementById("privacy").textContent=v.privacy;
  const full=document.getElementById("full"); full.textContent="";
  let ul=null;
  for(const line of v.full.split("\n")){
    const s=line.trim(); if(!s){ul=null;continue;}
    if(s.startsWith("•")){ if(!ul){ul=document.createElement("ul");full.appendChild(ul);} const li=document.createElement("li"); li.textContent=s.replace(/^•\s*/,""); ul.appendChild(li); continue; }
    ul=null; const p=document.createElement("p");
    const m=s.match(/^(.*?)([\w.+-]+@[\w.-]+\.\w+)(.*)$/);
    if(m){ p.append(m[1]); const a=document.createElement("a"); a.href="mailto:"+m[2]; a.textContent=m[2]; p.append(a, m[3]); } else p.textContent=s;
    full.appendChild(p);
  }
}
sel.onchange=()=>{localStorage.setItem("tagresa-site-lang",sel.value); localStorage.setItem("tagresa-lang",T[sel.value].app); show(sel.value);};
show(pick());
</script>
</body>
</html>
"""

if __name__ == "__main__":
    sys.exit(main())

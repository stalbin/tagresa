"""Flyer för det stängda testet i Google Play (A4, 200 dpi): butik/flyer/locomotion-testare.png och .pdf.

Kör:  python3 -I tools/bygg_flyer.py
Testarna mejlar sin Gmail-adress till Staffan, som lägger in dem i testet.
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
MAIL = "staffan@claraverba.com"
W, H = 1654, 2339
BLUE, DARK, MUTED, LIGHT = (31, 95, 191), (24, 32, 44), (90, 100, 115), (236, 242, 251)
F = "/usr/share/fonts/truetype/liberation/LiberationSans-"
f = lambda s, b=False: ImageFont.truetype(F + ("Bold" if b else "Regular") + ".ttf", s)
im = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(im)

def wrap(text, font, width):
    out = []
    for para in text.split("\n"):
        line = ""
        for w in para.split(" "):
            t = (line + " " + w).strip()
            if d.textlength(t, font=font) <= width: line = t
            else: out.append(line); line = w
        out.append(line)
    return out
def para(x, y, text, font, width, fill=DARK, gap=1.35):
    for ln in wrap(text, font, width):
        d.text((x, y), ln, font=font, fill=fill); y += int(font.size * gap)
    return y

# Sidhuvud
d.rectangle([0, 0, W, 330], fill=BLUE)
icon = Image.open(os.path.join(root, "butik/play/grafik/ikon-512.png")).convert("RGBA").resize((210, 210))
im.paste(icon, (110, 60), icon)
d.text((360, 95), "Locomotion", font=f(110, True), fill="white")
d.text((364, 225), "Långa tågresor genom Europa – enklare", font=f(46), fill="white")

M, y = 110, 390
y = para(M, y, "Bli testare och hjälp Locomotion\nut i Google Play!", f(66, True), W - 2 * M, BLUE, 1.2) + 25

shot = Image.open(os.path.join(root, "butik/play/skarmbilder/1-resultat.png")).convert("RGB")
sw = 520; shot = shot.resize((sw, int(shot.height * sw / shot.width)))
sx, sy = W - M - sw, y + 10
d.rounded_rectangle([sx - 14, sy - 14, sx + sw + 14, sy + shot.height + 14], 36, fill=(210, 218, 230))
im.paste(shot, (sx, sy))
tw = sx - M - 70

y = para(M, y, "Locomotion är en gratis app för långa tågresor i Europa. Den hittar tågen, visar vilka biljetter du behöver och länkar till varje tågbolags egen sida. Du kan också jämföra med ett Interrailpass.", f(39), tw) + 25
y = para(M, y, "För att appen ska få publiceras kräver Google att minst 12 personer testar den i 14 dagar i följd. Jag söker dig som har en Android-telefon.", f(39, True), tw) + 25
y = para(M, y, "Jag som gör appen heter Staffan och har i många år varit en van interrailare. Vill du veta mer om mig, titta in på www.claraverba.com.", f(38), tw, MUTED) + 40

d.text((M, y), "Så här gör du", font=f(50, True), fill=DARK); y += 80
steps = [
    ("Mejla den Gmail-adress du använder på telefonen till:", MAIL),
    ("Du får en testlänk. Öppna den och tryck på ”Bli testare”.", None),
    ("Installera Locomotion från Google Play och behåll appen i minst 14 dagar.", None),
    ("Använd den gärna och säg till om något inte fungerar.", None),
]
for i, (t, link) in enumerate(steps, 1):
    cx, cy = M + 38, y + 30
    d.ellipse([cx - 38, cy - 38, cx + 38, cy + 38], fill=BLUE)
    d.text((cx, cy), str(i), font=f(46, True), fill="white", anchor="mm")
    yy = para(M + 105, y, t, f(38), tw - 105)
    if link: yy = para(M + 105, yy + 4, link, f(40, True), tw - 105, BLUE)
    y = max(yy, y + 80) + 22

y = max(y, sy + shot.height) + 40
note = "Appen är gratis, har ingen reklam, kräver inget konto och samlar inte in några personuppgifter. Din Gmail-adress används bara för att ge dig tillgång till testet."
bh = len(wrap(note, f(38), W - 2 * M - 100)) * int(38 * 1.35) + 70
d.rounded_rectangle([M, y, W - M, y + bh], 30, fill=LIGHT)
para(M + 50, y + 38, note, f(38), W - 2 * M - 100)
y += bh + 50
d.text((M, y), f"Frågor: {MAIL} · www.claraverba.com", font=f(40, True), fill=DARK)

out = os.path.join(root, "butik", "flyer")
im.save(os.path.join(out, "locomotion-testare.png"))
im.save(os.path.join(out, "locomotion-testare.pdf"), resolution=200)
print("ok", y)

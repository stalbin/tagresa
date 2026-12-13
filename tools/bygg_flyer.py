"""Flyer för det stängda testet i Google Play (A4, 200 dpi): butik/flyer/locomotion-testare.png och .pdf.

Kör:  python3 -I tools/bygg_flyer.py
Testarna mejlar sin Gmail-adress till Staffan, som lägger in dem i testet.
"""
import os, sys, zlib
from PIL import Image, ImageDraw, ImageFont
MAIL = "staffan@claraverba.com"
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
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
# Klickbara områden i PDF:en: (x0, y0, x1, y1, adress) i bildpunkter.
LINKTXT = {"www.claraverba.com": "https://www.claraverba.com", MAIL: "mailto:" + MAIL}
LINKS = []
def text(x, y, ln, font, fill):
    d.text((x, y), ln, font=font, fill=fill)
    for t, uri in LINKTXT.items():
        i = ln.find(t)
        if i >= 0:
            x0 = x + d.textlength(ln[:i], font=font)
            LINKS.append((x0 - 4, y - 6, x0 + d.textlength(t, font=font) + 4, y + font.size + 8, uri))
def para(x, y, text_, font, width, fill=DARK, gap=1.35):
    for ln in wrap(text_, font, width):
        text(x, y, ln, font, fill); y += int(font.size * gap)
    return y

# Sidhuvud
d.rectangle([0, 0, W, 310], fill=BLUE)
icon = Image.open(os.path.join(root, "butik/play/grafik/ikon-512.png")).convert("RGBA").resize((210, 210))
im.paste(icon, (110, 50), icon)
d.text((360, 85), "Locomotion", font=f(110, True), fill="white")
d.text((364, 212), "Långa tågresor genom Europa – enklare", font=f(46), fill="white")

M, y = 110, 360
y = para(M, y, "Bli testare och hjälp Locomotion\nut i Google Play!", f(66, True), W - 2 * M, BLUE, 1.2) + 25

shot = Image.open(os.path.join(root, "butik/play/skarmbilder/1-resultat.png")).convert("RGB")
sw = 520; shot = shot.resize((sw, int(shot.height * sw / shot.width)))
sx, sy = W - M - sw, y + 10
d.rounded_rectangle([sx - 14, sy - 14, sx + sw + 14, sy + shot.height + 14], 36, fill=(210, 218, 230))
im.paste(shot, (sx, sy))
tw = sx - M - 70

y = para(M, y, "Du vet säkert hur krångligt det kan vara att boka en lång tågresa genom Europa, med flera biljetter från olika tågbolag. Locomotion är en gratis app som hjälper dig. Den hittar tågen, visar vilka biljetter du behöver och länkar till varje tågbolags egen sida. Du kan också jämföra med ett Interrailpass.", f(39), tw) + 25
y = para(M, y, "För att appen ska få publiceras kräver Google att minst 12 personer testar den i 14 dagar i följd. Jag söker dig som har en Android-telefon.", f(39, True), tw) + 25
y0 = y
y = para(M, y, "Jag som gör appen heter Staffan och har i många år varit en van interrailare. Vill du veta mer om mig, titta in på www.claraverba.com.", f(38), tw, MUTED)
LINKS.append((M - 10, y0 - 10, M + tw, y + 4, "https://www.claraverba.com"))   # hela stycket, lättare att träffa
y += 40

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
    y = max(yy, y + 80) + 16

y = max(y, sy + shot.height) + 30
note = "Appen är gratis, har ingen reklam, kräver inget konto och samlar inte in några personuppgifter. Din Gmail-adress används bara för att ge dig tillgång till testet."
bh = len(wrap(note, f(38), W - 2 * M - 100)) * int(38 * 1.35) + 70
d.rounded_rectangle([M, y, W - M, y + bh], 30, fill=LIGHT)
para(M + 50, y + 38, note, f(38), W - 2 * M - 100)
y += bh + 40
text(M, y, f"Frågor: {MAIL} · www.claraverba.com", f(40, True), DARK)

out = os.path.join(root, "butik", "flyer")
im.save(os.path.join(out, "locomotion-testare.png"))

def pdf(path, im, links):
    """En sida A4 med bilden och länkannoteringar (PIL:s PDF saknar länkar)."""
    pw, ph = 595.28, 841.89; k = pw / im.width
    raw = zlib.compress(im.tobytes(), 9)
    content = f"q {pw:.2f} 0 0 {ph:.2f} 0 0 cm /Im0 Do Q".encode()
    annots = [f"<< /Type /Annot /Subtype /Link /Border [0 0 0] /Rect [{x0*k:.1f} {ph-y1*k:.1f} {x1*k:.1f} {ph-y0*k:.1f}] /A << /S /URI /URI ({u}) >> >>".encode()
              for x0, y0, x1, y1, u in links]
    n = 5 + len(annots)
    objs = [b"<< /Type /Catalog /Pages 2 0 R >>", b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
            (f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {pw} {ph}] /Resources << /XObject << /Im0 4 0 R >> >> /Contents 5 0 R /Annots [" + " ".join(f"{6+i} 0 R" for i in range(len(annots))) + "] >>").encode(),
            f"<< /Type /XObject /Subtype /Image /Width {im.width} /Height {im.height} /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /FlateDecode /Length {len(raw)} >>\nstream\n".encode() + raw + b"\nendstream",
            f"<< /Length {len(content)} >>\nstream\n".encode() + content + b"\nendstream", *annots]
    out, offs = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n"), []
    for i, o in enumerate(objs, 1):
        offs.append(len(out)); out += f"{i} 0 obj\n".encode() + o + b"\nendobj\n"
    x = len(out)
    out += f"xref\n0 {n+1}\n0000000000 65535 f \n".encode() + b"".join(f"{o:010d} 00000 n \n".encode() for o in offs)
    out += f"trailer\n<< /Size {n+1} /Root 1 0 R >>\nstartxref\n{x}\n%%EOF\n".encode()
    open(path, "wb").write(out)
pdf(os.path.join(out, "locomotion-testare.pdf"), im, LINKS)
print(len(LINKS), "länkar:", sorted({l[4] for l in LINKS}))
print("ok", y)

"""Ritar Play-grafiken ur samma form som appikonen (android/app/src/main/res/drawable/ic_launcher.xml).
Kör:  python3 -I tools/bygg_grafik.py   →  butik/play/grafik/ikon-512.png, funktionsgrafik-1024x500.png
     och ios/Locomotion/Assets.xcassets/AppIcon.appiconset/icon-1024.png
"""
import os
from PIL import Image, ImageDraw, ImageFont
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
out = os.path.join(root, "butik", "play", "grafik"); os.makedirs(out, exist_ok=True)
BLUE, WHITE = (31, 95, 191), (255, 255, 255)

def train(d, x0, y0, k):
    """Tåget ur ikonen (108-enheters ruta) ritat med skala k från punkt (x0, y0)."""
    P = lambda x, y: (x0 + x * k, y0 + y * k)
    d.rounded_rectangle([P(26, 30), P(82, 76)], radius=8 * k, fill=WHITE)
    d.rectangle([P(34, 38), P(74, 52)], fill=BLUE)
    for cx in (40, 68): d.ellipse([P(cx - 5, 61), P(cx + 5, 71)], fill=BLUE)
    d.polygon([P(36, 78), P(30, 88), P(36, 88), P(42, 78)], fill=WHITE)
    d.polygon([P(72, 78), P(78, 88), P(72, 88), P(66, 78)], fill=WHITE)

S = 4  # översampling för mjuka kanter
img = Image.new("RGB", (512 * S, 512 * S), BLUE)
train(ImageDraw.Draw(img), 0, 0, 512 * S / 108)
img.resize((512, 512), Image.LANCZOS).save(os.path.join(out, "ikon-512.png"))
# iOS-ikonen (1024 × 1024, utan genomskinlighet; iOS rundar hörnen själv)
img.resize((1024, 1024), Image.LANCZOS).save(os.path.join(root, "ios", "Locomotion", "Assets.xcassets", "AppIcon.appiconset", "icon-1024.png"))

W, H = 1024, 500
img = Image.new("RGB", (W * S, H * S), BLUE); d = ImageDraw.Draw(img)
train(d, 40 * S, 70 * S, 360 * S / 108)
bold = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
reg = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
d.text((440 * S, 175 * S), "Locomotion", font=ImageFont.truetype(bold, 96 * S), fill=WHITE)
d.text((444 * S, 295 * S), "European trains", font=ImageFont.truetype(reg, 50 * S), fill=WHITE)
img.resize((W, H), Image.LANCZOS).save(os.path.join(out, "funktionsgrafik-1024x500.png"))
print("klart")

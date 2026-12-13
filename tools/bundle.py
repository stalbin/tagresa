"""Bygger ihop prototypen till en enda HTML-fil med stationsdata och språkfiler inbakade.

Kör:  python3 -I bundle.py <index.html> <stations.js> <ut.html>

Alla lokala <script src="..."></script>-taggar (stations.js, lang/*.js) ersätts med
filens innehåll. stations.js tas från andra argumentet; övriga filer läses relativt index.html.
Externa skript (med ://) lämnas orörda.
"""
import os
import re
import sys

src, stations, dst = sys.argv[1:4]
base = os.path.dirname(os.path.abspath(src))
html = open(src, encoding="utf-8").read()

if '<script src="stations.js"></script>' not in html:
    sys.exit("hittade inte stations.js-taggen")

count = 0


def inline(m):
    global count
    path = m.group(1)
    if "://" in path or path.startswith("//"):
        return m.group(0)
    file = stations if path == "stations.js" else os.path.join(base, path)
    if not os.path.isfile(file):
        sys.exit("saknar fil: " + path)
    data = open(file, encoding="utf-8").read()
    # </script> får inte förekomma i datan; säkra genom att escapa snedstrecket
    data = data.replace("</", "<\\/")
    count += 1
    return "<script>\n" + data + "\n</script>"


html = re.sub(r'<script src="([^"]+)"></script>', inline, html)
open(dst, "w", encoding="utf-8").write(html)
print(dst, len(html) // 1024, "kB,", count, "skript inbakade")

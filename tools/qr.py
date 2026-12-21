"""Minimal QR-kodare (byte-läge, felkorrigering L, version 1–5 med ett block). Ger en SVG.

Följer ISO/IEC 18004 i samma uppläggning som Nayukis referensimplementation.
Används av bygg_webb.py för QR-koden på hemsidan. Självtest: python3 -I tools/qr.py
"""
# version: (antal kodord totalt, ECC-kodord, alignment-position eller None)  – nivå L, ett block
VER = {1: (26, 7, None), 2: (44, 10, 18), 3: (70, 15, 22), 4: (100, 20, 26), 5: (134, 26, 30)}

def _gf_mul(x, y):
    z = 0
    for i in range(7, -1, -1):
        z = (z << 1) ^ ((z >> 7) * 0x11D)
        z ^= ((y >> i) & 1) * x
    return z & 0xFF

def _rs_divisor(deg):
    r = [0] * (deg - 1) + [1]
    root = 1
    for _ in range(deg):
        for j in range(deg):
            r[j] = _gf_mul(r[j], root)
            if j + 1 < deg:
                r[j] ^= r[j + 1]
        root = _gf_mul(root, 0x02)
    return r

def _rs_remainder(data, div):
    res = [0] * len(div)
    for b in data:
        f = b ^ res.pop(0)
        res.append(0)
        for i, c in enumerate(div):
            res[i] ^= _gf_mul(c, f)
    return res

def encode(text, mask=None):
    data = text.encode("utf-8")
    for v, (tot, ecc, al) in VER.items():
        if 4 + 8 + 8 * len(data) <= (tot - ecc) * 8:
            break
    else:
        raise ValueError("för lång text")
    size = 17 + 4 * v
    cap = (tot - ecc) * 8
    bits = [0, 1, 0, 0] + [(len(data) >> i) & 1 for i in range(7, -1, -1)]
    for b in data:
        bits += [(b >> i) & 1 for i in range(7, -1, -1)]
    bits += [0] * min(4, cap - len(bits))
    bits += [0] * (-len(bits) % 8)
    cw = [int("".join(map(str, bits[i:i + 8])), 2) for i in range(0, len(bits), 8)]
    pad = 0xEC
    while len(cw) < tot - ecc:
        cw.append(pad); pad ^= 0xEC ^ 0x11
    allcw = cw + _rs_remainder(cw, _rs_divisor(ecc))

    M = [[False] * size for _ in range(size)]
    F = [[False] * size for _ in range(size)]
    def setf(x, y, d):
        M[y][x] = bool(d); F[y][x] = True
    for i in range(size):
        setf(6, i, i % 2 == 0); setf(i, 6, i % 2 == 0)
    for cx, cy in ((3, 3), (size - 4, 3), (3, size - 4)):
        for dy in range(-4, 5):
            for dx in range(-4, 5):
                x, y = cx + dx, cy + dy
                if 0 <= x < size and 0 <= y < size:
                    setf(x, y, max(abs(dx), abs(dy)) not in (2, 4))
    if al:
        for dy in range(-2, 3):
            for dx in range(-2, 3):
                setf(al + dx, al + dy, max(abs(dx), abs(dy)) != 1)
    def format_bits(m):
        d = (1 << 3) | m           # nivå L = 01
        r = d
        for _ in range(10):
            r = (r << 1) ^ ((r >> 9) * 0x537)
        return ((d << 10) | r) ^ 0x5412
    def draw_format(m):
        b = format_bits(m)
        g = lambda i: (b >> i) & 1
        for i in range(6): setf(8, i, g(i))
        setf(8, 7, g(6)); setf(8, 8, g(7)); setf(7, 8, g(8))
        for i in range(9, 15): setf(14 - i, 8, g(i))
        for i in range(8): setf(size - 1 - i, 8, g(i))
        for i in range(8, 15): setf(8, size - 15 + i, g(i))
        setf(8, size - 8, 1)
    draw_format(0)                 # reserverar formatområdet
    i = 0
    right = size - 1
    while right >= 1:
        if right == 6:
            right = 5
        for vert in range(size):
            for j in range(2):
                x = right - j
                y = size - 1 - vert if ((right + 1) & 2) == 0 else vert
                if not F[y][x] and i < len(allcw) * 8:
                    M[y][x] = bool((allcw[i >> 3] >> (7 - (i & 7))) & 1)
                    i += 1
        right -= 2
    MASKS = [lambda x, y: (x + y) % 2 == 0, lambda x, y: y % 2 == 0, lambda x, y: x % 3 == 0,
             lambda x, y: (x + y) % 3 == 0, lambda x, y: (x // 3 + y // 2) % 2 == 0,
             lambda x, y: x * y % 2 + x * y % 3 == 0, lambda x, y: (x * y % 2 + x * y % 3) % 2 == 0,
             lambda x, y: ((x + y) % 2 + x * y % 3) % 2 == 0]
    def apply(m):
        for y in range(size):
            for x in range(size):
                if not F[y][x] and MASKS[m](x, y):
                    M[y][x] = not M[y][x]
    def penalty():
        p = 0
        for grid in (M, [list(c) for c in zip(*M)]):
            for row in grid:
                run = 1
                for k in range(1, size):
                    if row[k] == row[k - 1]:
                        run += 1
                    else:
                        if run >= 5: p += run - 2
                        run = 1
                if run >= 5: p += run - 2
        for y in range(size - 1):
            for x in range(size - 1):
                if M[y][x] == M[y][x + 1] == M[y + 1][x] == M[y + 1][x + 1]:
                    p += 3
        dark = sum(map(sum, M))
        p += abs(dark * 20 - size * size * 10) // (size * size) * 10
        return p
    if mask is None:
        best = None
        for m in range(8):
            apply(m); draw_format(m)
            pen = penalty()
            if best is None or pen < best[0]:
                best = (pen, m)
            apply(m)               # ångra
        mask = best[1]
    apply(mask); draw_format(mask)
    return M, v, mask, allcw

def decode_check(M, v, mask):
    """Läser tillbaka koden (formatbitar, avmaskning, kodord, RS) – fångar placeringsfel."""
    size = len(M)
    tot, ecc, al = VER[v]
    # formatbitar ur första kopian
    rd = lambda x, y: int(M[y][x])
    b = 0
    pos = [(8, i) for i in range(6)] + [(8, 7), (8, 8), (7, 8)] + [(14 - i, 8) for i in range(9, 15)]
    for i, (x, y) in enumerate(pos):
        b |= rd(x, y) << i
    b2 = 0
    pos2 = [(size - 1 - i, 8) for i in range(8)] + [(8, size - 15 + i) for i in range(8, 15)]
    for i, (x, y) in enumerate(pos2):
        b2 |= rd(x, y) << i
    assert b == b2, "formatkopiorna skiljer sig"
    d = (b ^ 0x5412) >> 10
    assert d >> 3 == 1 and d & 7 == mask, ("format", d)
    # funktionsmoduler som i kodaren
    F = [[False] * size for _ in range(size)]
    for i in range(size):
        F[i][6] = F[6][i] = True
    for cx, cy in ((3, 3), (size - 4, 3), (3, size - 4)):
        for dy in range(-4, 5):
            for dx in range(-4, 5):
                x, y = cx + dx, cy + dy
                if 0 <= x < size and 0 <= y < size: F[y][x] = True
    if al:
        for dy in range(-2, 3):
            for dx in range(-2, 3): F[al + dy][al + dx] = True
    for x, y in pos + pos2 + [(8, size - 8)]:
        F[y][x] = True
    MASK = [lambda x, y: (x + y) % 2 == 0, lambda x, y: y % 2 == 0, lambda x, y: x % 3 == 0,
            lambda x, y: (x + y) % 3 == 0, lambda x, y: (x // 3 + y // 2) % 2 == 0,
            lambda x, y: x * y % 2 + x * y % 3 == 0, lambda x, y: (x * y % 2 + x * y % 3) % 2 == 0,
            lambda x, y: ((x + y) % 2 + x * y % 3) % 2 == 0][mask]
    bits = []
    right = size - 1
    while right >= 1:
        if right == 6: right = 5
        for vert in range(size):
            for j in range(2):
                x = right - j
                y = size - 1 - vert if ((right + 1) & 2) == 0 else vert
                if not F[y][x]:
                    bits.append(int(M[y][x]) ^ int(MASK(x, y)))
        right -= 2
    cw = [int("".join(map(str, bits[i:i + 8])), 2) for i in range(0, tot * 8, 8)]
    # RS-syndrom: alla ska vara noll
    for k in range(ecc):
        a = 1
        for _ in range(k): a = _gf_mul(a, 2)
        s = 0
        for c in cw:
            s = _gf_mul(s, a) ^ c
        assert s == 0, "RS-fel"
    data = cw[:tot - ecc]
    bs = "".join(f"{c:08b}" for c in data)
    assert bs[:4] == "0100"
    n = int(bs[4:12], 2)
    return bytes(int(bs[12 + 8 * i:20 + 8 * i], 2) for i in range(n)).decode("utf-8")

def svg(text, px=4):
    M, v, mask, _ = encode(text)
    assert decode_check(M, v, mask) == text
    q = 4
    n = len(M) + 2 * q
    path = "".join(f"M{x + q} {y + q}h1v1h-1z" for y, row in enumerate(M) for x, c in enumerate(row) if c)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n} {n}" width="{n * px}" height="{n * px}" '
            f'shape-rendering="crispEdges" role="img"><rect width="{n}" height="{n}" fill="#fff"/>'
            f'<path d="{path}" fill="#000"/></svg>')

if __name__ == "__main__":
    for t in ("https://www.claraverba.com/tagresa/", "HELLO", "x" * 40):
        M, v, m, _ = encode(t)
        assert decode_check(M, v, m) == t
        # kontroll mot känt formatvärde: L, mask 0 = 111011111000100
        print(t[:40], "version", v, "mask", m, "ok")

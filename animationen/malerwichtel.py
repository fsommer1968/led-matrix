"""Die Wichtel streichen Schaukelpferde rot-weiß. Dann kippt der Farbeimer um, und am Ende ist der Maler selbst gestreift."""
from basis import ROT, WEISS
from szene import L, P, R, eff, fig, gestalt, szene, zwischen

NAME = "malerwichtel"
TITEL = "Frisch gestrichen"
MODELL = "Opus 5.5"

BRAUN = (170, 85, 20)
KLECKS = 176


def pferd(bild, x0, f, bis, schaukelt):
    z, farben = gestalt("schimmel")
    kipp = (f // 5 % 4) if schaukelt else 1
    for dy, zeile in enumerate(z):
        dx = {0: -1, 1: 0, 2: 1, 3: 0}[kipp] if dy < 5 else 0
        for k, c in enumerate(zeile):
            if c == ".":
                continue
            farbe = farben[c]
            if sum(farbe) > 500 or c in "bc":
                farbe = ROT if k % 4 < 2 and k < bis else WEISS
            bild.setze(x0 + k + dx, 2 + dy, farbe)
    for k in range(15):                         # Kufe
        hoch = 1 if k in (0, 14) else 0
        bild.setze(x0 - 1 + k, 13 - hoch - (1 if kipp == 0 and k == 14 or kipp == 2 and k == 0 else 0), BRAUN)


def pinsel(bild, x, y, f):
    bild.rechteck(x, y - f // 4 % 3, 1, 3, BRAUN)
    bild.rechteck(x, y - 1 - f // 4 % 3, 1, 1, ROT)


def extra(bild, f, leer):
    pferd(bild, 12, f, zwischen(f, 16, 78, 0, 14), f >= 200)
    pferd(bild, 46, f, zwischen(f, 98, 160, 0, 14), f >= 200)
    if 16 <= f < 78:
        pinsel(bild, round(zwischen(f, 16, 78, 10, 24)) + 2, 7, f)
    if 98 <= f < 160:
        pinsel(bild, round(zwischen(f, 98, 160, 44, 55)) + 2, 7, f)
    # der Eimer
    if f < KLECKS:
        bild.rechteck(37, 10, 5, 4, (110, 120, 150))
        bild.rechteck(37, 10, 5, 1, ROT)
    else:
        bild.rechteck(36, 12, 5, 2, (110, 120, 150))
        bild.rechteck(30, 14, 10, 1, ROT)
    u = f - KLECKS
    if 0 <= u < 18:
        for k in range(10):
            bild.setze(38 + (k - 5) * u / 5, 9 - (4 + k % 3 * 3) * 4 * (u / 18) * (1 - u / 18), ROT)
    if u >= 8:                                  # der gestreifte Wichtel
        z, farben = gestalt("wichtel", "jubelt" if u > 50 else "steht")
        huepf = 1 if u > 50 and f // 5 % 2 else 0
        for dy, zeile in enumerate(z):
            for k, c in enumerate(zeile):
                if c != ".":
                    bild.setze(31 + k, 6 + dy - huepf, farben[c] if dy in (2, 3) else ROT if dy % 2 else WEISS)


bilder = szene("kammer", [
    fig("wichtel", P(0, 8, **R), P(16, 10, **R), P(78, 25, **R), P(96, 42, **R), P(160, 54, **R), P(164, 54, **L), P(KLECKS, 40, **L), P(KLECKS + 8, 34, **L))],
    [eff("ausruf", KLECKS + 2, 14, 33, 0), eff("frage", KLECKS + 28, 20, 33, 0), eff("herz", 230, 22, 33, 3)], extra=extra)

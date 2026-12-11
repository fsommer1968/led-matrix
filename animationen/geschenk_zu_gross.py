"""Das Geschenk passt nicht durch die Tür. Es wird gedreht, geschoben und gezogen – plopp, ist es drin, und alle liegen am Boden."""
from basis import GELB
from szene import L, P, R, eff, fig, gestalt, szene, zwischen

NAME = "geschenk_zu_gross"
TITEL = "Das Geschenk ist zu groß"
MODELL = "Opus 5.5"

BLAU, WAND = (0, 110, 255), (150, 160, 190)
PLOPP = 188


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(33, 0, 31, 14, (42, 14, 34))
        b.rechteck(33, 13, 31, 1, (120, 60, 14))
        b.rechteck(33, 14, 31, 2, (70, 32, 6))
        b.rechteck(30, 0, 3, 4, WAND)
        b.rechteck(29, 4, 5, 1, (110, 55, 10))


def geschenk(bild, x0, quer=False):
    """13 breit, 11 hoch; in der Türöffnung (x 29–33) nur 9 hoch."""
    for x in range(x0, x0 + 13):
        oben = 5 if 29 <= x <= 33 else 3
        for y in range(oben, 14):
            band = y in (8, 9) if quer else x - x0 in (6, 7)
            schmal = x - x0 == 6 if quer else y == 8
            rand = x in (x0, x0 + 12) or y in (oben, 13)
            bild.setze(x, y, GELB if band or schmal else (0, 70, 190) if rand else BLAU)
    if quer:
        for dy in (-1, 2):
            bild.rechteck(x0 - 2, 8 + dy, 2, 1, GELB)
    else:
        for dx in (4, 5, 8, 9):
            bild.setze(x0 + dx, 1 + (dx in (5, 8)), GELB)


def gekippt(bild, cx, cy):
    for y in range(cy - 8, cy + 9):
        for x in range(cx - 8, cx + 9):
            if abs(x - cx) + abs(y - cy) <= 8 and y <= 13:
                bild.setze(x, y, GELB if abs((x - cx) - (y - cy)) <= 1 else BLAU)


def lage(f):
    if f < 40:
        return round(zwischen(f, 8, 38, -14, 16))
    if f < 66:
        return 16 - (3 if (f - 40) % 13 in (5, 6, 7, 8) else 0)
    if f < 132:
        return 16 - (3 if f >= 92 and (f - 92) % 13 in (5, 6, 7, 8) and f < 118 else 0)
    if f < PLOPP:
        return round(zwischen(f, 132, PLOPP, 16, 25)) + f // 3 % 2
    return round(zwischen(f, PLOPP, PLOPP + 8, 25, 41))


def extra(bild, f, leer):
    if 68 <= f < 78:
        gekippt(bild, 21, 6)
    else:
        geschenk(bild, lage(f), quer=f >= 78)
    if f >= PLOPP + 6:
        unten = f < 226
        for name, x, dreh in (("opa", 20, False), ("kind_gelb", 8, False), ("kind_rot", 55, True)):
            if unten:
                z, farben = gestalt(name, liegend=True)
                bild.figur(x, 14 - len(z), z, farben, spiegeln=dreh)
            else:
                z, farben = gestalt(name, "jubelt" if name != "opa" else "steht")
                huepf = 2 if name != "opa" and f // 6 % 2 else 0
                bild.figur(x + 1, 14 - len(z) - huepf, z, farben, spiegeln=dreh)


bilder = szene("schneefeld", [
    fig("opa", P(8, -17, **R), P(38, 13, **R), P(52, 13, bewegung="wackeln", **R), P(66, 13, **R), P(132, 13, bewegung="wackeln", **R), P(PLOPP, 22, **R), P(PLOPP + 6, 24, **R)),
    fig("kind_gelb", P(100, -6, **R), P(130, 9, **R), P(PLOPP, 17, bewegung="wackeln", **R), P(PLOPP + 6, 15, **R)),
    fig("kind_rot", P(96, 70, **L), P(128, 44, **L), P(134, 33, **L), P(136, 41, **L), P(PLOPP, 43, bewegung="wackeln", **L), P(PLOPP + 6, 58, **L))],
    [eff("frage", 46, 20, 9, 1), eff("frage", 104, 22, 9, 0), eff("ausruf", PLOPP + 2, 20, 31, 6), eff("funken", PLOPP, 30, 47, 2), eff("herz", 230, 24, 38, 4)],
    hinten=hinten, extra=extra)

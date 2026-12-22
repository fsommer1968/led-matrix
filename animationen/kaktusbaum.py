"""Neben dem prächtigen Christbaum steht der kleine Kaktus traurig im Topf. Die Maus hängt ihm Kugeln an, doch eine nach der anderen zerplatzt an den Stacheln, da strengt er sich an, und aus ihm selbst springen lauter bunte Blüten."""
from szene import eff, sternchen, szene
from _stell import platzer, stell, zimmer, zu

NAME = "kaktusbaum"
TITEL = "Der Kaktusbaum"
MODELL = "Opus 5.6"

WAND = (64, 30, 92)
G, STACHEL = (50, 185, 90), (240, 245, 210)
TOPF, TOPF_H, DUNKEL, MUND = (210, 90, 40), (240, 130, 70), (8, 40, 30), (140, 20, 50)
KX = 45                                                 # Mitte des Kaktus
KAKTUS = [
    "......ggggggg......",
    ".....ggggggggg.....",
    "ggg..ggggggggg..ggg",
    "ggg..ggggggggg..ggg",
    "ggg..ggggggggg..ggg",
    "gggggggggggggggggg.",
    ".ggggggggggggggggg.",
    ".....ggggggggg.....",
    ".....ggggggggg.....",
]
WUERFE = [(38, (235, 40, 50), 36, 4), (74, (255, 205, 40), 54, 4), (110, (70, 130, 255), 45, 1)]   # (Bild, Farbe, Ziel)
STRENGT, BLUEHT, FREUT, ENDE = 136, 154, 180, 212
BLUETEN = [(9, -1, (255, 80, 170)), (1, 1, (255, 210, 50)), (17, 1, (255, 130, 50)), (3, 6, (255, 255, 255)), (15, 6, (120, 200, 255))]


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)


def kugel(bild, x, y, farbe):
    x, y = round(x), round(y)
    bild.rechteck(x - 1, y - 1, 3, 3, farbe)
    bild.setze(x - 1, y - 1, (255, 255, 255))
    bild.setze(x, y - 2, (255, 230, 150))


def kaktus(bild, f):
    x, y = KX - 9, 2
    if STRENGT <= f < BLUEHT:
        x += (f // 2) % 2
    froh = f >= BLUEHT + 6
    if froh and (f // 7) % 2:
        y -= 1
    bild.figur(x, y, KAKTUS, {"g": G})
    # Stacheln, die ringsum hinausstehen
    for dx, dy in ((-1, 3), (19, 3), (4, 1), (14, 1), (0, 6), (18, 6), (3, 3), (15, 3)):
        bild.setze(x + dx, y + dy, STACHEL)
    if STRENGT <= f < BLUEHT:                           # er kneift die Augen zu und drückt
        bild.rechteck(x + 6, y + 3, 2, 1, DUNKEL)
        bild.rechteck(x + 11, y + 3, 2, 1, DUNKEL)
        bild.rechteck(x + 5, y + 4, 2, 2, (255, 130, 110))
        bild.rechteck(x + 12, y + 4, 2, 2, (255, 130, 110))
        bild.rechteck(x + 8, y + 6, 3, 1, MUND)
    else:
        for n, ax in enumerate((x + 6, x + 11)):
            if zu(f) or froh and (f // 10) % 3 == 0:
                bild.rechteck(ax, y + 3, 2, 1, DUNKEL)
            else:
                bild.rechteck(ax, y + 2, 2, 3, (255, 255, 255))
                links = f < WUERFE[1][0] or f >= STRENGT
                bild.rechteck(ax + (0 if links else 1), y + 3, 1, 2, DUNKEL)
        mund = ((7, 5), (8, 6), (9, 6), (10, 6), (11, 5)) if froh else ((7, 7), (8, 6), (9, 6), (10, 6), (11, 7))
        for dx, dy in mund:                             # erst hängen die Mundwinkel, dann lacht er
            bild.setze(x + dx, y + dy, MUND)
    bild.rechteck(KX - 6, 11, 13, 1, TOPF_H)
    bild.rechteck(KX - 5, 12, 11, 2, TOPF)
    if f >= BLUEHT:
        for n, (bx, by, farbe) in enumerate(BLUETEN):
            u = f - BLUEHT - 5 * n
            if u < 0:
                continue
            bx, by = x + bx, y + by
            if u >= 3:
                bild.rechteck(bx - 1, by, 3, 1, farbe)
                bild.rechteck(bx, by - 1, 1, 3, farbe)
            if 3 <= u < 9:                              # sie springen auf
                for dx, dy in ((2, 2), (-2, 2), (2, -2), (-2, -2)):
                    bild.setze(bx + dx, by + dy, farbe)
            bild.setze(bx, by, (255, 240, 120) if n != 1 else (255, 110, 40))


def christbaum(bild, f):
    for k, halb in enumerate((1, 3, 5, 7)):
        bild.rechteck(9 - halb, 3 + 2 * k + (k > 0), 2 * halb + 1, 2 + (k == 0 or k == 3), (0, 140, 55))
    bild.rechteck(8, 13, 3, 1, (150, 90, 50))
    for x, y, farbe in ((9, 5, (255, 40, 50)), (7, 7, (255, 210, 40)), (11, 8, (80, 150, 255)), (5, 10, (255, 90, 180)), (9, 11, (255, 210, 40)), (13, 11, (255, 40, 50))):
        bild.setze(x, y, farbe)
    sternchen(bild, 9, 2)
    bild.setze(9, 2, (255, 250, 190))


def maus(bild, f):
    """Sie holt jede Kugel am Christbaum und wirft sie dem Kaktus zu."""
    x, y, haltung, links = 24, 13, "steht", False
    for n, (t, farbe, zx, zy) in enumerate(WUERFE):
        if t - 18 <= f < t:                             # mit der Kugel in den Pfoten
            if f < t - 10:
                x, links = 24 - 2 * min(1, (f - t + 18) / 4), True
            y = 13 - (1 if f >= t - 4 else 0)
            kugel(bild, x + (5 if not links else -5), 9, farbe)
        elif t + 8 <= f < t + 18:
            haltung = "schreck"
    if f >= WUERFE[2][0] + 18 and f < BLUEHT:
        x = 24 - 1
    if f >= BLUEHT:
        y -= (f // 6) % 2 * 2 if f >= FREUT - 14 else 0
    stell(bild, "maeuschen", x, y, haltung, f // 5, links)
    for t, farbe, zx, zy in WUERFE:
        u = (f - t) / 8
        if 0 <= u < 1:
            kugel(bild, 29 + (zx - 29) * u, 9 + (zy - 9) * u - 8 * u * (1 - u), farbe)
        platzer(bild, f, t + 8, zx, zy, farbe, 5, 11)


def extra(bild, f, leer):
    christbaum(bild, f)
    kaktus(bild, f)
    maus(bild, f)


bilder = szene("kammer", [], [eff("frage", WUERFE[2][0] + 18, 16, 25, 3), eff("herz", FREUT, 28, 26, 3)], ende=ENDE, hinten=hinten, extra=extra)

"""Der Engel wirft frische Sterne aus dem Wolkenofen in den Himmel. Der Mond schnappt sie alle auf und wird kugelrund."""
import math

from basis import GELB, ORANGE
from szene import eff, gestalt, szene, zwischen

NAME = "himmelsbaeckerei"
TITEL = "Die Himmelsbäckerei"
MODELL = "Opus 5.5"

WUERFE = [30, 66, 102, 138, 174]
MOND, SCHATTEN = (255, 225, 120), (72, 62, 84)
DAUER = 26


def hinten(bild, f, leer):
    for b in (bild, leer):                      # Wolke mit Ofen
        b.rechteck(0, 0, 64, 16, (2, 2, 24))
        for x, y in ((30, 2), (38, 12), (33, 9), (61, 14)):
            b.setze(x, y, (150, 150, 175))
        for x0, r in ((5, 5), (17, 5)):
            for x in range(x0 - r, x0 + r + 1):
                h = round(math.sqrt(max(0, r * r - (x - x0) ** 2)))
                b.rechteck(x, 14 - h, 1, 2 + h, (200, 210, 240))
        b.rechteck(0, 14, 27, 2, (140, 155, 205))
        b.rechteck(3, 7, 8, 6, (150, 70, 50))
        b.rechteck(4, 6, 6, 1, (150, 70, 50))
    bild.rechteck(5, 9, 4, 3, (ORANGE, (255, 170, 40))[f // 16 % 2])


def stern(bild, x, y):
    for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
        bild.setze(x + dx, y + dy, GELB)
    bild.setze(x, y, (255, 250, 190))


def extra(bild, f, leer):
    gefressen = sum(f >= t + DAUER for t in WUERFE)
    beisst = any(t + DAUER - 12 <= f < t + DAUER for t in WUERFE)
    kaut = any(t + DAUER <= f < t + DAUER + 10 for t in WUERFE)
    cx, cy, r = 51, 7, 7
    for y in range(cy - r, cy + r + 1):         # der Mond, erst Sichel, dann voll
        halb = math.sqrt(max(0, r * r - (y - cy) ** 2))
        for x in range(round(cx - halb), round(cx + halb) + 1):
            innen = cx - halb * (gefressen / 5 * 2 - 1)
            bild.setze(x, y, MOND if x >= innen - 2 else SCHATTEN)
    if beisst:                                  # Mund auf
        bild.rechteck(cx - 5, cy + 1, 5, 4, (120, 30, 20))
    elif kaut:
        bild.rechteck(cx - 4, cy + 2 + f // 3 % 2, 4, 1, (120, 60, 10))
    else:
        bild.rechteck(cx - 3, cy + 3, 4, 1, (150, 80, 10))
        bild.setze(cx - 4, cy + 2, (150, 80, 10))
        bild.setze(cx + 1, cy + 2, (150, 80, 10))
    bild.rechteck(cx - 3, cy - 2, 1, 2, (60, 30, 0))
    bild.rechteck(cx + 1, cy - 2, 1, 2, (60, 30, 0))
    if kaut or f > 214:
        bild.rechteck(cx - 5, cy + 1, 2, 1, (255, 130, 90))
        bild.rechteck(cx + 2, cy + 1, 2, 1, (255, 130, 90))
    z, farben = gestalt("engel")
    wirft = any(t - 4 <= f < t + 6 for t in WUERFE)
    bild.figur(15, 4 - (1 if wirft else 0) - (f // 6 % 2 if f > 214 else 0), z, farben)
    for t in WUERFE:
        if t - 8 <= f < t:
            stern(bild, 21, 6)
        elif t <= f < t + DAUER - 2:
            p = (f - t) / (DAUER - 2)
            stern(bild, round(21 + 26 * p), round(6 - 16 * p * (1 - p) + 3 * p))


bilder = szene("himmel", [], [eff("herz", 214, 22, 40, 1), eff("herz", 222, 20, 34, 3)], ende=240, hinten=hinten, extra=extra)

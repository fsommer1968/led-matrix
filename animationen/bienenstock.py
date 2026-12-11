"""Im Bienenstock kuscheln sich alle zu einem warmen Knäuel zusammen. Eine fliegt kurz hinaus und kommt mit einer Schneeflocke zurück."""
import math

from basis import GELB, WEISS
from szene import eff, szene, zwischen

NAME = "bienenstock"
TITEL = "Im Bienenstock"
MODELL = "Opus 5.5"

BIENE = ["..ww....", ".ykyky..", "yykykyey", ".ykyky.."]
FLUG = [".w..w...", ".ywwyk..", "yykykyey", ".ykyky.."]
FARBEN = {"w": (170, 220, 255), "y": (255, 190, 0), "k": (130, 60, 0), "e": WEISS}
PLAETZE = [(8, 9), (17, 10), (12, 5), (21, 5), (17, 1), (27, 10)]
LOS, RAUS, REIN, DA = 64, 112, 150, 196


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 46, 16, (58, 28, 6))   # der Stock
        b.rechteck(2, 1, 42, 14, (28, 12, 4))
        b.rechteck(44, 0, 2, 16, (150, 85, 20))
        b.rechteck(44, 7, 2, 5, (28, 12, 4))    # das Flugloch
        b.rechteck(46, 12, 4, 1, (150, 85, 20))
    for k in range(1, 3):                       # draußen schneit es
        bild.setze(48 + (k * 7 + f // 8) % 16, (k * 5 + f // 4) % 14, WEISS)


def extra(bild, f, leer):
    atem = f // 20 % 2
    for k, (x, y) in enumerate(PLAETZE[:-1]):
        freude = f >= DA + 8 and (f // 5 + k) % 2
        bild.figur(x, y + (1 if (atem + k) % 2 == 0 and not freude else 0), BIENE, FARBEN, spiegeln=k % 3 == 0)
    links, flocke = False, False
    if f < LOS:
        x, y, z = *PLAETZE[-1], BIENE
    elif f < RAUS:
        p = (f - LOS) / (RAUS - LOS)
        x, y, z = 27 + 28 * p, 9 - 4 * math.sin(p * math.pi), FLUG if f // 2 % 2 else BIENE
    elif f < REIN:
        x, y, z = 56, 8 + math.sin(f / 4), FLUG if f // 2 % 2 else BIENE
        flocke = f >= RAUS + 16
        links = f >= RAUS + 24
    elif f < DA:
        p = (f - REIN) / (DA - REIN)
        x, y, z = 56 - 22 * p, 8 - 3 * math.sin(p * math.pi), FLUG if f // 2 % 2 else BIENE
        links = flocke = True
    else:
        x, y, z, links, flocke = 34, 8, BIENE, True, True
    bild.figur(round(x), round(y), z, FARBEN, spiegeln=links)
    if flocke:                                  # die Schneeflocke
        fx, fy = round(x) - 3 if links else round(x) + 8, round(y) + 1
        for dx, dy in ((0, 0), (-1, -1), (1, -1), (-1, 1), (1, 1), (-2, 0), (2, 0), (0, -2), (0, 2)):
            bild.setze(fx + dx, fy + dy, WEISS if f // 6 % 2 or dx or dy else (140, 220, 255))


bilder = szene("himmel", [], [eff("frage", 30, 24, 33, 2), eff("ausruf", RAUS + 4, 16, 52, 1), eff("ausruf", DA + 4, 16, 10, 0), eff("herz", DA + 18, 24, 38, 0)], ende=236, hinten=hinten, extra=extra)

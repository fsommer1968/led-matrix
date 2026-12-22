"""Der dicke Bär ist mitten im Schnee eingeschlafen und wird langsam zugeschneit. Da kommen lauter winzige Ameisen, heben ihn hoch und tragen ihn schnarchend in seine warme Höhle, und eine deckt ihn mit einem Blatt zu."""
import math

from szene import eff, szene
from _buehne import draussen, weich
from _figurinen import schlaf
from _form import mal

NAME = "ameisenbett"
TITEL = "Die Ameisen tragen den Bären"
MODELL = "Opus 5.6"

HIMMEL = (20, 32, 108)
FELS, FELS_H, INNEN, WARM = (96, 92, 142), (140, 138, 190), (92, 46, 40), (150, 82, 46)
# schläft auf der Seite, Kopf rechts, 17 breit
BAER = [".............bb.b", "...bbbbbb...bbbbb", ".bbbbbbbbbbbbbbbb", "bbbbbbbbbbbbbkbbn", "bbbbbbbbbbbbbbooo", "bbdbbbbbbdbbbboo.", ".ddd....ddd......"]
BF = {"b": (196, 118, 58), "d": (150, 84, 40), "o": (248, 208, 155), "n": (30, 16, 24), "k": (70, 34, 20)}
AMEISE, AMEISE_D = (235, 60, 50), (150, 30, 40)
X0, X1 = 17, 51                                         # wo er liegt, wo er hinsoll
KOMMEN, DRUNTER, HEBEN, TRAGEN, DA, AB, BLATT, ENDE = 44, 76, 84, 94, 184, 194, 200, 254


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for b in (bild, leer):
        for x, y in ((8, 2), (24, 4), (33, 1)):
            b.setze(x, y, (170, 180, 230))
        # der Fels mit der Höhle, innen warm
        for y, x in ((1, 46), (2, 43), (3, 41), (4, 40), (5, 39), (6, 39)):
            b.rechteck(x, y, 64 - x, 1, FELS_H if y == 1 else FELS)
            b.rechteck(x, y, 2, 1, FELS_H)
        b.rechteck(39, 7, 25, 7, FELS)
        b.rechteck(42, 5, 20, 9, INNEN)
        b.rechteck(44, 4, 16, 1, INNEN)
        b.rechteck(42, 13, 20, 1, (230, 180, 90))       # Stroh
        b.rechteck(62, 5, 2, 9, FELS)
    if f > TRAGEN:                                      # drinnen glimmt es
        an = (f // 9) % 3
        bild.rechteck(46, 5, 12, 1, WARM if an else INNEN)


def ameise(bild, x, y, f, links=False, hoch=False):
    """Winzige Ameise, 4 breit; hoch = sie stemmt etwas."""
    x, y = round(x), round(y)
    s = -1 if links else 1
    bild.setze(x - s, y - 1, AMEISE)                    # Hinterleib, dunkle Taille, Kopf, Fühler
    bild.setze(x, y - 1, AMEISE_D)
    bild.setze(x + s, y - 1, AMEISE)
    if not hoch:
        bild.setze(x + 2 * s, y - 2, AMEISE)
    for k in (-1, 1):
        bild.setze(x + k + ((f // 3) % 2 if k < 0 else 0), y, AMEISE_D)
    if hoch:
        bild.setze(x - s, y - 2, AMEISE_D)
        bild.setze(x + s, y - 2, AMEISE_D)


def extra(bild, f, leer):
    getragen = weich(f, TRAGEN, DA)
    x = X0 + (X1 - X0) * getragen
    hub = 2 * weich(f, HEBEN, HEBEN + 8) * (1 - weich(f, DA + 2, AB))
    wippt = (f // 5) % 2 if TRAGEN < f < DA else 0
    atmet = (f // 22) % 2
    y = 13 - round(hub) - wippt
    # die Ameisen
    for n in range(4):
        platz = -7 + 4.7 * n
        if KOMMEN <= f < HEBEN:                         # im Gänsemarsch von links
            p = weich(f, KOMMEN + 3 * n, DRUNTER + n)
            ax = -4 - 4 * (3 - n) + (X0 + platz + 4 + 4 * (3 - n)) * p
            ameise(bild, ax, 13, f)
        elif HEBEN <= f < AB:
            ameise(bild, x + platz, 13, f if TRAGEN < f < DA else 0, hoch=True)
        elif f >= AB:                                   # sie laufen wieder heraus und jubeln
            p = weich(f, AB + 2 * n, AB + 22 + 2 * n)
            ziel = 32 - 6 * n
            hopst = round(1.6 * abs(math.sin(f * 0.25 + n))) if p >= 1 and f > BLATT + 26 else 0
            ameise(bild, x + platz + (ziel - x - platz) * p, 13 - hopst, f if p < 1 else 0, p < 1)
    # der Bär
    z = list(BAER)
    if atmet:
        z[1] = "..bbbbbbbb..bbbbb"
    mal(bild, x, y, z, BF)
    schnee = 0 if f < 10 else min(3, 1 + (f - 10) // 16)    # Schnee bleibt auf ihm liegen
    if f < DA - 20:
        fall = max(0, f - TRAGEN) * 0.05
        lx = round(x) - 8
        for k, (a, b, yy) in enumerate(((3, 6, 1), (1, 9, 2), (13, 3, 0))[:schnee]):
            ab = round(b * (1 - weich(f, TRAGEN + 10 * k, TRAGEN + 40 + 10 * k)))
            if ab > 0:
                bild.rechteck(lx + a, y - 6 + yy - (1 if k == 0 and atmet else 0), ab, 1, (240, 245, 255))
    schlaf(bild, f, min(58, round(x) + 8), y - 8 if f < DA else 3, (230, 235, 255))
    if f < TRAGEN + 40:                                 # es schneit
        for k in range(9):
            sy = (f * 0.3 + 5.3 * k) % 15
            sx = (7 * k + round(1.5 * math.sin(f * 0.05 + k))) % 40
            if sy < 13:
                bild.setze(sx, sy, (220, 230, 255))
    if f >= BLATT:                                      # eine bringt ein Blatt als Decke
        p = weich(f, BLATT, BLATT + 26)
        lx, ly = 30 + 18 * p, 11 - 3 * p
        q = weich(f, BLATT + 26, BLATT + 34)
        ly += 1.0 * q
        bild.rechteck(round(lx) - 5, round(ly), 11, 2, (80, 200, 80))
        bild.rechteck(round(lx) - 4, round(ly) - 1, 8, 1, (80, 200, 80))
        bild.rechteck(round(lx) - 5, round(ly) + 1, 11, 1, (40, 140, 60))
        bild.setze(round(lx) + 6, round(ly), (150, 230, 110))
        if p < 1:
            ameise(bild, lx, 13 - round(2 * p), f, hoch=True)
        else:
            r = weich(f, BLATT + 34, BLATT + 48)
            ameise(bild, 48 - 9 * r, 13, f if r < 1 else 0, True)


bilder = szene("kammer", [], [eff("herz", BLATT + 32, 20, 38, 1)], ende=ENDE, hinten=hinten, extra=extra)

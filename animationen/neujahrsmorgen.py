"""Am Neujahrsmorgen fegt der Wichtel das Konfetti zusammen, und der Schneemann schnarcht noch. Da findet er eine letzte Rakete."""
import math

from basis import GELB, ORANGE, ROT, WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "neujahrsmorgen"
TITEL = "Neujahrsmorgen"
MODELL = "Opus 5.5"

BUNT = [(255, 0, 60), (0, 200, 255), (255, 200, 0), (0, 220, 90), (200, 60, 255)]
FETZEN = [(3 + k * 37 % 46, 12 + k % 2, BUNT[k % 5]) for k in range(15)]
ZUEND, KNALL = 160, 184


def besen_x(f):
    if f < 30:
        return -9
    return zwischen(f, 30, 112, -7, 40)


def hinten(bild, f, leer):
    for x, y, farbe in FETZEN:
        gx = max(x, besen_x(f) + 5 + (x * 3 % 4)) if f >= 30 else x
        if f >= 112:
            gx = max(x, 45 + x % 5)
            y = 13 - (x * 7 % 3)
        bild.setze(gx, y, farbe)


def extra(bild, f, leer):
    if 30 <= f < 120:                           # der Besen
        x = round(besen_x(f)) + 4 + f // 4 % 2
        bild.linie(x - 2, 7, x, 11, (190, 110, 40))
        bild.rechteck(x - 1, 11, 3, 3, (255, 200, 60))
    if f < 198:                                 # der Schneemann schnarcht
        t = f // 6 % 6
        for dx, dy in ((0, 0), (1, 0), (2, 0), (3, 0), (2, 1), (1, 2), (0, 3), (1, 3), (2, 3), (3, 3)):
            if f < KNALL:
                bild.setze(52 + t // 2 + dx, 4 - t + dy, (120, 160, 255))
    if f >= 124 and f < ZUEND:                  # die Rakete steckt im Schnee
        bild.rechteck(34, 6, 2, 5, ROT)
        bild.setze(34, 5, GELB)
        bild.rechteck(35, 11, 1, 3, (200, 140, 60))
    elif ZUEND <= f < KNALL:
        u = f - ZUEND
        y = 6 - u * 0.02 * u if u > 6 else 6
        bild.rechteck(34, round(y), 2, 5, ROT)
        bild.rechteck(35, round(y) + 5, 1, 3, (200, 140, 60))
        for k in range(4):
            bild.setze(33 + (f + k) % 4, round(y) + 6 + k, (GELB, ORANGE)[k % 2])
    u = f - KNALL
    if 0 <= u < 40:
        for k in range(20):
            w = k * math.pi / 10
            r = (14 if k % 2 else 9) * (1 - math.exp(-u / 9))
            bild.setze(34 + r * math.cos(w) * 1.5, 5 + r * math.sin(w) * 0.7 + u * u * 0.004, BUNT[k % 5])


bilder = szene("schneefeld", [
    fig("schneemann", P(0, 48, **L), P(KNALL, 48, **L), P(KNALL + 2, 48, bewegung="huepfen", **L), P(KNALL + 20, 48, **L), P(250, 48)),
    fig("wichtel", P(30, -8, **R), P(112, 38, **R), P(124, 30, **L), P(130, 30, bewegung="wackeln", **R), P(ZUEND, 30, **R), P(ZUEND + 14, 16, **L), P(KNALL, 16, **R), P(KNALL + 4, 16, bewegung="huepfen", **R), P(250, 16))],
    [eff("ausruf", 126, 18, 29, 1), eff("konfetti", KNALL + 6, 44, 34, 0), eff("herz", 224, 24, 22, 2)], ende=250, hinten=hinten, extra=extra)

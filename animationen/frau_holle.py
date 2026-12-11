"""Frau Holle schüttelt oben ihr Kissen aus, und unten schneit es. Sie schüttelt so kräftig, dass vom Häuschen nur noch der Schornstein herausschaut."""
import math

from basis import GELB, ROT, WEISS
from szene import eff, gestalt, szene, zwischen

NAME = "frau_holle"
TITEL = "Frau Holle"
MODELL = "Opus 5.5"

START, ENDE = 34, 180
FLOCKEN = [(k * 11 % 26 - 13, k * 17 % 60, 0.7 + k % 3 * 0.2) for k in range(7)]


def hinten(bild, f, leer):
    for b in (bild, leer):                      # die Wolke, auf der sie steht
        for x0, y0, r in ((4, 9, 4), (10, 8, 4), (17, 9, 4), (23, 10, 3)):
            for y in range(y0 - r, 12):
                for x in range(x0 - r, x0 + r + 1):
                    if (x - x0) ** 2 + (y - y0) ** 2 <= r * r + 1 and y >= 7:
                        b.setze(x, y, (150, 165, 215) if y > 9 else (205, 215, 245))
    for x in range(64):                         # das Tal
        for y in range(15, 16):
            for b in (bild, leer):
                b.setze(x, y, (90, 105, 160))
    # das Häuschen
    for b in (bild, leer):
        b.rechteck(45, 10, 11, 5, (130, 60, 20))
        for k in range(4):
            b.rechteck(43 + k, 9 - k, 15 - 2 * k, 1, (190, 40, 20))
        b.rechteck(52, 3, 3, 5, (200, 80, 50))
        b.rechteck(47, 11, 2, 2, (255, 200, 80))
        b.rechteck(51, 11, 3, 4, (70, 30, 10))
    hoch = round(zwischen(f, 60, ENDE, 0, 9))
    if f >= 60:                                 # der Schnee wächst
        for x in range(28, 64):
            h = min(hoch, (x - 27) * 2)
            bild.rechteck(x, 16 - h, 1, h, WEISS)
    rauch = f // 8
    for k in range(3):
        y = 2 - (rauch + k * 2) % 5
        bild.setze(53 + (rauch // 3 + k) % 2, y, (95, 95, 115))


def extra(bild, f, leer):
    schuettelt = START <= f < ENDE
    hoch = (0, 2, 4, 2)[f // 6 % 4] if schuettelt else 1
    z, farben = gestalt("mama")
    farben = {**farben, "d": (60, 90, 230), "a": (215, 220, 235)}
    bild.figur(8, 0, z, farben, spiegeln=False)
    for b in range(2):                          # Arme
        bild.linie(12, 4 + b, 15, 5 - hoch // 2 + b, (214, 173, 143))
    # das Kissen
    ky = 4 - hoch
    bild.rechteck(15, ky + 1, 9, 5, WEISS)
    bild.rechteck(16, ky, 7, 7, WEISS)
    bild.rechteck(17, ky + 2, 5, 3, (255, 150, 190))
    if START <= f < ENDE + 24:                  # Federn werden zu Flocken
        for k, (dx, versatz, tempo) in enumerate(FLOCKEN):
            u = (f * tempo + versatz) % 60
            if f - START < u / tempo or f - u / tempo > ENDE:
                continue
            x = 24 + u * 0.75 + dx * 0.5 + 1.5 * math.sin(u / 7 + k)
            y = 2 + u * 0.27
            bild.setze(x, y, WEISS)


bilder = szene("himmel", [], [eff("ausruf", ENDE + 6, 20, 48, 1), eff("frage", ENDE + 22, 24, 28, 0), eff("herz", ENDE + 40, 18, 28, 1)], ende=240, hinten=hinten, extra=extra)

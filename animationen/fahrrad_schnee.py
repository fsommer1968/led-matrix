"""Ein Radfahrer wagt sich durch den frischen Neuschnee und fährt wilde Schlangenlinien. Am Ende landet er kopfüber im Schneehaufen – nur die Beine schauen noch heraus."""
from szene import eff, szene
from _winterbild import winterhimmel
import math

NAME = "fahrrad_schnee"
TITEL = "Mit dem Rad im Schnee"
MODELL = "Opus 5.5"

PLUMPS = 150
RAD, RAHMEN, JACKE, HOSE, HAUT = (40, 40, 45), (220, 40, 40), (40, 160, 90), (50, 60, 120), (220, 180, 150)
SPUR = (200, 210, 230)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=12)
        b.rechteck(48, 6, 12, 6, (240, 245, 255))       # Schneehaufen
        b.rechteck(50, 4, 8, 2, (240, 245, 255))


def pos(f):
    x = -8 + f * 0.36
    return x, 12 + round(math.sin(f / 7))


def rad(bild, x, y):
    for cx in (x, x + 5):
        bild.rechteck(cx - 1, y - 1, 3, 3, RAD)
        bild.setze(cx, y, (150, 150, 160))
    bild.linie(x, y, x + 5, y, RAHMEN)
    bild.linie(x + 2, y, x + 1, y - 3, RAHMEN)
    bild.rechteck(x + 1, y - 7, 3, 4, JACKE)            # Fahrer
    bild.rechteck(x + 1, y - 9, 2, 2, HAUT)
    bild.setze(x + 3, y - 2, HOSE)


def extra(bild, f, leer):
    for g in range(0, min(f, PLUMPS), 2):               # Spur
        x, y = pos(g)
        bild.setze(round(x) + 2, y + 1 if y + 1 < 16 else 15, SPUR)
    if f < PLUMPS:
        x, y = pos(f)
        rad(bild, round(x), y - (0 if y < 13 else 1))
    else:
        bild.rechteck(50, 2, 1, 3, HOSE)                 # Beine schauen heraus
        bild.rechteck(53, 2, 1, 3, HOSE)
        bild.setze(50, 1 + (f // 6) % 2, RAD)
        bild.setze(53, 1 + (f // 6 + 1) % 2, RAD)
        bild.rechteck(43, 11, 3, 1, RAD)                 # Rad liegt davor
        bild.rechteck(40, 11, 3, 1, RAD)
        if f < PLUMPS + 14:
            for k in range(8):
                bild.setze(46 + k * 2, 3 - (f - PLUMPS) // 3 + k % 3, (240, 245, 255))


bilder = szene("kammer", [], [eff("ausruf", PLUMPS - 8, 12, 46, 0), eff("frage", PLUMPS + 40, 30, 52, 0), eff("stern", PLUMPS + 5, 15, 52, 2)],
               ende=240, hinten=hinten, extra=extra)

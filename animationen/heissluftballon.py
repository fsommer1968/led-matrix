"""Ein Heißluftballon schwebt über das Wintertal und sinkt auf eine Tanne zu. Im letzten Moment faucht der Brenner, und es geht wieder hinauf."""
import math

import baukasten as bk
from basis import GELB, ORANGE, ROT, WEISS
from szene import eff, szene, zwischen

NAME = "heissluftballon"
TITEL = "Der Heißluftballon"
MODELL = "Opus 5.5"

HUELLE = ["...rrwrr...", ".rrwwrwwrr.", "rrrwwrwwrrr", "rrrwwrwwrrr", "rrrwwrwwrrr", ".rrwwrwwrr.", "..rrwrwrr..", "...rwrwr..."]
FARBEN = {"r": ROT, "w": (255, 200, 0)}
HOEHE = [(0, 1), (40, 1), (96, 4.4), (104, 4.4), (126, -2), (160, -1), (200, 1), (254, 0)]


def wert(f):
    i = max(k for k, p in enumerate(HOEHE) if p[0] <= f)
    a, b = HOEHE[i], HOEHE[min(i + 1, len(HOEHE) - 1)]
    return zwischen(f, a[0], b[0], a[1], b[1]) if b[0] > a[0] else a[1]


def hinten(bild, f, leer):
    for b in (bild, leer):
        for x, h in ((6, 4), (36, 6), (58, 4)):
            bk._tanne(b, x, h)
    x = zwischen(f, 4, 250, -8, 72)
    breit = 3 + (wert(f) > 2)                   # der Schatten im Schnee
    bild.rechteck(round(x) - breit, 14, breit * 2 + 1, 1, (90, 105, 170))


def extra(bild, f, leer):
    x = round(zwischen(f, 4, 250, -8, 72))
    y = round(wert(f))
    bild.figur(x - 5, y, HUELLE, FARBEN)
    brennt = 96 <= f < 128 or 20 <= f < 30 or 180 <= f < 190
    if brennt:
        bild.rechteck(x - 1, y + 8 - f // 2 % 2, 3, 1 + f // 2 % 2, ORANGE)
        bild.setze(x, y + 8 - f // 2 % 2, GELB)
    for dx in (-2, 2):
        bild.setze(x + dx, y + 8, (150, 150, 160))
    bild.rechteck(x - 2, y + 9, 5, 2, (170, 85, 20))
    bild.setze(x - 1, y + 8, (214, 173, 143))   # zwei Köpfe im Korb
    if not brennt:
        bild.setze(x + 1, y + 8, (214, 173, 143))
    if 104 <= f < 118:                          # der Korb streift die Tannenspitze
        for k in range(6):
            bild.setze(36 + (k - 2.5) * (f - 104) / 2, 8 + (f - 104) * (k % 3) / 5, WEISS)


bilder = szene("schneefeld", [], [eff("ausruf", 92, 18, 40, 3)], hinten=hinten, extra=extra)

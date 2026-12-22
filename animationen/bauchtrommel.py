"""Der dicke Bär trommelt sich auf den Bauch, und bei jedem Bumm zischt am anderen Ende der Wiese eine Rakete los. Er trommelt immer wilder, und beim letzten großen Bumm hüpft ihm ein Sternchen aus dem Mund."""
import math

from szene import eff, sternchen, szene
from _buehne import draussen, rakete

NAME = "bauchtrommel"
TITEL = "Die Bauchtrommel"
MODELL = "Opus 5.6"

HIMMEL = (12, 18, 72)
FELL, FELL_H, BAUCH, NASE = (190, 115, 55), (235, 180, 115), (255, 225, 175), (40, 20, 20)
BX = 12                                                 # Mitte des Bären
SCHLAEGE = [20, 42, 62, 80, 96, 110, 122, 132, 141, 149]
FARBEN = [(255, 80, 90), (90, 230, 120), (255, 210, 60), (110, 200, 255), (255, 120, 220), (255, 160, 60)]
ZIEL = [(38, 5), (55, 4), (46, 5), (33, 4), (58, 5), (42, 4), (52, 5), (36, 5), (58, 4), (46, 5)]
HOLT, BUMM, HICKS, STAUNT, ENDE = 158, 176, 194, 214, 250


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)


def baer(bild, f):
    letzter = max([t for t in SCHLAEGE + [BUMM] if t <= f], default=-99)
    n = len([t for t in SCHLAEGE if t <= f])
    u = f - letzter
    trifft = u < 5
    dick = 1 if u < 3 else 0
    grosser = letzter == BUMM and u < 14
    x, y = BX, 0
    if grosser:
        x += (f // 2) % 2
    # Ohren und Kopf
    for s in (-1, 1):
        bild.rechteck(x + s * 4 - 1, y, 3, 2, FELL)
        bild.setze(x + s * 4, y + 1, FELL_H)
    bild.rechteck(x - 4, y + 1, 9, 5, FELL)
    bild.rechteck(x - 5, y + 2, 11, 3, FELL)
    bild.rechteck(x - 2, y + 3, 5, 3, FELL_H)
    bild.rechteck(x - 1, y + 3, 3, 1, NASE)
    if HICKS <= f < HICKS + 8:
        bild.rechteck(x - 1, y + 4, 3, 2, (190, 30, 60))
    elif trifft or f >= STAUNT:
        bild.rechteck(x - 1, y + 5, 3, 1, (190, 30, 60))
    elif HOLT <= f < BUMM:
        bild.setze(x, y + 5, (190, 30, 60))
    for ax in (x - 4, x + 3):
        if HICKS - 8 <= f < STAUNT + 10 or grosser:
            bild.rechteck(ax, y + 2, 2, 2, (255, 255, 255))
            bild.setze(ax + 1, y + 2 + (1 if f < HICKS else 0), NASE)
        else:
            bild.rechteck(ax + (1 if ax > x else 0), y + (1 if trifft else 2), 1, 2, NASE)
    # Leib
    b = 7 + dick
    bild.rechteck(x - b + 1, y + 6, 2 * b - 1, 8, FELL)
    bild.rechteck(x - b, y + 8, 2 * b + 1, 5, FELL)
    bild.rechteck(x - 4 - dick, y + 7, 9 + 2 * dick, 6, BAUCH)
    bild.setze(x, y + 11, FELL)
    bild.rechteck(x - 6, y + 13, 4, 2, FELL)
    bild.rechteck(x + 3, y + 13, 4, 2, FELL)
    # die Tatzen trommeln abwechselnd, zuletzt beide zugleich
    for s in (-1, 1):
        dran = letzter == BUMM or (n % 2 == 0) == (s > 0)
        unten = (trifft and dran and letzter > 0)
        oben = HOLT <= f < BUMM
        if oben:
            bild.rechteck(x + s * 8 - 1, y + 2, 3, 5, FELL)
            bild.rechteck(x + s * 8 - 1, y + 1, 3, 2, FELL_H)
        elif unten:
            for k in range(3):
                bild.rechteck(x + s * (7 - k) - (1 if s < 0 else 0), y + 7 + k, 2, 2, FELL)
            bild.rechteck(x + s * 3 - 1, y + 9, 3, 2, FELL_H)
        else:
            bild.rechteck(x + s * 8 - 1, y + 6, 3, 4, FELL)
            bild.rechteck(x + s * 9 - 1, y + 5, 3, 2, FELL_H)
    if trifft and letzter > 0:                          # Bumm!
        for s in (-1, 1):
            r = 11 + u + (2 if grosser else 0)
            for d in (-1, 0, 1):
                xx = x + s * (r - abs(d))
                if xx >= 0:
                    bild.setze(xx, y + 10 + 2 * d, (255, 235, 90))


def extra(bild, f, leer):
    for n, t in enumerate(SCHLAEGE):
        x, y = ZIEL[n]
        rakete(bild, f, t, x, y, FARBEN[n % 6], 4, 11)
    for n, (x, y) in enumerate(((33, 5), (45, 4), (57, 5))):
        rakete(bild, f, BUMM + 1 + n, x, y, FARBEN[n], 5, 11)
    baer(bild, f)
    if f >= HICKS:                                      # hicks, ein Sternchen
        u = f - HICKS
        if u < 26:
            x = BX + 2 + u * 1.0
            y = 5 - 0.42 * u + 0.022 * u * u
        else:
            x = BX + 28
            y = 9 - abs(2.5 * math.sin((u - 26) * 0.3)) * max(0, 1 - (u - 26) / 40)
        sternchen(bild, round(x), max(1, round(y)))


bilder = szene("kammer", [], [eff("ausruf", HICKS + 4, 20, 24, 0)], ende=ENDE, hinten=hinten, extra=extra)

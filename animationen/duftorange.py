"""Die Orange wird Nelke für Nelke gespickt, bis sie lächelt. Dann zieht der Duft durchs Zimmer, und alle kommen schnuppern."""
import math

from basis import ROT, WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "duftorange"
TITEL = "Die Duftorange"
MODELL = "Opus 5.5"

NELKEN = [(-3, -2), (-2, -2), (2, -2), (3, -2), (-4, 2), (-3, 3), (-2, 4), (-1, 4), (0, 4), (1, 4), (2, 4), (3, 3), (4, 2)]
ERST, TAKT = 30, 8
FERTIG = ERST + TAKT * len(NELKEN)
CX, CY = 32, 7


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.kreis(CX, CY, 6, (255, 130, 0))
        b.rechteck(CX - 4, CY - 4, 3, 1, (255, 190, 90))
        b.rechteck(CX - 5, CY - 3, 1, 2, (255, 190, 90))


def extra(bild, f, leer):
    for n, (dx, dy) in enumerate(NELKEN):
        t = ERST + TAKT * n
        if f >= t:
            bild.setze(CX + dx, CY + dy, (70, 25, 5))
        elif f >= t - 6:                        # die nächste Nelke fliegt heran
            p = (f - t + 6) / 6
            bild.setze(round(22 + (CX + dx - 22) * p), round(9 + (CY + dy - 9) * p), (200, 120, 60))
            bild.setze(round(22 + (CX + dx - 22) * p) - 1, round(9 + (CY + dy - 9) * p), (120, 60, 20))
    if f >= FERTIG + 6:                         # die rote Schleife
        for dx in (-2, -1, 1, 2):
            bild.setze(CX + dx, 0 + (abs(dx) == 1), ROT)
    if f >= FERTIG + 14:                        # der Duft
        for s in (-1, 1):
            for k in range(3):
                u = (f * 0.4 + k * 8) % 24
                for q in range(4):
                    x = CX + s * (8 + u + q)
                    y = 6 + 1.5 * math.sin((u + q) / 2) - k
                    bild.setze(x, y, (255, 160, 60) if u < 14 else (130, 70, 30))


bilder = szene("kammer", [
    fig("kind_pink", P(4, -6, **R), P(24, 20, **R), P(30, 20, bewegung="wackeln", **R), P(FERTIG, 20, **R), P(FERTIG + 10, 14, haltung="jubelt", **R), P(FERTIG + 20, 8, **R), P(250, 8)),
    fig("hund", P(FERTIG + 20, 74, **L), P(FERTIG + 56, 47, **L), P(FERTIG + 60, 47, bewegung="wackeln", **L), P(250, 47)),
    fig("maeuschen", P(FERTIG + 44, 72, **L), P(FERTIG + 70, 59, **L), P(250, 59, **L))],
    [eff("stern", FERTIG, 18, 44, 1), eff("herz", FERTIG + 30, 24, 14, 1), eff("herz", FERTIG + 64, 24, 48, 1), eff("herz", FERTIG + 80, 22, 58, 1)], ende=250, hinten=hinten, extra=extra)

"""Über dem Packeis im hohen Norden leuchtet zu Neujahr ein Feuerwerk auf. Die Eisbärin und ihr Junges setzen sich auf die Scholle und schauen staunend nach oben."""
from szene import P, L, eff, fig, szene
from _winterbild import winterhimmel
import math

NAME = "eisbaer_feuerwerk"
TITEL = "Eisbären und Feuerwerk"
MODELL = "Opus 5.5"

EIS, WASSER, BAER = (230, 238, 250), (15, 35, 80), (245, 245, 235)
RAKETEN = [(30, 18, (255, 90, 90)), (75, 46, (120, 220, 255)), (115, 30, (255, 210, 60)), (155, 52, (200, 130, 255)), (195, 12, (130, 255, 150))]


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=16)
        b.rechteck(0, 12, 64, 4, WASSER)
        b.rechteck(8, 11, 48, 3, EIS)


def extra(bild, f, leer):
    for t, x, farbe in RAKETEN:
        u = f - t
        if 0 <= u < 10:
            bild.setze(x, 10 - u, (255, 230, 180))
        elif 10 <= u < 34:
            r = (u - 10) / 5
            for k in range(10):
                w = k * math.pi / 5
                bild.setze(round(x + r * math.cos(w)), round(2 + r * math.sin(w) * 0.8), farbe if u < 28 else tuple(c // 2 for c in farbe))
    x = 24                                              # Junges
    bild.rechteck(x, 8, 5, 3, BAER)
    bild.rechteck(x - 2, 7, 3, 2, BAER)
    bild.setze(x - 2, 8 - (f // 30) % 2, (20, 20, 20))
    bild.setze(x - 1, 6, BAER)


bilder = szene("kammer", [fig("eisbaer_gross", P(0, 72, y=11, **L), P(40, 40, y=11, **L), P(50, 40, y=11, haltung="schnuppert", **L), P(240, 40, y=11, haltung="schnuppert", **L))],
               [eff("herz", 210, 30, 32, 3)], ende=240, hinten=hinten, extra=extra)

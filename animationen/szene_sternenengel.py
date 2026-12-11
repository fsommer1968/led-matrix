"""Ein Engel fliegt über den Nachthimmel und zündet einen Stern nach dem anderen an. Am Ende singt er unter ihnen."""
import math

from basis import GELB, WEISS
from szene import L, P, eff, fig, sternchen, szene

NAME = "szene_sternenengel"
TITEL = "Ein Engel zündet die Sterne an"
MODELL = "Opus 5.5"


STERNE = [(8, 3), (19, 5), (31, 2), (43, 5), (55, 3)]


def extra(bild, f, leer):
    for n, (sx, sy) in enumerate(STERNE):
        t = round(110 * (sx + 10) / 84)
        if f >= t:
            u = f - t
            gross = u < 10 or (f // 10 + n) % 4 != 0
            sternchen(bild, sx, sy, gross, GELB if u >= 5 else WEISS)
            if u < 8:
                for k in range(8):
                    bild.setze(sx + 3 * math.cos(k * math.pi / 4), sy + 3 * math.sin(k * math.pi / 4), WEISS)

bilder = szene("himmel", [
    fig("engel", P(0, -6, y=13, bewegung="schweben"), P(110, 74, y=13)),
    fig("engel", P(130, 74, y=13, bewegung="schweben"), P(180, 32, y=13, haltung="singt", bewegung="schweben", **L), P(254, 32, y=13))],
    [eff("note", 185, 30, 25, 9), eff("note", 205, 30, 39, 9), eff("note", 222, 30, 25, 9)], hinten=extra)

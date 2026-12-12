"""Drei Spatzen sitzen auf einem Ast, das Thermometer fällt immer tiefer. Einer nach dem anderen plustert sich zur runden Federkugel auf – der letzte zittert lange, dann auch er."""
from szene import L, P, R, eff, fig, szene
from _winterbild import winterhimmel

NAME = "spatzen_plustern"
TITEL = "Aufgeplustert"
MODELL = "Opus 5.5"

KUGEL = (60, 100, 170)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=14)
        b.rechteck(0, 9, 52, 1, (110, 70, 40))             # Ast
        b.rechteck(0, 8, 3, 3, (110, 70, 40))
        b.rechteck(57, 1, 3, 12, (240, 240, 240))          # Thermometer
        b.rechteck(57, 12, 3, 2, (230, 30, 30))
    stand = max(2, 10 - f // 18)
    bild.rechteck(58, 13 - stand, 1, stand, (230, 30, 30))


def spatz(x, t, zittern=False):
    bahn = [P(0, x, y=8, **R)]
    if zittern:
        bahn.append(P(KUGEL[1] + 10, x, y=8, bewegung="wackeln", **R))
    bahn += [P(t, x, y=8, haltung="kugel", **R), P(240, x, y=8, haltung="kugel", **R)]
    return fig("spatz", *bahn)


bilder = szene("kammer", [spatz(10, KUGEL[0]), spatz(25, KUGEL[1]), spatz(40, KUGEL[2], zittern=True)],
               [eff("funken", KUGEL[0], 12, 10, 3), eff("funken", KUGEL[1], 12, 25, 3), eff("frage", KUGEL[1] + 14, 30, 40, 0),
                eff("funken", KUGEL[2], 12, 40, 3), eff("herz", KUGEL[2] + 20, 30, 25, 0)],
               wetter="schnee", ende=240, hinten=hinten)

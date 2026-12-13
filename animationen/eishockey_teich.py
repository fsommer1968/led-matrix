"""Kinder spielen Eishockey auf dem zugefrorenen Teich. Ein kräftiger Schlag – der Puck fliegt weit in den Schnee, und der Hund bringt ihn stolz zurück."""
from szene import P, R, L, eff, fig, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "eishockey_teich"
TITEL = "Eishockey auf dem Teich"
MODELL = "Opus 5.5"

SCHUSS = 90
PUCK = [(0, 14, 13), (40, 30, 13), (60, 20, 13), (SCHUSS, 26, 13), (SCHUSS + 10, 46, 9), (SCHUSS + 18, 58, 12), (SCHUSS + 60, 58, 12), (SCHUSS + 90, 32, 12), (240, 32, 12)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=11)
        b.rechteck(0, 12, 50, 3, (180, 220, 245))       # Teich
        for x in (4, 44):
            b.rechteck(x, 10, 1, 3, (220, 30, 30))      # Tor


def extra(bild, f, leer):
    x, y = pfad(f, PUCK)
    if SCHUSS + 60 <= f < SCHUSS + 90:
        y = 9
    bild.rechteck(round(x), round(y), 2, 1, (20, 20, 20))


bilder = szene("kammer", [
    fig("kind_rot", P(0, 10, **R), P(40, 26, **R), P(60, 16, **R), P(SCHUSS, 22, **R), P(240, 22, **R)),
    fig("kind_pink", P(0, 40, **L), P(SCHUSS, 36, **L), P(SCHUSS + 2, 36, haltung="jubelt", **L), P(SCHUSS + 30, 36, **L), P(240, 36, haltung="jubelt", **L)),
    fig("hund", P(0, 74, **L), P(SCHUSS + 20, 74, **L), P(SCHUSS + 55, 60, **L), P(SCHUSS + 90, 36, **L), P(SCHUSS + 95, 36, haltung="sitzt", **L), P(240, 36, haltung="sitzt", **L))],
    [eff("ausruf", SCHUSS + 10, 20, 40, 0), eff("herz", SCHUSS + 100, 30, 26, 0)],
    ende=240, hinten=hinten, extra=extra)

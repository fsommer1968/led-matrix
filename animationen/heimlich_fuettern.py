"""Am Festtisch sitzt der Hund und bettelt mit großen Augen. Opa schaut nach links und rechts – und lässt heimlich ein Stück Braten fallen."""
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "heimlich_fuettern"
TITEL = "Heimlich gefüttert"
MODELL = "Opus 5.5"

SCHAUEN, FALLEN, ERTAPPT = 60, 110, 150
BRATEN = (170, 90, 40)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(6, 9, 30, 1, (235, 235, 245))
        b.rechteck(8, 10, 1, 4, (120, 72, 36))
        b.rechteck(33, 10, 1, 4, (120, 72, 36))


def extra(bild, f, leer):
    bild.rechteck(18, 6, 7, 3, BRATEN)
    bild.setze(20, 5, (255, 255, 255))
    if FALLEN <= f < FALLEN + 14:                       # das Stück fällt
        bild.rechteck(37, round(zwischen(f, FALLEN, FALLEN + 8, 8, 12)), 2, 1, BRATEN)


bilder = szene("kammer", [
    fig("mama", P(0, 12, **R), P(ERTAPPT, 12, **R), P(ERTAPPT + 4, 12, haltung="steht", bewegung="wackeln", **R), P(240, 12, **R)),
    fig("opa", P(0, 30, **R), P(SCHAUEN, 30, **L), P(SCHAUEN + 14, 30, **R), P(SCHAUEN + 28, 30, **L), P(FALLEN - 10, 30, **R), P(ERTAPPT, 30, **L), P(ERTAPPT + 30, 30, bewegung="wackeln", **L), P(240, 30, **L)),
    fig("hund", P(0, 44, haltung="sitzt", **L), P(FALLEN, 44, haltung="sitzt", bewegung="wackeln", **L), P(FALLEN + 4, 40, haltung="steht", **L), P(FALLEN + 16, 44, haltung="sitzt", bewegung="wackeln", **L), P(240, 44, haltung="sitzt", **L))],
    [eff("herz", 20, 30, 44, 2), eff("frage", SCHAUEN + 4, 30, 30, 0), eff("stern", FALLEN + 10, 20, 40, 2), eff("frage", ERTAPPT + 4, 30, 12, 0), eff("herz", ERTAPPT + 40, 30, 44, 2)],
    ende=240, hinten=hinten, extra=extra)

"""Der Weihnachtsmann parkt seinen Schlitten im Halteverbot und bringt schnell ein Geschenk weg. Als er zurückkommt, klemmt ein Strafzettel am Schlitten."""
from basis import WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "strafzettel"
TITEL = "Der Strafzettel"
MODELL = "Opus 5.5"

LANDUNG, ZETTEL, ZURUECK, ABFLUG = 30, 118, 156, 204


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(6, 5, 1, 9, (150, 150, 160))         # Halteverbot
        b.rechteck(4, 1, 5, 5, (220, 20, 30))
        b.rechteck(5, 2, 3, 3, (30, 60, 200))
        for d in range(3):
            b.setze(5 + d, 2 + d, (220, 20, 30))
            b.setze(7 - d, 2 + d, (220, 20, 30))


def extra(bild, f, leer):
    if ZETTEL <= f:
        if f < ABFLUG:
            bild.rechteck(26, 7, 2, 2, WEISS)
        elif f < ABFLUG + 36:                           # der Zettel flattert hinterher
            x = round(zwischen(f, ABFLUG, ABFLUG + 36, 24, 50))
            y = round(zwischen(f, ABFLUG, ABFLUG + 36, 8, -2))
            bild.rechteck(x, y + (f // 3) % 2, 2, 2, WEISS)


bilder = szene("strasse", [
    fig("weihnachtsschlitten", P(0, -10, y=4, **R), P(LANDUNG, 22, y=13, **R)),
    fig("schlitten", P(LANDUNG + 1, 22, **R), P(ABFLUG - 1, 22, **R)),
    fig("weihnachtsmann", P(LANDUNG + 1, 30, **R), P(LANDUNG + 30, 70, **R), P(ZURUECK - 20, 70, **L), P(ZURUECK, 34, **L), P(ZURUECK + 4, 34, haltung="steht", bewegung="wackeln", **L), P(ZURUECK + 30, 34, **L), P(ABFLUG - 1, 28, **L)),
    fig("weihnachtsschlitten", P(ABFLUG, 22, y=13, **R), P(ABFLUG + 36, 80, y=2, **R)),
    fig("nachtwaechter", P(70, 74, **L), P(92, 34, **L), P(96, 34, bewegung="wackeln", **L), P(ZETTEL, 34, **L), P(ZETTEL + 4, 34, **R), P(ZETTEL + 30, 74, **R))],
    [eff("frage", 96, 20, 34, 0), eff("ausruf", ZURUECK + 4, 16, 34, 0), eff("frage", ZURUECK + 22, 24, 34, 0), eff("stern", ABFLUG + 24, 20, 50, 2)],
    wetter="schnee", ende=244, hinten=hinten, extra=extra)

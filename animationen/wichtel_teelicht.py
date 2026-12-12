"""Drei Wichtel sitzen um ein Teelicht wie um ein Lagerfeuer und wärmen sich die Hände. Einer röstet sogar ein winziges Marshmallow am Spieß."""
from basis import WEISS
from szene import L, P, R, eff, fig, flamme, mischen, szene, zwischen

NAME = "wichtel_teelicht"
TITEL = "Das Wichtel-Lagerfeuer"
MODELL = "Opus 5.5"

ROESTEN, FERTIG = 80, 150


def extra(bild, f, leer):
    for y in range(4, 14):                              # warmer Schein
        for x in range(20, 44):
            d = ((x - 31.5) / 12) ** 2 + ((y - 11) / 7) ** 2
            if d < 1:
                bild.setze(x, y, mischen(bild.hole(x, y), (255, 170, 80), 0.25 * (1 - d)))
    bild.rechteck(30, 11, 4, 2, (190, 190, 200))        # das Teelicht
    bild.rechteck(31, 10, 2, 1, WEISS)
    flamme(bild, f, 31, 10)
    if ROESTEN <= f:                                    # Spieß mit Marshmallow
        bild.linie(41, 9, 35, 7, (150, 100, 50))
        farbe = mischen(WEISS, (190, 120, 50), zwischen(f, ROESTEN + 20, FERTIG, 0, 1))
        bild.rechteck(34, 6, 2, 2, farbe)


bilder = szene("kammer", [
    fig("wichtel", P(0, 22, haltung="jubelt", **R), P(240, 22, haltung="jubelt", **R)),
    fig("wichtel", P(0, -6, **R), P(30, 27, y=13, **R), P(34, 27, haltung="jubelt"), P(240, 27, haltung="jubelt")),
    fig("wichtel", P(0, 70, **L), P(ROESTEN - 10, 44, **L), P(FERTIG, 44, **L), P(FERTIG + 6, 44, haltung="jubelt"), P(240, 44, haltung="jubelt"))],
    [eff("herz", 50, 30, 24, 0), eff("stern", FERTIG + 2, 20, 35, 2), eff("herz", FERTIG + 10, 30, 44, 0)],
    ende=240, extra=extra)

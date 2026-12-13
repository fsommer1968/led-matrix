"""Heiligabend herrscht über den Dächern dichter Verkehr: Drei Schlitten stauen sich am Himmel. Ein Engel regelt mit seiner Kelle, und bei Grün sausen alle weiter."""
from szene import P, R, eff, fig, szene
from _winterbild import winterhimmel

NAME = "schlittenstau"
TITEL = "Stau am Himmel"
MODELL = "Opus 5.5"

GRUEN = 130
ROT_, GR = (230, 30, 30), (40, 200, 70)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=16)
        for x in range(0, 64, 11):                      # Dächer
            for i in range(3):
                b.rechteck(x + i, 13 + i, 9 - 2 * i, 1, (70, 40, 35))
            b.rechteck(x + 1, 12, 7, 1, (235, 240, 255))


def extra(bild, f, leer):
    bild.rechteck(55, 1, 1, 4, (200, 200, 200))         # Kelle
    bild.rechteck(54, 0, 3, 2, GR if f >= GRUEN else ROT_)


def schlitten(x, verz):
    return fig("schlitten", P(0, x - 40, y=9, **R), P(40 + verz, x, y=9, **R), P(GRUEN + verz, x, y=9, bewegung="wackeln", **R), P(GRUEN + 50 + verz, x + 60, y=9, **R))


bilder = szene("kammer", [schlitten(36, 0), schlitten(23, 8), schlitten(10, 16),
                          fig("engel", P(0, 54, y=11, haltung="singt", **R), P(240, 54, y=11, haltung="singt", **R))],
               [eff("frage", 80, 25, 23, 0), eff("ausruf", GRUEN, 15, 54, 0), eff("herz", GRUEN + 60, 40, 54, 0)],
               ende=240, hinten=hinten, extra=extra)

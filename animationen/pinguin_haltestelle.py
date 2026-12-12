"""Drei Pinguine warten ordentlich an der Haltestelle. Der Bus kommt: eine Eisscholle treibt heran, die Pinguine hüpfen auf und schippern winkend davon."""
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "pinguin_haltestelle"
TITEL = "Die Haltestelle"
MODELL = "Opus 5.5"

KOMMT, AB = 80, 150
WASSER = (30, 70, 140)
SCHOLLE = (225, 240, 255)


def sx(f):
    if f < KOMMT:
        return round(zwischen(f, 20, KOMMT, 70, 34))
    if f < AB:
        return 34
    return round(zwischen(f, AB, 240, 34, 70))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 12, (110, 160, 220))
        b.rechteck(0, 12, 64, 4, WASSER)
        b.rechteck(0, 11, 32, 5, (215, 225, 250))      # Eisrand
        b.rechteck(4, 2, 1, 9, (120, 120, 130))        # Haltestellenschild
        b.kreis(4, 2, 2, (40, 160, 60))
        b.setze(4, 2, (255, 255, 255))


def extra(bild, f, leer):
    x = sx(f)
    bild.rechteck(x, 11, 24, 2, SCHOLLE)
    if f % 12 < 6:
        bild.setze(x - 1, 13, (200, 220, 255))


def ping(k):
    x0 = 10 + 7 * k
    an = 36 + 7 * k
    return fig("pinguin", P(0, x0, y=11, **R), P(KOMMT, x0, y=11, **R),
               P(KOMMT + 20 + 10 * k, x0, y=11, haltung="jubelt"), P(KOMMT + 30 + 10 * k, an, y=11, bogen=5, haltung="jubelt"),
               P(AB, an, y=11, haltung="jubelt"), *[P(t, sx(t) + 2 + 7 * k, y=11, haltung="jubelt") for t in range(AB + 10, 241, 15)])


bilder = szene("kammer", [ping(0), ping(1), ping(2)],
    [eff("frage", 30, 30, 18, 0), eff("ausruf", KOMMT, 16, 18, 0), eff("herz", AB + 20, 30, 46, 0)],
    ende=240, hinten=hinten, extra=extra)

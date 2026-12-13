"""Zwei Mäuse stellen einen Tannenzweig in einen Fingerhut und schmücken ihn mit Krümeln und Perlen. Zum Schluss kommt ein winziger Stern auf die Spitze."""
from szene import L, P, R, eff, fig, sternchen, szene

NAME = "maeusebaum"
TITEL = "Der Mäuse-Christbaum"
MODELL = "Opus 5.5"

SCHMUCK = (((30, 8), 50, (230, 30, 30)), ((33, 10), 80, (255, 210, 0)), ((29, 11), 110, (0, 160, 255)), ((32, 6), 140, (230, 30, 30)), ((34, 12), 160, (255, 0, 160)))
STERN = 190


def hinten(bild, f, leer):
    for b in (bild, leer):
        for y in range(4, 13):                          # Zweig
            w = (y - 3) // 2
            b.rechteck(31 - w, y, 2 * w + 1, 1, (0, 120, 40) if y % 2 else (0, 150, 50))
        b.rechteck(29, 12, 5, 2, (190, 190, 200))      # Fingerhut


def extra(bild, f, leer):
    for (x, y), t, farbe in SCHMUCK:
        if f >= t:
            bild.setze(x, y, farbe)
    if f >= STERN:
        sternchen(bild, 31, 3, gross=f // 6 % 3 != 0)


links = [P(0, -6, **R), P(30, 18, **R)] + [p for (_, t, _) in SCHMUCK[0::2] for p in (P(t - 6, 22, **R), P(t, 24, **R), P(t + 10, 18, **R))]
rechts = [P(0, 70, **L), P(40, 46, **L)] + [p for (_, t, _) in SCHMUCK[1::2] for p in (P(t - 6, 42, **L), P(t, 40, **L), P(t + 10, 46, **L))]
bilder = szene("kammer", [
    fig("maeuschen", *links, P(STERN - 10, 20, bogen=5, **R), P(STERN, 24, **R), P(STERN + 10, 18, haltung="sitzt", **R), P(240, 18, haltung="sitzt", **R)),
    fig("maeuschen", *rechts, P(STERN + 10, 44, haltung="sitzt", **L), P(240, 44, haltung="sitzt", **L))],
    [eff("herz", STERN + 14, 30, 18, 2), eff("herz", STERN + 22, 30, 44, 2)],
    ende=240, hinten=hinten, extra=extra)

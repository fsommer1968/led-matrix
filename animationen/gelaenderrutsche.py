"""Ein Wichtel setzt sich oben auf das Treppengeländer und saust hinunter. Mit Schwung landet er mitten im Berg aus Geschenken."""
from szene import P, R, eff, fig, szene

NAME = "gelaenderrutsche"
TITEL = "Die Geländerrutsche"
MODELL = "Opus 5.5"

LOS, PLUMPS = 60, 95
HOLZ = (150, 95, 45)
PAKETE = [(38, 10, 5, 3, (220, 40, 50)), (44, 9, 5, 4, (40, 120, 220)), (41, 7, 4, 3, (40, 170, 70)), (49, 10, 4, 3, (240, 190, 0))]


def gelaender(x):
    return 7 + (x - 4) * 6 // 30


def hinten(bild, f, leer):
    for b in (bild, leer):
        for x in range(0, 34, 4):                       # Stufen
            b.rechteck(x, gelaender(x) + 1, 4, 13 - gelaender(x), (90, 55, 30))
        b.linie(4, 7, 34, 13, HOLZ)
        for x in range(6, 34, 6):
            b.rechteck(x, gelaender(x), 1, 2, HOLZ)


def extra(bild, f, leer):
    for i, (x, y, w, h, farbe) in enumerate(PAKETE):
        dy = -2 if PLUMPS <= f < PLUMPS + 10 and i % 2 else 0
        bild.rechteck(x, y + dy, w, h, farbe)
        bild.rechteck(x + w // 2, y + dy, 1, h, (255, 255, 255))


bilder = szene("kammer", [
    fig("wichtel", P(0, 5, y=7, **R), P(LOS, 5, y=7, **R), P(PLUMPS - 10, 32, y=12, **R), P(PLUMPS, 43, y=7, bogen=3, **R), P(PLUMPS + 30, 43, y=9, **R), P(PLUMPS + 35, 43, y=9, haltung="jubelt", **R), P(240, 43, y=9, haltung="jubelt", **R))],
    [eff("ausruf", LOS - 5, 10, 5, 0), eff("stern", PLUMPS, 15, 43, 2), eff("herz", PLUMPS + 40, 40, 43, 0)],
    ende=240, hinten=hinten, extra=extra)

"""In der Heiligen Nacht kommen ein Hase, ein Fuchs und ein Schaf leise in den Stall. Sie legen sich friedlich zur Krippe, und der Stern leuchtet heller."""
from szene import P, R, L, eff, fig, sternchen, szene

NAME = "krippenbesuch"
TITEL = "Besuch an der Krippe"
MODELL = "Opus 5.5"


def extra(bild, f, leer):
    if f >= 150:
        sternchen(bild, 32, 0, gross=f // 5 % 2 == 0)


bilder = szene("stall", [
    fig("hase", P(0, -6, **R), P(50, 12, **R), P(70, 24, **R), P(80, 24, haltung="liegt", **R), P(240, 24, haltung="liegt", **R)),
    fig("fuchs", P(40, 72, **L), P(100, 46, haltung="schleicht", **L), P(120, 41, **L), P(130, 41, haltung="sitzt", **L), P(240, 41, haltung="sitzt", **L)),
    fig("schaf", P(80, 74, **L), P(140, 52, **L), P(150, 52, haltung="frisst", **L), P(240, 52, haltung="frisst", **L))],
    [eff("herz", 170, 30, 32, 5), eff("herz", 190, 30, 24, 7), eff("herz", 205, 30, 44, 6)],
    wetter="schnee", ende=240, extra=extra)

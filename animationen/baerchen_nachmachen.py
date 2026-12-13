"""Die Eisbärmutter stapft übers Eis, das Kleine tapst hinterher und macht alles nach: stehen bleiben, schnuppern, springen, hinlegen. Zum Schluss kuscheln beide."""
from basis import WEISS
from szene import L, P, R, eff, fig, szene

NAME = "baerchen_nachmachen"
TITEL = "Genau wie Mama"
MODELL = "Opus 5.5"


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 12, (120, 170, 225))
        b.rechteck(0, 12, 64, 4, (225, 235, 250))
        b.rechteck(0, 12, 64, 1, WEISS)


Y = dict(y=12)
bilder = szene("kammer", [
    fig("eisbaer_gross", P(0, -10, **Y, **R), P(40, 22, **Y, **R), P(50, 22, haltung="schnuppert", **Y, **R), P(70, 22, **Y, **R), P(80, 32, haltung="geht", bogen=6, **Y, **R),
        P(92, 38, **Y, **R), P(110, 38, haltung="duckt", **Y, **R), P(130, 38, **Y, **R), P(150, 44, haltung="liegt", **Y, **R), P(240, 44, haltung="liegt", **Y, **R)),
    fig("baerchen", P(10, -6, **Y, **R), P(56, 4, **Y, **R), P(66, 4, haltung="sitzt", **Y, **R), P(76, 4, **Y, **R), P(100, 12, **Y, **R), P(106, 18, bogen=4, **Y, **R),
        P(114, 22, **Y, **R), P(134, 22, haltung="sitzt", **Y, **R), P(150, 22, **Y, **R), P(172, 32, **Y, **R), P(178, 33, haltung="sitzt", **Y, **R), P(240, 33, haltung="sitzt", **Y, **R))],
    [eff("frage", 60, 20, 4, 0), eff("stern", 108, 14, 18, 3), eff("herz", 185, 30, 36, 2), eff("herz", 205, 30, 42, 2)],
    wetter="schnee", ende=240, hinten=hinten)

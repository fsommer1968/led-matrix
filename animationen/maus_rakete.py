"""Die kleine Maus hat ihre eigene winzige Silvesterrakete aufgestellt und zählt feierlich den Countdown. Die Rakete hüpft ein Stückchen hoch und macht ein einziges, stolzes Fünkchen."""
from szene import P, R, eff, fig, szene, sternchen
from _winterbild import winterhimmel

NAME = "maus_rakete"
TITEL = "Die Mäuserakete"
MODELL = "Opus 5.5"

ZAEHLT = (40, 70, 100)
ZUENDET, PUFF = 115, 150
ZIFFERN = {3: ["xxx", "..x", ".xx", "..x", "xxx"], 2: ["xxx", "..x", "xxx", "x..", "xxx"], 1: [".x.", "xx.", ".x.", ".x.", "xxx"]}


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def extra(bild, f, leer):
    for n, t in zip((3, 2, 1), ZAEHLT):
        if t <= f < t + 22:
            for dy, z in enumerate(ZIFFERN[n]):
                for dx, c in enumerate(z):
                    if c == "x":
                        bild.setze(19 + dx, 1 + dy, (255, 255, 255))
    if f < ZUENDET:
        y = 10
    elif f < PUFF:
        y = 10 - (f - ZUENDET) // 6
    else:
        y = None
    if y is not None:
        bild.rechteck(34, y, 1, 3, (220, 220, 230))
        bild.setze(34, y - 1, (230, 30, 40))
        if f >= ZUENDET - 10 and f % 4 < 2:
            bild.setze(34, y + 3, (255, 200, 60))
    elif f < PUFF + 30:
        sternchen(bild, 34, 3, gross=f < PUFF + 6, farbe=(255, 220, 120))


bilder = szene("kammer", [
    fig("maeuschen", P(0, -4, **R), P(30, 20, **R), P(ZUENDET + 5, 20, **R), P(ZUENDET + 6, 20, haltung="schreck", **R), P(PUFF, 20, haltung="schreck", **R), P(PUFF + 4, 20, bewegung="huepfen", **R), P(240, 20, bewegung="huepfen", **R))],
    [eff("frage", PUFF + 35, 20, 34, 4), eff("herz", PUFF + 55, 40, 20, 5)],
    ende=240, hinten=hinten, extra=extra)

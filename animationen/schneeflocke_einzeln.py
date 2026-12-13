"""Eine einzelne große Schneeflocke schwebt langsam vom Nachthimmel herab und dreht sich dabei. Sacht landet sie auf der Nase des Kindes, das staunend nach oben schaut."""
from szene import P, L, eff, fig, szene
from _winterbild import winterhimmel
import math

NAME = "schneeflocke_einzeln"
TITEL = "Die eine Schneeflocke"
MODELL = "Opus 5.5"

LANDET = 170
FLOCKE = (230, 240, 255)
NASE = (38, 7)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def extra(bild, f, leer):
    if f < LANDET:
        p = f / LANDET
        x = round(NASE[0] + 14 * math.sin(p * 7) * (1 - p) + 6 * (1 - p))
        y = round(-3 + (NASE[1] + 3) * p)
        bild.setze(x, y, FLOCKE)
        if (f // 8) % 2:
            for d in (1, 2):
                for dx, dy in ((d, 0), (-d, 0), (0, d), (0, -d)):
                    bild.setze(x + dx, y + dy, FLOCKE)
        else:
            for dx, dy in ((1, 1), (-1, -1), (1, -1), (-1, 1), (2, 2), (-2, -2), (2, -2), (-2, 2)):
                bild.setze(x + dx, y + dy, FLOCKE)
    elif f < LANDET + 40:
        bild.setze(*NASE, FLOCKE)
        if f < LANDET + 20:
            for dx, dy in ((1, 0), (-1, 0), (0, -1)):
                bild.setze(NASE[0] + dx, NASE[1] + dy, FLOCKE)


bilder = szene("kammer", [
    fig("kind_rot", P(0, 70, **L), P(40, 40, **L), P(LANDET, 40, **L), P(LANDET + 2, 40, haltung="jubelt", **L), P(240, 40, haltung="jubelt", **L))],
    [eff("ausruf", LANDET + 2, 15, 41, 0), eff("herz", LANDET + 30, 40, 40, 0)],
    ende=240, hinten=hinten, extra=extra)

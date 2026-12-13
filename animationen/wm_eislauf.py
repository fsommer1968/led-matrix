"""Der Weihnachtsmann gleitet auf Schlittschuhen über den gefrorenen Teich und dreht eine elegante Pirouette. Dann rutscht er aus, plumps – und lacht mit den Kindern."""
from basis import WEISS
from szene import L, P, R, eff, fig, gestalt, szene

NAME = "wm_eislauf"
TITEL = "Pirouette mit Plumps"
MODELL = "Opus 5.5"

DREH, PLUMPS, AUF = 70, 120, 170
LIEGT, LF = gestalt("weihnachtsmann", liegend=True)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 12, (8, 10, 40))
        b.rechteck(0, 12, 64, 4, (150, 200, 240))
        b.rechteck(0, 12, 64, 1, (220, 240, 255))


def extra(bild, f, leer):
    if PLUMPS <= f < AUF:
        bild.figur(30, 14 - len(LIEGT), LIEGT, LF)


dreh = [P(DREH + k * 4, 32, y=12, **(L if k % 2 else R)) for k in range(12)]
bilder = szene("kammer", [
    fig("weihnachtsmann", P(0, -6, y=12, **R), P(40, 50, y=12, **R), P(DREH - 10, 32, y=12, **L), *dreh, P(PLUMPS - 6, 36, y=12, bewegung="wackeln", **R), P(PLUMPS - 1, 36, y=12, **R)),
    fig("weihnachtsmann", P(AUF, 36, y=12, **R), P(AUF + 10, 36, y=12, haltung="jubelt", bewegung="wackeln", **R), P(240, 36, y=12, haltung="jubelt", **R)),
    fig("kind_rot", P(0, 6, y=13, **R), P(PLUMPS + 10, 6, y=13, **R), P(PLUMPS + 14, 6, y=13, haltung="jubelt", **R), P(240, 6, y=13, haltung="jubelt", **R)),
    fig("kind_pink", P(0, 58, y=13, **L), P(DREH + 10, 58, y=13, haltung="jubelt", **L), P(PLUMPS, 58, y=13, **L), P(AUF + 10, 58, y=13, haltung="jubelt", **L), P(240, 58, y=13, haltung="jubelt", **L))],
    [eff("funken", DREH, 48, 32, 6), eff("stern", DREH + 20, 20, 32, 0), eff("ausruf", PLUMPS - 4, 14, 36, 0), eff("stern", PLUMPS + 10, 30, 38, 6), eff("herz", AUF + 20, 30, 20, 1)],
    ende=240, hinten=hinten, extra=extra)

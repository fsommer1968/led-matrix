"""Ein Engel schwebt durch die Nacht und poliert die verstaubten Sterne mit einem Tuch, bis sie wieder leuchten. Den größten reibt er so blank, dass der Stern aufwacht und vergnügt davonhüpft."""
from szene import P, R, L, eff, fig, gestalt, szene
from basis import GELB
from _winterbild import winterhimmel

NAME = "sternputzer"
TITEL = "Der Sternputzer"
MODELL = "Opus 5.5"

STAUB, TUCH = (90, 75, 20), (235, 235, 245)
KLEIN = [((17, 6), 30, 60), ((31, 4), 75, 100)]        # Stern, Putzbeginn, fertig
GROSS, BLANK = 46, 150


def stern_klein(bild, x, y, farbe):
    for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
        bild.setze(x + dx, y + dy, farbe)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=16)
    for (x, y), t0, t1 in KLEIN:
        stern_klein(bild, x, y, GELB if f >= t1 else STAUB)
    if f < BLANK:                                       # der große Stern, noch matt
        zeilen, _ = gestalt("stern")
        bild.figur(GROSS - 5, 3, zeilen, {"y": STAUB, "w": (110, 105, 80)})


def extra(bild, f, leer):
    for (x, y), t0, t1 in KLEIN + [((GROSS - 4, 7), 115, BLANK)]:
        if t0 <= f < t1:                                # Tuch reibt hin und her
            d = (f // 3) % 3 - 1
            bild.rechteck(x - 1 + d, y - 1 + (f // 6) % 2, 2, 2, TUCH)


bilder = szene("kammer", [
    fig("engel", P(0, -4, y=10, bewegung="schweben", **R), P(30, 12, y=10, **R), P(60, 12, y=10, **R),
        P(75, 26, y=8, **R), P(100, 26, y=8, **R), P(115, 38, y=10, **R), P(BLANK, 38, y=10, **R),
        P(165, 38, y=10, haltung="singt", **R), P(200, 36, y=10, **R), P(240, 36, y=10, **R)),
    fig("stern", P(BLANK, GROSS, y=12, bewegung="wackeln", **R), P(166, GROSS, y=12, bogen=4, **R),
        P(180, 54, y=12, bogen=4, **R), P(194, 62, y=12, bogen=4, **R), P(208, 74, y=12, **R))],
    [eff("funken", 60, 12, 17, 6), eff("funken", 100, 12, 31, 4), eff("stern", BLANK, 16, GROSS, 7),
     eff("ausruf", 166, 18, 38, 0), eff("frage", 208, 30, 38, 0)],
    ende=240, hinten=hinten, extra=extra)

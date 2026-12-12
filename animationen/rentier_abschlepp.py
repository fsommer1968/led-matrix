"""Ein Schneemobil fährt sich in einer Schneewehe fest, der Motor qualmt, nichts geht mehr. Ein Rentier spannt sich vor und zieht es heraus – dann braust es davon."""
from szene import L, P, R, eff, fig, szene

NAME = "rentier_abschlepp"
TITEL = "Abschleppdienst Rentier"
MODELL = "Opus 5.5"

FEST, SEIL, LOS = 50, 112, 160


def hinten(bild, f, leer):
    for b in (bild, leer):
        for x, h in ((38, 1), (40, 2), (42, 3), (45, 3), (48, 2), (50, 1)):
            b.rechteck(x, 13 - h, 3, h, (235, 240, 255))


def extra(bild, f, leer):
    if SEIL <= f < LOS:
        sx = 37 if f < SEIL + 6 else round(37 + (f - SEIL - 6) * 10 / (LOS - SEIL - 6))
        rx = 47 if f < SEIL + 6 else round(47 + (f - SEIL - 6) * 10 / (LOS - SEIL - 6))
        bild.linie(sx, 9, rx, 8, (200, 160, 60))


bilder = szene("schneefeld", [
    fig("schneemobil", P(0, -12, **R), P(FEST, 26, **R), P(FEST + 2, 26, bewegung="wackeln", **R), P(SEIL + 6, 26, **R), P(LOS, 36, y=12, **R), P(LOS + 4, 36, **R), P(LOS + 40, 90, **R), P(240, 90, **R)),
    fig("rentier", P(FEST + 30, 70, **L), P(FEST + 56, 52, **L), P(SEIL - 6, 52, **L), P(SEIL, 52, **R), P(SEIL + 6, 52, **R), P(LOS, 62, **R), P(LOS + 20, 56, **L), P(240, 56, **L))],
    [eff("rauch", FEST + 4, 50, 14, 8), eff("ausruf", FEST + 4, 16, 26, 0), eff("frage", FEST + 60, 24, 52, 0),
     eff("herz", LOS + 24, 30, 56, 0), eff("rauch", LOS + 4, 24, 26, 9)],
    ende=240, hinten=hinten, extra=extra)

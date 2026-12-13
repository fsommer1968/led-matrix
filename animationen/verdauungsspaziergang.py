"""Nach dem Festessen geht es zum Verdauungsspaziergang: Der Hund zieht Mama an der Leine voran, das Kind läuft hinterher, Opa trottet weit abgeschlagen. Am Ende holt der Hund auch Opa ab."""
from szene import P, R, L, eff, fig, szene
from _pfad import pfad

NAME = "verdauungsspaziergang"
TITEL = "Der Verdauungsspaziergang"
MODELL = "Opus 5.5"

HUND = [(0, -4, 0), (150, 80, 0)]
MAMA = [(0, -16, 0), (150, 68, 0)]


def extra(bild, f, leer):
    if f < 150:
        hx, _ = pfad(f, HUND)
        mx, _ = pfad(f, MAMA)
        bild.linie(round(mx) + 2, 8, round(hx) - 6, 9, (220, 30, 30))


bilder = szene("wald", [
    fig("hund", P(0, -4, **R), P(150, 80, **R), P(170, 70, **L), P(200, 30, **L), P(208, 30, haltung="sitzt", **L), P(240, 30, haltung="sitzt", **L)),
    fig("mama", P(0, -16, **R), P(150, 68, **R)),
    fig("kind_gelb", P(10, -14, **R), P(160, 66, **R)),
    fig("opa", P(20, -6, **R), P(110, 20, **R), P(140, 20, **R), P(200, 26, **R), P(240, 26, **R))],
    [eff("frage", 112, 25, 20, 0), eff("rauch", 112, 28, 22, 5), eff("herz", 212, 28, 28, 1)],
    ende=240, extra=extra)

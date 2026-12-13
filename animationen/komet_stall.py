"""Ein heller Komet zieht über den Nachthimmel und bleibt genau über dem Stall stehen. Die Hirten sehen ihn, folgen seinem Licht und kommen staunend am Stall an."""
from szene import P, R, eff, fig, sternchen, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "komet_stall"
TITEL = "Der Komet über dem Stall"
MODELL = "Opus 5.5"

STEHT = 110
BAHN = [(0, -6, 6), (40, 14, 2), (80, 34, 0), (STEHT, 49, 1)]
HOLZ, DACH = (110, 70, 35), (80, 50, 25)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        b.rechteck(42, 8, 15, 5, HOLZ)                  # Stall
        for i in range(5):
            b.rechteck(40 + i, 7 - i, 19 - 2 * i, 1, DACH)
        b.rechteck(47, 9, 4, 4, (255, 200, 90))         # warmes Licht drinnen


def extra(bild, f, leer):
    x, y = pfad(min(f, STEHT), BAHN)
    x, y = round(x), round(y)
    if f < STEHT:
        for k in range(1, 7):                           # Schweif
            bild.setze(x - k, y + k // 2, (255, 230, 150) if k < 3 else (180, 150, 90))
    sternchen(bild, x, y, gross=f % 8 < 5 or f < STEHT, farbe=(255, 245, 200))
    if f >= STEHT and f % 12 < 6:                       # Lichtstrahl zum Stall
        for yy in range(y + 2, 3):
            bild.setze(x, yy, (255, 240, 170))


bilder = szene("kammer", [
    fig("hirte", P(STEHT, -6, **R), P(STEHT + 70, 30, **R), P(STEHT + 75, 30, haltung="zeigt", **R), P(240, 30, haltung="zeigt", **R)),
    fig("hirte", P(STEHT + 15, -6, **R), P(STEHT + 85, 20, **R), P(240, 20, **R)),
    fig("schaf", P(STEHT + 25, -8, **R), P(STEHT + 95, 12, **R), P(240, 12, haltung="frisst", **R))],
    [eff("ausruf", STEHT + 5, 15, 2, 4), eff("herz", 215, 25, 30, 1)], ende=240, hinten=hinten, extra=extra)

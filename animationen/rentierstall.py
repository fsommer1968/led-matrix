"""Im Stall schlafen die Rentiere. Eins schnarcht so laut, dass die anderen aufschrecken – ein sanfter Stups, und alle schlafen wieder friedlich."""
from szene import L, P, R, eff, fig, schnarchen, szene

NAME = "rentierstall"
TITEL = "Der Schnarcher"
MODELL = "Opus 5.5"

LAUT, STUPS = 60, 130


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, (70, 80, 125))
        for x in (0, 21, 42, 63):
            b.rechteck(x, 2, 1, 12, (120, 110, 140))
        b.rechteck(0, 2, 64, 1, (120, 110, 140))
        b.rechteck(0, 14, 64, 2, (170, 140, 50))
        b.rechteck(52, 4, 6, 4, (15, 20, 50))          # Fenster mit Mond
        b.rechteck(55, 5, 2, 2, (230, 230, 170))


def extra(bild, f, leer):
    for x, versatz in ((14, 0), (50, 17)):
        if not LAUT + 6 <= f < STUPS + 20:
            schnarchen(bild, f + versatz, x, 1)
    if LAUT <= f < STUPS:                                # lautes Schnarchen
        u = f % 16
        g = 2 + u // 5
        x, y = 36 + u // 3, 3 - u // 6
        bild.rechteck(x, y, g + 1, 1, (200, 210, 255))
        bild.linie(x + g, y + 1, x, y + g, (200, 210, 255))
        bild.rechteck(x, y + g, g + 1, 1, (200, 210, 255))
    elif f >= STUPS + 30:
        schnarchen(bild, f + 9, 34, 1)


bilder = szene("kammer", [
    fig("rentier", P(0, 10, y=14, **R), P(LAUT + 6, 10, y=14, **R), P(LAUT + 12, 10, y=14, bewegung="wackeln", **R), P(LAUT + 30, 10, y=14, **R), P(STUPS - 20, 10, y=14, **R), P(STUPS - 4, 22, y=14, **R), P(STUPS + 6, 23, y=14, **R), P(STUPS + 20, 12, y=14, **R), P(240, 12, y=14, **R)),
    fig("rentier", P(0, 31, y=14, **R), P(LAUT, 31, y=14, bewegung="wackeln", **R), P(STUPS + 4, 31, y=14, **R), P(240, 31, y=14, **R)),
    fig("rentier", P(0, 50, y=14, **L), P(LAUT + 6, 50, y=14, **L), P(LAUT + 12, 50, y=14, bewegung="wackeln", **L), P(LAUT + 30, 50, y=14, **L), P(240, 50, y=14, **L))],
    [eff("ausruf", LAUT + 6, 16, 10, 0), eff("ausruf", LAUT + 6, 16, 50, 0), eff("frage", LAUT + 40, 30, 50, 0), eff("herz", STUPS + 8, 30, 28, 1)],
    ende=240, hinten=hinten, extra=extra)

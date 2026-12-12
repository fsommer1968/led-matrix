"""Im Fernseher prasselt ein Kaminfeuer, und die Katze legt sich zufrieden davor. Dann schaltet das Programm auf ein Aquarium um – und die Katze geht auf Fischjagd."""
from basis import WEISS
from szene import P, R, eff, fig, schnarchen, szene

NAME = "tv_kamin"
TITEL = "Das Fernsehfeuer"
MODELL = "Opus 5.5"

UM, SPRUNG = 150, 206


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(30, 2, 22, 10, (50, 50, 60))
        b.rechteck(36, 12, 1, 2, (50, 50, 60))
        b.rechteck(45, 12, 1, 2, (50, 50, 60))


def extra(bild, f, leer):
    if f < UM:                                          # das Kaminfeuer
        bild.rechteck(31, 3, 20, 8, (20, 6, 0))
        bild.rechteck(35, 9, 12, 1, (110, 60, 20))
        for x in range(35, 47):
            h = 1 + (x * 7 + f * 3 + (x * f) % 5) % 5
            for k in range(h):
                bild.setze(x, 8 - k, (255, 200, 40) if k < 2 else (255, 100, 0) if k < 4 else (200, 30, 0))
    elif f < UM + 6:                                    # Rauschen
        for x in range(31, 51):
            for y in range(3, 11):
                if (x * 13 + y * 7 + f * 5) % 3 == 0:
                    bild.setze(x, y, WEISS)
    else:                                               # das Aquarium
        bild.rechteck(31, 3, 20, 8, (0, 50, 130))
        for i, (y, v) in enumerate(((5, 1), (8, -1))):
            fx = 31 + (f * (1 + i) // 2 * v) % 18 if v > 0 else 48 - (f // 2) % 18
            bild.rechteck(fx, y, 3, 2, (255, 120, 0))
            bild.setze(fx + (-1 if v > 0 else 3), y, (255, 120, 0))
        for y in (4, 7, 9):
            bild.setze(33 + (f // 6 + y) % 3, y, (160, 200, 255))
    if 60 <= f < UM:
        schnarchen(bild, f, 44, 6, (200, 200, 230))


bilder = szene("kammer", [
    fig("katze", P(0, -8, **R), P(40, 34, **R), P(46, 34, haltung="sitzt", **R), P(UM + 8, 34, haltung="sitzt", **R), P(UM + 14, 34, haltung="lauert", **R), P(SPRUNG, 34, haltung="lauert", **R), P(SPRUNG + 10, 40, y=3, haltung="springt", bogen=4, **R), P(SPRUNG + 14, 40, y=2, haltung="sitzt", **R), P(244, 40, y=2, haltung="sitzt", **R))],
    [eff("herz", 50, 30, 34, 3), eff("ausruf", UM + 8, 14, 34, 3), eff("ausruf", SPRUNG + 12, 14, 52, 0), eff("frage", SPRUNG + 22, 24, 40, 0)],
    ende=244, hinten=hinten, extra=extra)

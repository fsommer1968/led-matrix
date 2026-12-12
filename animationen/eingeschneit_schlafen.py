"""Drei Huskys schlafen im Schneesturm, bis von ihnen nur noch drei Nasen aus der Schneedecke schauen. Am Morgen springen sie aus dem Schnee und schütteln sich."""
from basis import WEISS
from szene import L, P, R, eff, fig, schnarchen, szene, zwischen
from _winterbild import winterhimmel

NAME = "eingeschneit_schlafen"
TITEL = "Eingeschneit"
MODELL = "Opus 5.5"

DECKE, MORGEN = 110, 150
XS = (14, 28, 42)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True)


def extra(bild, f, leer):
    if f >= MORGEN:                                     # Morgenhimmel
        for y in range(13):
            for x in range(64):
                if bild.hole(x, y) == (4, 6, 30):
                    bild.setze(x, y, (110, 160, 220))
        bild.kreis(58, 3, 2, (255, 220, 60))
    if f < MORGEN:
        h = round(zwischen(f, 20, DECKE, 0, 6))
        for x in range(64):
            bild.rechteck(x, 13 - h + (1 if (x // 7) % 2 else 0), 1, h, WEISS)
        if f >= DECKE - 10:
            for x in XS:
                bild.setze(x + 7, 8, (20, 20, 20))
        for x in XS:
            schnarchen(bild, f, x + 6, 3)
        for k in range(10):                             # Schneefall
            bild.setze((k * 13 + f // 2) % 64, (k * 5 + f) % 12, WEISS)
    elif f < MORGEN + 30 and f % 4 < 2:
        for x in XS:
            for k in range(3):
                bild.setze(x + 3 * k, 7 + k % 2, WEISS)


bilder = szene("kammer", [
    *[fig("husky", P(0, x, haltung="ruecken", **R), P(MORGEN, x, haltung="ruecken", **R), P(MORGEN + 4, x, haltung="spielt", bogen=4, bewegung="wackeln", **R), P(MORGEN + 30, x, haltung="sitzt", **R), P(240, x, haltung="sitzt", **R)) for x in XS]],
    [eff("ausruf", MORGEN + 2, 16, 28, 0), eff("herz", MORGEN + 40, 30, 28, 0), eff("stern", MORGEN + 50, 30, 44, 2)],
    ende=240, hinten=hinten, extra=extra)

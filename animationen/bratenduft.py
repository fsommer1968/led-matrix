"""Aus der Küche zieht der Bratenduft durchs Haus. Hund und Katze heben die Nasen, schweben dem Duft nach bis an den Ofen – und bekommen jeder ein Stückchen."""
from szene import P, R, L, eff, fig, szene
import math

NAME = "bratenduft"
TITEL = "Der Bratenduft"
MODELL = "Opus 5.5"

DUFT, LOS = 20, 70


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(50, 4, 13, 10, (160, 160, 175))      # Herd
        b.rechteck(52, 7, 9, 5, (40, 30, 30))
        b.rechteck(50, 3, 13, 1, (110, 110, 125))
    glut = (255, 120, 0) if f // 5 % 2 else (230, 80, 0)
    bild.rechteck(53, 10, 7, 1, glut)
    bild.rechteck(54, 8, 5, 2, (150, 80, 30))           # der Braten


def extra(bild, f, leer):
    if f < DUFT:
        return
    for k in range(4):                                  # Duftwolke
        weg = (f - DUFT) * 0.6 - k * 9
        if 0 < weg < 60:
            x = 50 - weg
            for d in range(4):
                bild.setze(x - d, 4 + k % 2 * 2 + round(math.sin((x - d) / 2 + k)), (210, 170, 120))


bilder = szene("kammer", [
    fig("hund", P(0, 10, haltung="liegt", **R), P(LOS, 10, haltung="liegt", **R), P(LOS + 5, 10, **R), P(LOS + 10, 12, y=11, bewegung="schweben", **R), P(150, 40, y=11, bewegung="schweben", **R), P(158, 40, haltung="sitzt", **R), P(240, 40, haltung="sitzt", **R)),
    fig("katze", P(0, 26, haltung="sitzt", **R), P(LOS + 10, 26, haltung="sitzt", **R), P(LOS + 20, 26, y=10, bewegung="schweben", **R), P(165, 30, y=10, bewegung="schweben", **R), P(172, 30, haltung="sitzt", **R), P(240, 30, haltung="sitzt", **R))],
    [eff("ausruf", LOS - 6, 12, 10, 4), eff("ausruf", LOS + 4, 12, 26, 4), eff("herz", 190, 25, 40, 2), eff("herz", 205, 25, 30, 2)],
    ende=240, hinten=hinten, extra=extra)

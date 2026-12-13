"""Der Fuchs dreht sich im Schnee dreimal im Kreis und rollt sich zusammen, den buschigen Schwanz als Decke über der Nase. Der Schnee deckt ihn langsam zu, bis nur noch sein Atem aufsteigt."""
from szene import P, R, fig, szene
from _winterbild import winterhimmel

NAME = "fuchs_eingerollt"
TITEL = "Der eingerollte Fuchs"
MODELL = "Opus 5.5"

ROLLT = 90
ORANGE, HELL, WEISS, DUNKEL = (230, 110, 30), (250, 240, 230), (235, 240, 255), (60, 30, 20)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def extra(bild, f, leer):
    for k in range(10):                                 # sanfter Schneefall
        bild.setze((k * 13 + f // 6) % 64, (f // 3 + k * 5) % 13, WEISS)
    if f < ROLLT:
        return
    bild.rechteck(27, 10, 10, 3, ORANGE)                # eingerollter Fuchs
    bild.rechteck(28, 9, 8, 1, ORANGE)
    bild.rechteck(35, 10, 3, 2, HELL)                   # Schwanzspitze über der Nase
    bild.setze(29, 8, ORANGE)                           # Ohr
    bild.setze(36, 11, DUNKEL)
    decke = min(4, (f - ROLLT) // 25)                   # Schnee deckt zu
    for i in range(decke):
        bild.rechteck(27 + (i == 0), 9 + i, 10 - (i == 0), 1, WEISS)
    if decke >= 4:
        bild.rechteck(27, 9, 11, 4, WEISS)
        bild.setze(29, 8, WEISS)
        if f % 30 < 10:                                 # Atemwölkchen
            bild.setze(38, 9 - (f % 30) // 4, (200, 210, 230))


bilder = szene("kammer", [
    fig("fuchs", P(0, -10, **R), P(50, 30, **R), P(60, 30, bewegung="wackeln", **R), P(ROLLT, 30, haltung="sitzt", **R))],
    ende=240, hinten=hinten, extra=extra)

"""Zu Silvester setzt sich die ganze Familie bunte Partyhütchen auf. Auch der Hund bekommt eines – und frisst es prompt auf."""
from szene import P, R, L, eff, fig, szene

NAME = "partyhuetchen"
TITEL = "Die Partyhütchen"
MODELL = "Opus 5.5"

HUETE = [(30, 14, 2, (230, 40, 160)), (50, 23, 3, (60, 160, 230)), (70, 33, 1, (250, 200, 0))]
HUND_HUT, FRISST = 110, 150
HUND_X, HUND_Y = 48, 3


def hut(bild, x, y, farbe):
    bild.rechteck(x - 1, y + 2, 3, 1, farbe)
    bild.setze(x, y + 1, farbe)
    bild.setze(x, y, (255, 255, 255))
    bild.setze(x - 1, y + 2, (255, 255, 255))


def extra(bild, f, leer):
    for t, x, y, farbe in HUETE:
        if f >= t:
            hut(bild, x, y - max(0, 4 - (f - t)), farbe)
    if HUND_HUT <= f < FRISST:
        hut(bild, HUND_X, HUND_Y, (120, 220, 90))
    elif FRISST <= f < FRISST + 24:                     # Hut wird gefressen
        u = f - FRISST
        bild.rechteck(HUND_X - 4, 8, 2, 1, (120, 220, 90)) if u < 12 else None
        if u % 4 < 2:
            bild.setze(HUND_X - 5 + (u // 2) % 3, 9 + (u // 3) % 2, (120, 220, 90))


bilder = szene("kammer", [
    fig("mama", P(0, 14, **R), P(240, 14, **R)),
    fig("kind_rot", P(0, 23, **R), P(50, 23, **R), P(52, 23, haltung="jubelt", **R), P(FRISST + 30, 23, haltung="jubelt", **R), P(FRISST + 32, 23, **R), P(240, 23, **R)),
    fig("opa", P(0, 33, **R), P(240, 33, **R)),
    fig("hund", P(80, 72, **L), P(HUND_HUT - 5, 49, **L), P(HUND_HUT, 49, haltung="sitzt", **L), P(FRISST, 49, haltung="sitzt", **L), P(FRISST + 1, 49, haltung="sitzt", bewegung="wackeln", **L), P(FRISST + 24, 49, haltung="sitzt", **L), P(240, 49, haltung="sitzt", **L))],
    [eff("ausruf", FRISST + 4, 15, 23, 0), eff("frage", FRISST + 30, 25, 33, 0), eff("herz", FRISST + 40, 40, 48, 2)],
    ende=240, extra=extra)

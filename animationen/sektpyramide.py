"""Auf der Silvesterparty steht eine Pyramide aus Sektgläsern. Oben wird eingeschenkt, der Sekt läuft von Glas zu Glas nach unten – bis alle voll sind und sprudeln."""
from basis import WEISS
from szene import L, P, R, eff, fig, szene, zwischen
from _silvesterbild import nachtstube

NAME = "sektpyramide"
TITEL = "Die Sektpyramide"
MODELL = "Opus 5.5"

GIESS = 40
GLAS = (190, 220, 255)
SEKT = (240, 210, 90)
REIHEN = [[30], [26, 34], [22, 30, 38]]


def hinten(bild, f, leer):
    for b in (bild, leer):
        nachtstube(b, fenster=(50, 2, 12, 7))
        b.rechteck(18, 13, 28, 1, (235, 235, 245))


def extra(bild, f, leer):
    for r, reihe in enumerate(REIHEN):
        y = 3 + r * 3
        start = GIESS + r * 30
        for k, x in enumerate(reihe):
            bild.rechteck(x, y, 4, 2, GLAS)
            bild.setze(x + 1, y + 2, GLAS)
            bild.setze(x + 2, y + 2, GLAS)
            if f >= start:
                h = min(2, (f - start) // 10 + 1)
                bild.rechteck(x, y + 2 - h, 4, h, SEKT)
                if f >= start + 20 and (f + k) % 8 < 3:
                    bild.setze(x + 1 + (f // 4) % 2, y - 1, WEISS)
    if GIESS - 10 <= f < GIESS + 90:                    # die Flasche
        bild.linie(33, 0, 36, 1, (20, 90, 40))
        bild.rechteck(36, 0, 4, 2, (20, 90, 40))
        if f >= GIESS:
            bild.setze(32, 1, SEKT)
            bild.setze(32, 2, SEKT)


bilder = szene("kammer", [
    fig("mama", P(0, 70, **L), P(GIESS - 10, 40, **L), P(GIESS + 90, 40, **L), P(GIESS + 100, 44, **R), P(240, 44, **R)),
    fig("opa", P(0, 8, **R), P(GIESS + 100, 8, **R), P(GIESS + 106, 8, bewegung="wackeln", **R), P(240, 8, **R)),
    fig("kind_pink", P(0, -8, **R), P(GIESS + 100, 12, **R), P(GIESS + 104, 12, haltung="jubelt", bewegung="huepfen"), P(240, 12, haltung="jubelt"))],
    [eff("stern", GIESS + 100, 20, 30, 0), eff("konfetti", GIESS + 120, 60, 30, 0), eff("herz", 220, 20, 12, 0)],
    ende=240, hinten=hinten, extra=extra)

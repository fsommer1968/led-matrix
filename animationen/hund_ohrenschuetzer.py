"""An Silvester knallt es draußen, und der Hund versteckt sich zitternd unter dem Sofa. Ein Kind setzt ihm Ohrenschützer auf – und nun schaut er sich das Feuerwerk ganz entspannt an."""
from basis import BUNT
from szene import L, P, R, blume, eff, fig, szene

NAME = "hund_ohrenschuetzer"
TITEL = "Ohrenschützer für den Hund"
MODELL = "Opus 5.5"

KIND, RAUS = 90, 130
SOFA = (130, 30, 50)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(38, 1, 22, 9, (110, 72, 40))         # das Fenster
        b.rechteck(39, 2, 20, 7, (4, 6, 30))


def extra(bild, f, leer):
    for k, t in enumerate(range(6, 240, 22)):           # Feuerwerk im Fenster
        blume(bild, f, t, 43 + (k * 7) % 12, 4 + k % 3, BUNT[k % len(BUNT)], r=2)
    bild.rechteck(39, 0, 22, 2, (40, 20, 30))
    bild.rechteck(38, 0, 1, 10, (110, 72, 40))
    bild.rechteck(59, 0, 2, 10, (110, 72, 40))
    bild.rechteck(37, 9, 24, 1, (110, 72, 40))
    if f < RAUS:                                        # das Sofa verdeckt den Hund
        bild.rechteck(4, 7, 22, 4, SOFA)
        bild.rechteck(2, 5, 3, 6, SOFA)
        bild.rechteck(25, 5, 3, 6, SOFA)
        bild.rechteck(4, 11, 22, 1, (90, 20, 35))
        bild.setze(5, 12, (60, 60, 60))
        bild.setze(24, 12, (60, 60, 60))
    else:
        bild.rechteck(4, 7, 22, 4, SOFA)
        bild.rechteck(2, 5, 3, 6, SOFA)
        bild.rechteck(25, 5, 3, 6, SOFA)
        bild.rechteck(4, 11, 22, 1, (90, 20, 35))
    if KIND + 20 <= f:                                  # die Ohrenschützer
        if f < RAUS:
            bild.rechteck(28, 8, 3, 1, (220, 20, 40))
        else:
            bild.setze(44 - 3, 6, (220, 20, 40))
            bild.setze(44 + 1, 6, (220, 20, 40))
            bild.linie(44 - 3, 5, 44 + 1, 5, (220, 20, 40))


bilder = szene("kammer", [
    fig("hund", P(0, 14, y=13, haltung="liegt", bewegung="wackeln", **R), P(RAUS, 14, haltung="liegt", bewegung="wackeln", **R), P(RAUS + 1, 20, haltung="steht", **R), P(RAUS + 20, 44, **R), P(RAUS + 24, 44, haltung="sitzt", **R), P(244, 44, haltung="sitzt", **R)),
    fig("kind_rot", P(KIND - 30, 70, **L), P(KIND, 32, **L), P(KIND + 30, 32, **L), P(RAUS + 24, 32, **R), P(RAUS + 30, 32, haltung="jubelt"), P(244, 32, haltung="jubelt"))],
    [eff("ausruf", 10, 14, 20, 4), eff("ausruf", 40, 14, 12, 4), eff("frage", KIND + 4, 20, 32, 0), eff("herz", RAUS + 30, 30, 44, 0), eff("herz", RAUS + 60, 30, 38, 0)],
    ende=244, hinten=hinten, extra=extra)

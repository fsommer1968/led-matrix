"""Die Liste der guten Vorsätze wird länger und länger. Doch dann kommt die Maus und hat Hunger."""
from basis import ROT, WEISS
from szene import L, P, R, eff, fig, gestalt, szene, zwischen

NAME = "vorsaetze"
TITEL = "Die guten Vorsätze"
MODELL = "Opus 5.5"

VOLL, FRISST, LEER = 110, 138, 214
PAPIER, TINTE = (235, 230, 205), (40, 50, 150)


def extra(bild, f, leer):
    if f < FRISST:
        ende = zwischen(f, 14, VOLL, 18, 60)
    else:
        ende = zwischen(f, FRISST, LEER, 60, 17)
    ende = round(ende)
    if f >= 10 and ende > 17:
        bild.rechteck(17, 3, ende - 17, 10, PAPIER)
        bild.rechteck(17, 12, ende - 17, 1, (170, 165, 140))
        for n, y in enumerate((5, 7, 9)):       # die Zeilen
            for x in range(19, ende - 1):
                if (x * 3 + n * 5) % 13 not in (0, 1) and x % 9 != 1:
                    bild.setze(x, y, TINTE)
        if f < FRISST:
            bild.rechteck(ende - 1, 2, 3, 11, (205, 198, 165))  # die Rolle
            bild.rechteck(ende, 2, 1, 11, (250, 245, 225))
        else:
            for y in range(3, 13):              # die Bissspuren
                if (y + f // 4) % 3 == 0:
                    bild.setze(ende - 1, y, (30, 12, 28))
    if f < VOLL:                                # der Stift schreibt
        x = 13 + f // 4 % 3
        bild.linie(x, 4 + f // 6 % 3, x + 4, 8 + f // 6 % 3, (255, 190, 0))
    if f >= FRISST - 34:                        # die Maus, wird beim Fressen immer runder
        z, farben = gestalt("maeuschen")
        x = round(zwischen(f, FRISST - 34, FRISST, 70, 60)) if f < FRISST else ende if f < LEER else round(zwischen(f, LEER + 16, 248, 17, 17))
        dick = round(zwischen(f, FRISST, LEER, 0, 5))
        bild.figur(x, 13 - len(z) + 1 - (f // 4 % 2 if f < LEER else 0), z, farben, spiegeln=True)
        if dick:
            bild.kreis(x + 5, 13 - dick // 2, dick // 2 + 1, (150, 150, 165))
        if FRISST <= f < LEER:
            for k in range(3):
                bild.setze(x - 1 + (f + k * 3) % 5, 11 + (f // 2 + k) % 3, PAPIER)


bilder = szene("kammer", [
    fig("kind_gelb", P(0, 8, **R), P(VOLL, 8, haltung="jubelt", bewegung="huepfen", **R), P(FRISST, 8, **R), P(LEER + 4, 8, bewegung="wackeln", **R), P(250, 8))],
    [eff("stern", VOLL + 2, 18, 12, 1), eff("frage", FRISST + 22, 22, 8, 0), eff("ausruf", LEER - 8, 20, 8, 0), eff("herz", LEER + 8, 24, 24, 4)], ende=250, extra=extra)

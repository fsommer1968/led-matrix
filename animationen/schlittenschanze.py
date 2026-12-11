"""Die Kinder haben eine Schanze gebaut. Der Schlitten hebt ab und landet im Schneehaufen – und dann macht es der Hund nach."""
import math

from basis import WEISS
from szene import L, P, R, eff, fig, gestalt, szene

NAME = "schlittenschanze"
TITEL = "Die Schanze"
MODELL = "Opus 5.5"

SPRUNG1, SPRUNG2 = 84, 176
MITTE = 42


def hinten(bild, f, leer):
    for b in (bild, leer):
        for x in range(8, 21):
            y = 13 - round((x - 8) / 12 * 4)
            b.rechteck(x, y, 1, 14 - y, (120, 140, 200))
            b.setze(x, y, WEISS)
        b.kreis(MITTE, 14, 5, (200, 212, 245))
        b.kreis(MITTE, 14, 4, WEISS)


def bahn(p):
    if p < 0.4:
        return -12 + 20 * p / 0.4, 13
    if p < 0.55:
        q = (p - 0.4) / 0.15
        return 8 + 12 * q, 13 - 4 * q
    q = (p - 0.55) / 0.45
    return 20 + (MITTE - 20) * q, 9 + 2 * q - 4 * 2.2 * q * (1 - q)


def schlitten(bild, x, y, reiter):
    k, fk = gestalt("kind_gelb", "jubelt") if reiter == "kind" else gestalt("hund", "steht")
    if reiter == "kind":
        bild.figur(round(x) - 4, round(y) - 9, k[:6], fk)
    else:
        bild.figur(round(x) - 6, round(y) - 10, k, fk)
    z, farben = gestalt("schlitten")
    bild.figur(round(x) - 5, round(y) - len(z) + 1, z, farben)


def extra(bild, f, leer):
    for start, reiter in ((SPRUNG1, "kind"), (SPRUNG2, "hund")):
        u = f - start
        if 0 <= u < 36:
            schlitten(bild, *bahn(u / 36), reiter)
        if 36 <= u < 54:                        # Schneewolke
            v = u - 36
            for k in range(14):
                w = math.pi * (k + 0.5) / 14
                bild.setze(MITTE + math.cos(w) * (4 + v * 0.7), 11 - math.sin(w) * (3 + v * 0.6), WEISS)
        wackel = f // 3 % 2
        if 36 <= u < 58:                        # nur die Beine schauen heraus
            if reiter == "kind":
                for dx in (-1, 2):
                    bild.rechteck(MITTE + dx + wackel, 6, 1, 4, (0, 110, 30))
                    bild.setze(MITTE + dx + wackel, 5, (255, 210, 0))
            else:
                bild.linie(MITTE, 9, MITTE + (2 if wackel else -2), 6, (235, 225, 200))
        elif 58 <= u < (74 if reiter == "kind" else 99):
            if reiter == "kind":
                k, fk = gestalt("kind_gelb", "jubelt")
                hoch = min(7, u - 57)
                bild.figur(MITTE - 3, 11 - hoch, k[:hoch], fk)
                bild.rechteck(MITTE - 1, 10 - hoch, 3, 1, WEISS)
            else:
                k, fk = gestalt("hund", "sitzt")
                hoch = min(6, u - 57)
                bild.figur(MITTE - 5, 11 - hoch, k[:hoch], fk)
                bild.rechteck(MITTE, 10 - hoch, 4, 1, WEISS)


bilder = szene("schneefeld", [
    fig("kind_rot", P(0, 4, **R), P(8, 4, bewegung="wackeln", **R), P(46, 4, **R), P(82, 52, **L), P(128, 52, haltung="jubelt", bewegung="huepfen", **L), P(160, 52, **L), P(216, 52, haltung="jubelt", bewegung="huepfen", **L), P(246, 52)),
    fig("kind_pink", P(0, 25, **L), P(8, 25, bewegung="wackeln", **L), P(46, 25, **L), P(74, 60, **L), P(128, 60, haltung="jubelt", bewegung="huepfen", **L), P(160, 60, **L), P(216, 60, haltung="jubelt", bewegung="huepfen", **L), P(246, 60)),
    fig("kind_gelb", P(158, 43, y=10, **L), P(166, 50, y=13, bogen=2, **R), P(178, 70, **R))],
    [eff("funken", 12, 30, 14, 8), eff("ausruf", 122, 16, 56, 2), eff("ausruf", 184, 16, 56, 2), eff("herz", 226, 24, 35, 5)], ende=246, hinten=hinten, extra=extra)

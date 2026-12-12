"""Das Kind pustet die vier Adventskerzen aus. Drei bleiben aus, aber die vierte flammt jedes Mal wieder auf – eine Scherzkerze."""
from basis import WEISS
from szene import P, R, eff, fig, flamme, szene

NAME = "kerze_trick"
TITEL = "Die Scherzkerze"
MODELL = "Opus 5.5"

PUSTE = [40, 90, 140]
KERZEN = [26, 31, 36, 41]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(20, 11, 28, 1, (120, 72, 36))
        b.rechteck(22, 12, 1, 2, (120, 72, 36))
        b.rechteck(45, 12, 1, 2, (120, 72, 36))
        b.rechteck(23, 9, 22, 2, (0, 110, 40))
        for x in (24, 29, 34, 39, 44):
            b.setze(x, 9, (220, 20, 40))
        for x in KERZEN:
            b.rechteck(x, 6, 2, 3, (200, 20, 30))


def extra(bild, f, leer):
    for i, x in enumerate(KERZEN):
        if f < PUSTE[0] + 4 + 2 * i:
            flamme(bild, f, x, 6)
        elif i == 3:                                    # die Scherzkerze
            aus = any(t + 10 <= f < t + 22 for t in PUSTE)
            if not aus:
                flamme(bild, f, x, 6)
            elif f % 4 < 2:
                bild.setze(x, 4, (120, 120, 130))
    for t in PUSTE:                                     # die Puste
        u = f - t
        if 0 <= u < 12:
            for k in range(3):
                bild.setze(19 + u * 2 + k, 7 + (k % 2), (200, 220, 255))


bilder = szene("kammer", [
    fig("kind_rot", P(0, -6, **R), P(30, 14, **R), P(PUSTE[0] - 4, 14, **R), *[p for t in PUSTE for p in (P(t + 20, 14, haltung="steht", bewegung="wackeln", **R), P(t + 40, 14, **R))], P(196, 14, haltung="jubelt", bewegung="huepfen"), P(240, 14, haltung="jubelt"))],
    [eff("frage", PUSTE[0] + 24, 20, 14, 0), eff("ausruf", PUSTE[1] + 24, 16, 14, 0), eff("frage", PUSTE[2] + 24, 20, 14, 0), eff("stern", PUSTE[2] + 30, 20, 41, 1), eff("herz", 200, 30, 14, 0)],
    ende=240, hinten=hinten, extra=extra)

"""Beim Weihnachtsoratorium singen die Kinder, der Dirigent schwingt den Stab – und der Pauker nickt ein. In der stillsten Stelle wacht er auf und haut mit voller Wucht auf die Pauke."""
from basis import WEISS
from szene import L, P, R, eff, fig, schnarchen, szene

NAME = "pauker"
TITEL = "Der Pauker"
MODELL = "Opus 5.5"

SCHLAF, STILL, BUMM = 56, 150, 168
KUPFER, FELL = (190, 110, 40), (230, 220, 200)
HAUT, ANZUG = (214, 173, 143), (30, 30, 40)


def hinten(bild, f, leer):
    for b in (bild, leer):
        for x in (43, 53):
            b.rechteck(x, 9, 7, 1, FELL)
            b.rechteck(x, 10, 7, 1, KUPFER)
            b.rechteck(x + 1, 11, 5, 1, KUPFER)
            b.rechteck(x + 2, 12, 3, 1, KUPFER)
            b.setze(x + 3, 13, (90, 90, 100))


def extra(bild, f, leer):
    schlaeft = SCHLAF <= f < BUMM - 2
    kopf = 5 if schlaeft else 4
    bild.rechteck(50, kopf, 2, 2, HAUT)
    bild.rechteck(50, kopf - 1, 2, 1, (90, 60, 30))
    bild.rechteck(49, 6, 4, 3, ANZUG)
    bild.setze(50, 6, WEISS)
    if schlaeft:
        schnarchen(bild, f, 52, 1)
        bild.linie(48, 8, 46, 8, (200, 170, 120))
        bild.linie(53, 8, 55, 8, (200, 170, 120))
    else:
        hoch = (f // 4) % 2 if f < SCHLAF else (1 if BUMM - 4 <= f < BUMM else 0)
        bild.linie(48, 7, 46, 8 - 2 * hoch, (200, 170, 120))
        bild.linie(53, 7, 55, 8 - 2 * hoch, (200, 170, 120))
    if BUMM <= f < BUMM + 6:                            # BUMM
        for d in range(1, 5):
            bild.setze(46 - d, 9 - d, WEISS)
            bild.setze(57 + d, 9 - d, WEISS)
            bild.setze(51, 2 - d // 2, WEISS)


DIRIGENT = [P(0, 32, **L), P(SCHLAF + 30, 32, bewegung="wackeln", **L), P(SCHLAF + 40, 32, **R), P(SCHLAF + 50, 32, bewegung="wackeln", **R), P(STILL, 32, **L), P(BUMM, 32, haltung="beugt", **L),
            P(BUMM + 2, 32, haltung="steht", bewegung="huepfen", **R), P(BUMM + 20, 32, haltung="schaut", **R), P(BUMM + 40, 32, haltung="jubelt"), P(218, 32, haltung="jubelt")]


def kind(name, x):
    return fig(name, P(0, x, **R), P(BUMM, x, **R), P(BUMM + 1, x, bewegung="huepfen", **R), P(BUMM + 16, x, **R), P(BUMM + 40, x, haltung="jubelt"), P(218, x, haltung="jubelt"))


NOTEN = [eff("note", t, 26, x, 2) for t in range(10, STILL - 20, 22) for x in (12,)]
bilder = szene("kammer", [kind("kind_rot", 5), kind("kind_gelb", 12), kind("kind_pink", 19), fig("wanderer", *DIRIGENT)],
               NOTEN + [eff("frage", SCHLAF + 30, 24, 30, 0), eff("ausruf", BUMM + 1, 16, 12, 0), eff("ausruf", BUMM + 2, 16, 32, 0), eff("herz", BUMM + 44, 30, 51, 0), eff("note", BUMM + 40, 30, 12, 0)],
               ende=218, hinten=hinten, extra=extra)

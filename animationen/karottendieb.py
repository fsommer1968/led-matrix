"""Ein Hase hoppelt heran, springt hoch und klaut dem Schneemann die Karottennase. Ein Kind bringt eine neue – und der Hase schaut schon wieder interessiert."""
from basis import WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "karottendieb"
TITEL = "Der Karottendieb"
MODELL = "Opus 5.5"

KLAU, KNABBER, NEU = 70, 90, 170
SCHNEEMANN = ["...kkkk...", "...kkkk...", "..kkkkkk..", "...wwww...", "...wwww...", "..rrrrrr..", "..wwwwrr..",
              ".wwwwwww..", ".wwwkwww..", ".wwwwwww..", ".wwwkwww..", "..wwwww..."]
FS = {"k": (70, 70, 85), "r": (255, 0, 30), "w": WEISS}
ORANGE = (255, 150, 0)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.figur(16, 2, SCHNEEMANN, FS)
        b.setze(21, 5, (0, 0, 0))


def extra(bild, f, leer):
    if f < KLAU or f >= NEU + 10:                       # die Nase
        bild.rechteck(23, 6, 2, 1, ORANGE)
    elif f < KNABBER:                                   # im Hasenmaul
        x = round(zwischen(f, KLAU, KLAU + 12, 24, 34))
        bild.rechteck(x, round(zwischen(f, KLAU, KLAU + 12, 6, 9)), 2, 1, ORANGE)
    elif f < KNABBER + 40:
        rest = 2 - (f - KNABBER) // 20
        if rest > 0:
            bild.rechteck(35, 9, rest, 1, ORANGE)
    if NEU - 20 <= f < NEU + 10:                        # das Kind bringt eine neue
        bild.rechteck(round(zwischen(f, NEU - 20, NEU, 4, 22)), 9 if f < NEU else round(zwischen(f, NEU, NEU + 10, 9, 6)), 2, 1, ORANGE)


bilder = szene("schneefeld", [
    fig("hase", P(0, 72, **L), P(50, 34, haltung="satz", **L), P(60, 30, **L), P(KLAU - 4, 30, haltung="maennchen", **L), P(KLAU, 28, haltung="satz", bogen=3, **L), P(KLAU + 8, 34, **R), P(KNABBER, 34, haltung="frisst", **R), P(KNABBER + 40, 34, haltung="frisst", **R), P(KNABBER + 44, 34, **L), P(NEU + 14, 34, haltung="maennchen", **L), P(244, 34, haltung="maennchen", **L)),
    fig("kind_rot", P(NEU - 30, -6, **R), P(NEU - 4, 14, **R), P(NEU + 14, 14, haltung="jubelt"), P(NEU + 30, 14, **R), P(244, 14, **R))],
    [eff("ausruf", KLAU + 2, 14, 21, 0), eff("frage", KLAU + 30, 40, 20, 0), eff("herz", KNABBER + 10, 30, 34, 2), eff("stern", NEU + 12, 20, 24, 2), eff("frage", NEU + 40, 40, 34, 1)],
    wetter="schnee", ende=244, hinten=hinten, extra=extra)

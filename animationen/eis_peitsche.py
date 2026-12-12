"""Vier Kinder fassen sich auf dem Eis an den Händen und spielen Peitsche. Die Erste bremst, die Kette schwingt herum, und der Letzte saust in den Schneehaufen."""
from basis import WEISS
from szene import P, R, eff, fig, szene, zwischen

NAME = "eis_peitsche"
TITEL = "Die Peitsche"
MODELL = "Opus 5.5"

BREMS, LOS, PLUMPS = 70, 96, 116
HAUT = (214, 173, 143)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 12, (4, 6, 30))
        for sx, sy in ((5, 2), (14, 5), (27, 1), (40, 4), (48, 1), (61, 3)):
            b.setze(sx, sy, (150, 150, 190))
        b.rechteck(0, 12, 64, 1, (200, 230, 255))
        b.rechteck(0, 13, 64, 3, (110, 160, 220))
        for x in range(52, 64):
            h = 3 - abs(x - 58) // 2
            b.rechteck(x, 12 - h, 1, h + 1, WEISS)


def extra(bild, f, leer):
    if f < LOS:                                         # die Hände
        xs = [xpos(i, f) for i in range(4)]
        for a, b in zip(xs, xs[1:]):
            bild.linie(a + 1, 9, b - 1, 9, HAUT)
    if PLUMPS <= f < PLUMPS + 24:                       # Schneewolke
        u = f - PLUMPS
        for k in range(8):
            bild.setze(56 + (k - 4) * (1 + u // 6), 8 - u // 5 + k % 2, WEISS)


def xpos(i, f):
    start = 2 + 7 * i
    if f < BREMS:
        return round(zwischen(f, 0, BREMS, start - 20, start + 4))
    v = zwischen(f, BREMS, LOS, 0, 1)
    return round(start + 4 + v * v * 6 * i)


KINDER = []
for i, name in enumerate(("kind_rot", "kind_gelb", "kind_pink", "wichtel")):
    bahn = [P(t, xpos(i, t), y=12, **R) for t in range(0, LOS + 1, 8)]
    if i < 3:
        bahn += [P(LOS + 10, xpos(i, LOS), y=12, **R), P(PLUMPS + 4, xpos(i, LOS), y=12, haltung="jubelt"), P(244, xpos(i, LOS), y=12, haltung="jubelt")]
    else:
        bahn += [P(PLUMPS, 56, y=9, bogen=6, **R), P(PLUMPS + 30, 56, y=9, **R), P(PLUMPS + 34, 56, y=9, haltung="jubelt"), P(244, 56, y=9, haltung="jubelt")]
    KINDER.append(fig(name, *bahn))

bilder = szene("kammer", KINDER, [eff("ausruf", LOS + 2, 14, 40, 0), eff("stern", PLUMPS + 2, 24, 56, 0), eff("herz", PLUMPS + 40, 30, 24, 0)], ende=244, hinten=hinten, extra=extra)

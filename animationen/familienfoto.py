"""Familienfoto mit Selbstauslöser: Im entscheidenden Moment springt der Hund vor die Kamera. Beim zweiten Versuch sind alle drauf."""
from basis import ROT, WEISS, mischen
from szene import L, P, R, eff, fig, gestalt, szene

NAME = "familienfoto"
TITEL = "Das Familienfoto"
MODELL = "Opus 5.5"

BLITZ1, BLITZ2 = 70, 156
GESICHT = ["..bb......bb..", ".bbbffffffbbb.", ".bbffffffffbb.", ".bbfkkffkkfbb.", ".bbfkwffkwfbb.", ".bbffffffffbb.", "..bffkkkkffb..", "...ffkkkkff...", "...ffffffff...", "...fffrrfff...", "....ffrrff....", "......rr......"]
FELL = {"f": (235, 220, 190), "b": (120, 45, 5), "k": (25, 10, 10), "w": WEISS, "r": (255, 40, 80)}


def kamera(bild, f):
    for dx, y in ((-1, 9), (1, 9), (-1, 10), (1, 10), (-2, 11), (2, 11), (-2, 12), (2, 12), (0, 8)):
        bild.setze(6 + dx, y, (120, 120, 140))
    bild.rechteck(3, 4, 6, 4, (150, 155, 175))
    bild.rechteck(9, 5, 2, 2, (0, 160, 255))
    for blitz in (BLITZ1, BLITZ2):
        if blitz - 44 <= f < blitz and (f // (5 if f < blitz - 16 else 2)) % 2:
            bild.rechteck(4, 3, 2, 1, ROT)


def foto(bild):
    bild.rechteck(16, 0, 32, 16, WEISS)
    bild.rechteck(17, 1, 30, 13, (42, 14, 34))


def hinten(bild, f, leer):
    for b in (bild, leer):
        kamera(b, f)
        baum, farben = gestalt("tannenbaum")
        b.figur(53, 2, baum, farben)


def extra(bild, f, leer):
    for blitz in (BLITZ1, BLITZ2):
        u = f - blitz
        if 0 <= u < 6:
            for y in range(16):
                for x in range(64):
                    bild.px[y][x] = mischen(bild.px[y][x], WEISS, (1, 0.6, 0.3)[u // 2])
    if BLITZ1 + 8 <= f < BLITZ1 + 36:            # nur der Hund ist drauf
        foto(bild)
        bild.figur(25, 2, GESICHT, FELL)
    if f >= BLITZ2 + 9:                          # alle sind drauf
        foto(bild)
        for name, haltung, x, spiegeln in (("opa", "steht", 19, False), ("kind_pink", "jubelt", 22, False), ("kind_gelb", "jubelt", 28, False), ("hund", "sitzt", 37, True)):
            z, farben = gestalt(name, haltung)
            bild.figur(x, 14 - len(z), z, farben, spiegeln=spiegeln)


bilder = szene("kammer", [
    fig("opa", P(0, 14, **L), P(34, 14, **L), P(54, 26, **R), P(60, 26, **L), P(106, 26, **L), P(118, 14, **L), P(126, 14, **L), P(142, 26, **R), P(146, 26, **L), P(224, 26)),
    fig("kind_pink", P(0, 33, **L), P(BLITZ1 - 8, 33, haltung="winkt", **L), P(108, 33, **L), P(146, 33, haltung="jubelt", **L), P(224, 33)),
    fig("kind_gelb", P(0, 41, **L), P(BLITZ1 - 8, 41, haltung="winkt", **L), P(108, 41, **L), P(146, 41, haltung="jubelt", **L), P(224, 41)),
    fig("hund", P(48, 72, **L), P(60, 40, bogen=5, **L), P(BLITZ1, 22, haltung="sitzt", **L), P(108, 22, haltung="geht", **R), P(130, 48, haltung="sitzt", **L), P(BLITZ2 + 9, 48))],
    [eff("ausruf", 108, 16, 26, 0), eff("herz", 140, 18, 37, 3)], ende=224, hinten=hinten, extra=extra)

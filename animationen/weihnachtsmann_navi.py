"""Der Weihnachtsmann fliegt nach Navi. Das sagt „jetzt abbiegen“, und der Schlitten landet mitten im Ententeich."""
from basis import WEISS
from szene import P, eff, fig, szene

NAME = "weihnachtsmann_navi"
TITEL = "Der Weihnachtsmann fliegt nach Navi"
MODELL = "Opus 5.5"

AB, PLATSCH, HOCH = 62, 92, 170
NACHT, KANTE, SCHNEE, WASSER, UFER = (4, 6, 30), (215, 225, 250), (120, 130, 175), (30, 80, 190), (90, 140, 230)
PFEILE = {"r": ["...1.", "11111", "...1."], "u": ["..1..", "..1..", "11111", ".111.", "..1.."], "f": [".11.", "...1", "..1.", "....", "..1."], "o": [".....", "...1.", "1.1..", ".1...", "....."]}
ENTEN = [(36, 0), (46, 1)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, NACHT)
        b.rechteck(0, 13, 64, 1, KANTE)
        b.rechteck(0, 14, 64, 2, SCHNEE)
        b.rechteck(30, 13, 22, 3, WASSER)
        b.rechteck(30, 13, 22, 1, UFER)
        for sx, sy in ((8, 1), (20, 4), (44, 2), (58, 5), (33, 0)):
            b.setze(sx, sy, (150, 150, 190))


def sx_sy(f):
    for (t0, x0, y0), (t1, x1, y1) in zip(BAHN, BAHN[1:]):
        if t0 <= f <= t1:
            p = (f - t0) / (t1 - t0)
            return x0 + (x1 - x0) * p, y0 + (y1 - y0) * p
    return BAHN[-1][1], BAHN[-1][2]


BAHN = [(0, -10, 8), (AB, 14, 8), (PLATSCH, 41, 16), (HOCH, 41, 16), (HOCH + 24, 41, 9), (250, 74, 2)]


def extra(bild, f, leer):
    x, y = sx_sy(f)
    if f < PLATSCH - 6 or HOCH + 10 <= f:               # das Navi über dem Schlitten
        art = "r" if f < AB - 10 else "u" if f < PLATSCH else "o"
    elif PLATSCH + 16 <= f < HOCH + 10:
        art = "f"
    else:
        art = None
    if art:
        bx, by = round(x) - 3, max(0, round(y) - 15)
        bild.rechteck(bx, by, 7, 6 if art != "r" else 5, (60, 60, 80))
        bild.rechteck(bx + 1, by + 1, 5, 4 if art != "r" else 3, (0, 0, 0))
        bild.figur(bx + 1, by + 1, PFEILE[art][:4], {"1": (60, 255, 80) if art in "ro" else (255, 220, 0) if art == "f" else (60, 255, 80)})
    if PLATSCH <= f < HOCH + 24:                        # er steckt im Teich
        bild.rechteck(33, 13, 18, 1, UFER)
        bild.rechteck(33, 14, 18, 2, WASSER)
        if f < PLATSCH + 12:                            # Platsch
            u = f - PLATSCH
            for dx in (-8, -5, 5, 8):
                bild.setze(41 + dx + (u // 3) * (1 if dx > 0 else -1), 11 - u // 2 + (u * u) // 20, WEISS)
    if HOCH <= f < HOCH + 60 and f % 6 < 3:            # es tropft
        bild.setze(round(x) - 3, round(y) + 1 + (f % 6), (120, 170, 255))
        bild.setze(round(x) + 3, round(y) + 2 + (f % 6), (120, 170, 255))
    for i, (ex, k) in enumerate(ENTEN):                 # die Enten
        dx = 0 if f < PLATSCH else min(10, (f - PLATSCH) // 2) * (-1 if i == 0 else 1) if f < HOCH + 30 else max(0, 10 - (f - HOCH - 30) // 3) * (-1 if i == 0 else 1)
        if ENTEN[0][0] - 10 <= ex + dx <= 52 and (ex + dx >= 30):
            ux = ex + dx
            bild.rechteck(ux, 12, 3, 1, (240, 240, 245))
            bild.setze(ux + (2 if i else 0), 11, (240, 240, 245))
            bild.setze(ux + (3 if i else -1), 11, (255, 140, 0))


bilder = szene("kammer", [
    fig("weihnachtsschlitten", *[P(t, x, y=y) for t, x, y in BAHN])],
    [eff("ausruf", PLATSCH + 2, 16, 34, 6), eff("ausruf", PLATSCH + 4, 16, 52, 6), eff("frage", PLATSCH + 18, 30, 46, 0), eff("stern", HOCH + 30, 16, 50, 4)], ende=250, hinten=hinten, extra=extra)

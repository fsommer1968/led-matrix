"""Lautlos schwebt die Gondel über das Tal. In der Gegengondel sitzt eine Kuh und will auch Ski fahren."""
from basis import GELB, ROT, WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "gondel"
TITEL = "Die Gondel"
MODELL = "Opus 5.5"

KABINE = [".......s.......", "......sss......", "......s.s......", ".ccccccccccccc.", "ccccccccccccccc", "cwwwwwwwwwwwwwc", "cwwwwwwwwwwwwwc", "cwwwwwwwwwwwwwc", "cwwwwwwwwwwwwwc", "ccccccccccccccc", "ccccccccccccccc", ".ddddddddddddd."]
KUH = ["h.....h", ".bbwbb.", "bbxwxbb", ".bwwwb.", "..ppp..", "..pkp.."]
FK = {"h": (235, 220, 180), "b": (120, 60, 20), "w": WEISS, "x": (10, 10, 10), "p": (255, 140, 170), "k": (90, 30, 40)}
KOPF = ["mmm", "mmm", "hxh", "hhh"]


def seil(x):
    return round(5 - x * 0.06)


def gondel(bild, x, farbe, gaeste, y):
    f = {"s": (150, 155, 175), "c": farbe, "d": tuple(c // 2 for c in farbe), "w": (255, 220, 130)}
    bild.figur(x, y, KABINE, f)
    if gaeste == "kuh":
        bild.figur(x + 4, y + 4, KUH, FK)
        bild.rechteck(x + 2, y + 3, 1, 6, (0, 200, 255))  # die Skier
        bild.rechteck(x + 12, y + 3, 1, 6, (0, 200, 255))
    else:
        for k, (dx, m) in enumerate(((2, ROT), (6, (0, 140, 255)), (10, (255, 0, 160)))):
            auf = gaeste == "staunt" and k == 1
            bild.figur(x + dx, y + 5 - auf, KOPF, {"m": m, "h": (235, 180, 140), "x": (20, 20, 30)})
            bild.rechteck(x + dx, y + 9, 3, 1, farbe)


def hinten(bild, f, leer):
    for b in (bild, leer):
        for x in range(64):
            b.setze(x, seil(x) - 3 if seil(x) - 3 >= 0 else 0, (90, 95, 115))


def extra(bild, f, leer):
    halt, weiter = 78, 160
    def weg(a, m, z):
        if f < halt:
            return zwischen(f, 4, halt, a, m)
        if f < weiter:
            return m
        return zwischen(f, weiter, 242, m, z)
    xl = round(weg(-18, 12, 68))
    xr = round(weg(68, 37, -18))
    schw = 1 if halt <= f < halt + 24 and f // 6 % 2 else 0
    bild.rechteck(0, 1, 64, 1, (110, 115, 135))
    bild.rechteck(0, 2, 64, 1, (70, 75, 95))
    if f < halt + 28 or f > weiter:
        gaeste = "normal"
    else:
        gaeste = "staunt"
    gondel(bild, xr, (0, 150, 70), "kuh", 2 - schw)
    gondel(bild, xl, (210, 20, 40), gaeste, 2 - (1 - schw if halt <= f < halt + 24 else 0))


bilder = szene("berge", [], [eff("note", 166, 24, 40, 0), eff("herz", 182, 22, 34, 0)], ende=240, hinten=hinten, extra=extra)

"""Mitten im Winterschlaf klingelt in der Bärenhöhle ein Wecker. Der Bär wirft ihn hinaus und schläft weiter."""
from basis import WEISS
from szene import L, P, R, eff, fig, schnarchen, szene, zwischen

NAME = "baer_winterschlaf"
TITEL = "Der Bär hält Winterschlaf"
MODELL = "Opus 5.5"

KLINGEL1, WURF1, KLINGEL2, WURF2 = 40, 58, 182, 200
FELS, HOEHLE = (90, 90, 105), (18, 14, 22)
BAER = ["..........b..b..", "..bbbb....bbbb..", ".bbbbbbbbbbbbbb.", "bbbbbbbbbbbbxxmn", "bbbbbbbbbbbbbbmm", "bbbbbbbbbbbbbb.."]
FB = {"b": (120, 60, 25), "x": (40, 20, 10), "m": (190, 130, 80), "n": (20, 10, 10)}
UHR = [".r.r.", "rwwwr", "rwkwr", "rwwwr", ".r.r."]
FU = {"r": (230, 20, 30), "w": WEISS, "k": (0, 0, 0)}


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, (4, 6, 30))
        b.rechteck(0, 13, 64, 1, (215, 225, 250))
        b.rechteck(0, 14, 64, 2, (120, 130, 175))
        for y in range(1, 14):                          # der Fels mit der Höhle
            w = min(36, 14 + y * 3)
            b.rechteck(0, y, w, 1, FELS)
            if y >= 5:
                b.rechteck(2, y, w - 8, 1, HOEHLE)
        b.rechteck(0, 1, 18, 1, (215, 225, 250))
        for x, y in ((44, 1), (52, 4), (60, 2), (40, 6)):
            b.setze(x, y, (150, 150, 190))


def uhr_ort(f):
    for wurf, start in ((WURF1, 0), (WURF2, 1)):
        u = f - wurf
        if 0 <= u < 16:
            p = u / 15
            zx = 48 if start == 0 else 60
            return round(24 + (zx - 24) * p), round(8 - 12 * p * (1 - p) * 1.5 + 2 * p)
    if f < WURF1:
        return 24, 8
    if f < 150:
        return 48, 10
    if f < 168:                                         # das Eichhörnchen bringt sie zurück
        return round(zwischen(f, 150, 168, 48, 30)), 5
    if f < 174:
        return round(zwischen(f, 168, 174, 30, 24)), 8
    if f < WURF2:
        return 24, 8
    return 60, 10


def extra(bild, f, leer):
    klingelt = any(0 <= f - t < WURF - t for t, WURF in ((KLINGEL1, WURF1), (KLINGEL2, WURF2)))
    tatze = any(0 <= f - w < 6 for w in (WURF1 - 3, WURF2 - 3))
    bild.figur(4, 8, BAER, FB)
    if tatze:
        bild.rechteck(19, 8, 3, 2, FB["b"])
    elif not klingelt:
        schnarchen(bild, f, 20, 2, (160, 180, 255))
    ux, uy = uhr_ort(f)
    if ux < 64:
        bild.figur(ux + (f % 2 if klingelt else 0), uy, UHR, FU)
    if klingelt and f % 6 < 3:
        for dx, dy in ((-2, 0), (6, 0), (-2, 3), (6, 3)):
            bild.setze(ux + dx, uy + dy, (255, 230, 80))


bilder = szene("kammer", [fig("eichhoernchen", P(130, 72, **L), P(148, 50, **L), P(152, 50, **L), P(168, 34, **L), P(176, 34, **R), P(180, 34, **R), P(190, 40, **R), P(208, 52, **R), P(214, 52, **R), P(234, 72, **R))],
    [eff("ausruf", KLINGEL1 + 4, 14, 14, 3), eff("ausruf", KLINGEL2 + 4, 14, 14, 3), eff("frage", 216, 24, 52, 0), eff("stern", WURF1 + 15, 16, 50, 8)], ende=246, hinten=hinten, extra=extra)

"""Ganz oben im All schwebt der Astronaut. Unter ihm dreht sich die Erde, und überall blitzt das Feuerwerk."""
import math

from basis import GELB, WEISS, mischen
from szene import blume, eff, szene, zwischen

NAME = "feuerwerk_all"
TITEL = "Feuerwerk aus dem All"
MODELL = "Opus 5.5"

ASTRO = [["...www...", "..wwwww..", "..wbbyw..", "..wbbbw..", "...www...", ".gwwwwwg.", "w.wrwwg.w", "..wwwww..", "..ww.ww..", "..ww.ww.."],
         ["...www...", "..wwwww..", "..wbbyw.w", "..wbbbw.w", "...www.w.", ".gwwwwww.", "w.wrwwg..", "..wwwww..", "..ww.ww..", "..ww.ww.."]]
FA = {"w": (215, 220, 235), "b": (20, 60, 160), "y": (255, 210, 90), "g": (110, 115, 140), "r": (255, 0, 0)}
STERNE = [(4, 2), (14, 6), (25, 1), (37, 4), (49, 2), (60, 5), (57, 1), (9, 9), (31, 7)]
MX, MY, RAD = 32, 62, 52                        # die Erde


def rand(x):
    return round(MY - math.sqrt(RAD * RAD - (x - MX) ** 2))


LAND = [(0, 9), (17, 24), (33, 47), (58, 63), (72, 85)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, (0, 0, 0))
        for n, (x, y) in enumerate(STERNE):
            b.setze(x, y, (120, 120, 150) if n % 2 else (200, 200, 220))
        for x in range(64):
            y0 = rand(x)
            b.rechteck(x, y0, 1, 1, (70, 150, 255))
            q = (x + f // 12) % 96
            land = any(a <= q <= e for a, e in LAND)
            for y in range(y0 + 1, 16):
                da = land
                b.setze(x, y, (0, 95, 40) if da else (0, 30, 110))


ORTE = [(52, 11, 40, (255, 80, 80)), (44, 9, 62, (255, 200, 60)), (56, 11, 84, (80, 255, 120)), (34, 9, 104, (255, 90, 255)), (24, 9, 128, (80, 200, 255)),
        (46, 9, 146, (255, 160, 40)), (12, 10, 162, (255, 80, 80)), (32, 9, 178, (120, 255, 80)), (54, 10, 188, (255, 220, 80)), (20, 9, 200, (255, 90, 255))]


def extra(bild, f, leer):
    for x, y, t, c in ORTE:
        blume(bild, f, t, x, y, c, 4)
    x = round(zwischen(f, 0, 250, 6, 30))
    y = 1 + (math.sin(f / 18) > 0)
    winkt = any(t + 4 < f < t + 34 for t in (84, 162, 200))
    bild.figur(x, y, ASTRO[1 if winkt and f // 5 % 2 else 0], FA)


bilder = szene("himmel", [], [eff("herz", 168, 22, 34, 1), eff("herz", 206, 22, 42, 1)], ende=250, hinten=hinten, extra=extra)

"""Ein Snowboarder springt über die Kante, dreht sich in der Luft und landet in einer Schneewolke. Das Publikum ist begeistert."""
import math

from basis import WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "snowboard"
TITEL = "Der große Sprung"
MODELL = "Opus 5.5"

FAHRER = ["....rrr..", "....rrk..", "....hhh..", "g.cccc.g.", ".gccccg..", "..cccc...", "..bb.bb..", "..b...b..", "oooooooooo"]
FARBEN = {"r": (255, 210, 0), "k": (0, 0, 0), "h": (214, 173, 143), "c": (0, 200, 120), "g": (0, 200, 120), "b": (60, 60, 200), "o": (255, 60, 0)}


def hang(x):
    if x < 22:
        return 4 + 5 * x / 22
    return 14


def hinten(bild, f, leer):
    for b in (bild, leer):
        for x in range(23):
            y = round(hang(x)) + 1
            b.rechteck(x, y, 1, 16 - y, (70, 88, 150))
            b.setze(x, y, WEISS)
        b.rechteck(22, 9, 1, 5, (150, 165, 215))


def gedreht(bild, cx, cy, winkel):
    """Der Fahrer, um seine Mitte gedreht."""
    c, s = math.cos(winkel), math.sin(winkel)
    for y in range(-7, 8):
        for x in range(-7, 8):
            qx, qy = round(x * c + y * s + 4.5), round(-x * s + y * c + 4)
            if 0 <= qy < 9 and 0 <= qx < len(FAHRER[qy]) and FAHRER[qy][qx] != ".":
                bild.setze(cx + x, cy + y, FARBEN[FAHRER[qy][qx]])


def extra(bild, f, leer):
    for start, drehungen in ((14, 1), (138, 2)):
        u = f - start
        if 0 <= u < 34:                         # Anfahrt
            x = zwischen(u, 0, 34, -8, 20)
            gedreht(bild, round(x), round(hang(max(0, x))) - 4, 0.22)
        elif 34 <= u < 66:                      # Flug
            p = (u - 34) / 32
            x, y = 20 + 22 * p, 5 + 4 * p - 4 * 3 * p * (1 - p) + (1 if p > 0.5 else 0) * 0
            gedreht(bild, round(x), round(y), 0.22 + (2 * math.pi * drehungen - 0.22) * p)
        elif 66 <= u < 112:                     # Landung, er fährt aus
            x = zwischen(u, 66, 112, 42, 78)
            gedreht(bild, round(x), 9, 0)
            if u < 100:
                for k in range(16):
                    v = (u - 66) + k % 4
                    if v < 26:
                        w = math.pi * (k + 0.5) / 16
                        bild.setze(42 + math.cos(w) * v * 0.8, 12 - math.sin(w) * v * 0.5, WEISS)


bilder = szene("schneefeld", [
    fig("kind_pink", P(0, 52, **L), P(86, 52, haltung="jubelt", bewegung="huepfen", **L), P(124, 52, **L), P(212, 52, haltung="jubelt", bewegung="huepfen", **L), P(246, 52)),
    fig("kind_rot", P(0, 60, **L), P(84, 60, haltung="jubelt", bewegung="huepfen", **L), P(124, 60, **L), P(212, 60, haltung="jubelt", bewegung="huepfen", **L), P(246, 60))],
    [eff("ausruf", 60, 14, 56, 1), eff("ausruf", 182, 14, 56, 1), eff("konfetti", 214, 32, 43, 0), eff("herz", 218, 24, 43, 4)], ende=246, hinten=hinten, extra=extra)

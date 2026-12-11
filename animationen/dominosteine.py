"""Der Wichtel stupst den ersten Dominostein an, und alle kippen der Reihe nach um. Der letzte trifft den Schalter – da geht der Christbaum an."""
import math

from basis import GELB, ROT, WEISS
from szene import P, R, eff, fig, szene, zwischen

NAME = "dominosteine"
TITEL = "Die Dominosteine"
MODELL = "Opus 5.5"

START, SCHRITT, N = 62, 11, 6
AN = START + SCHRITT * (N - 1) + 20
BRAUN, HELL = (190, 85, 25), (255, 235, 200)
KERZEN = [(54, 3), (52, 6), (56, 7), (50, 10), (54, 10), (58, 11)]


def stein(bild, x, winkel):
    """Ein Dominostein 2 × 6, um die rechte untere Ecke gekippt."""
    c, s = math.cos(winkel), math.sin(winkel)
    for k in range(0, 15):
        for q in range(0, 3):
            h, b = k * 0.5, q * 0.5
            bild.setze(round(x - b * c + h * s), round(13 - h * c - b * s), HELL if 3 <= k <= 4 or 9 <= k <= 10 else BRAUN)


def hinten(bild, f, leer):
    an = f >= AN
    for b in (bild, leer):
        for k in range(12):                     # Christbaum
            halb = (k % 4) + k // 4
            b.rechteck(54 - halb, 2 + k - k // 12, halb * 2 + 1, 1, (0, 120, 45) if an else (0, 50, 28))
        b.rechteck(54, 13, 1, 1, (100, 50, 15))
    for k, (x, y) in enumerate(KERZEN):
        if an:
            bild.setze(x, y, (GELB, ROT, (0, 160, 255), WEISS)[(k + f // 8) % 4])
    if an:
        bild.rechteck(53, 1, 3, 1, GELB)
        bild.rechteck(54, 0, 1, 3, GELB)


def extra(bild, f, leer):
    for k in range(N):
        u = f - START - SCHRITT * k
        ziel = 0.95 if k < N - 1 else math.pi / 2
        w = ziel * min(1, max(0, u) / 18) ** 2 if u > 0 else 0
        stein(bild, 12 + 6 * k, w)
    gedrueckt = f >= AN - 3
    bild.rechteck(46, 12 if not gedrueckt else 13, 2, 1, (0, 220, 90) if gedrueckt else ROT)


bilder = szene("kammer", [
    fig("wichtel", P(4, -6, **R), P(40, 4, **R), P(START - 4, 4, bewegung="wackeln", **R), P(START + 6, 4, **R), P(AN + 8, 4, bewegung="huepfen", **R), P(236, 4, **R), P(254, 4))],
    [eff("frage", 42, 14, 5, 0), eff("ausruf", START + 16, 20, 5, 0), eff("konfetti", AN + 2, 50, 30, 0), eff("herz", AN + 14, 30, 14, 2), eff("note", AN + 30, 40, 32, 2)], hinten=hinten, extra=extra)

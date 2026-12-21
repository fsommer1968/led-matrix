"""In der Neujahrsnacht blinkt das Kind am Fenster mit der Lampe über das Tal, und am Hang gegenüber blinkt ein Haus zurück. Immer mehr Fenster antworten, bis ihre Lichter am ganzen Hang ein großes Herz bilden."""
import math

from szene import eff, szene
from basis import dimmen

NAME = "lichtgruss"
TITEL = "Der Lichtergruß über das Tal"
MODELL = "Opus 5.6"

HIMMEL, HANG, STERN = (4, 6, 30), (18, 28, 70), (150, 150, 190)
WAND, DACH, RAHMEN, DUNKEL, HELL = (120, 24, 18), (235, 242, 255), (235, 225, 200), (10, 12, 40), (255, 205, 70)
SCHNEE, MAUER, AUS, WARM = (110, 128, 185), (96, 34, 36), (48, 14, 22), (255, 200, 40)
GLUT, DACHGLUT, SCHEIN = (130, 0, 24), (255, 0, 40), (215, 110, 10)     # im Herzen; SCHEIN = angestrahlte Wand
MUETZE, HAUT, JACKE, LAMPE = (255, 0, 0), (214, 173, 143), (0, 90, 255), (255, 250, 210)
# die Häuser am Hang: Spalte und Reihe im Raster, 5 × 3 Pixel je Platz; # = Teil des Herzens, o = bleibt dunkel
PLAN = (".##.##.",
        "#######",
        "o#####o",
        "o.###.o",
        "...#..o")
RX, RY = 28, 1
HAEUSER = [(i, j, z == "#") for j, zeile in enumerate(PLAN) for i, z in enumerate(zeile) if z != "."]
# in dieser Reihenfolge antworten die Fenster: Bild, ab dem sie an bleiben
ERSTES = (3, 4)
AN = {}
_folge = sorted([(i, j) for i, j, h in HAEUSER if h], key=lambda p: (abs(p[0] - 3) + abs(p[1] - 4) * 1.3, p[0]))
for _k, _p in enumerate(_folge):
    AN[_p] = 98 if _k == 0 else 107 + (_k if _k < 4 else 4 + (_k - 4) * 0.6) * 4.5
GRUSS1, ANTWORT, GRUSS2, ALLE = 26, 52, 76, 170


def blinkt(f, t):
    """Zweimal kurz hintereinander: an, aus, an."""
    return t <= f < t + 6 or t + 10 <= f < t + 16


def rakete(bild, f, t, x, y, farbe):
    u = f - t
    if -10 <= u < 0:
        bild.setze(x, y + (13 - y) * -u / 10, (255, 255, 255))
    elif 0 <= u < 24:
        c = dimmen(farbe, 1 if u < 14 else 0.5 if u < 19 else 0.25)
        rad = min(3, 1 + u * 0.5)
        for k in range(8):
            w = k * math.pi / 4
            bild.setze(x + rad * math.cos(w), y + rad * math.sin(w), c)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        b.setze(18, 12, STERN)
        for y in range(16):                         # der Hang gegenüber
            x = 33 - y // 2 * 2
            b.rechteck(x, y, 64 - x, 1, HANG)
        b.rechteck(0, 15, 64, 1, SCHNEE)
        # das Haus am linken Rand mit dem großen Fenster
        b.rechteck(0, 3, 17, 13, WAND)
        b.rechteck(0, 1, 16, 1, DACH)
        b.rechteck(0, 2, 19, 1, DACH)
        b.rechteck(2, 4, 13, 11, RAHMEN)
        b.rechteck(3, 5, 11, 9, DUNKEL)
        for i, j, _ in HAEUSER:
            haus(b, i, j, AUS)


def haus(b, i, j, licht, dach=SCHNEE, wand=MAUER):
    x, y = RX + i * 5, RY + j * 3
    b.rechteck(x, y, 4, 1, dach)
    b.rechteck(x, y + 1, 4, 1, wand)
    b.rechteck(x + 1, y + 1, 2, 1, licht)


def extra(bild, f, leer):
    rakete(bild, f, 14, 22, 4, (255, 60, 170))
    rakete(bild, f, ALLE + 20, 22, 6, (0, 200, 255))
    an = blinkt(f, GRUSS1) or blinkt(f, GRUSS2) or f >= 102
    if an:
        bild.rechteck(3, 5, 11, 9, HELL)
    # das Kind am Fenster hält die Lampe hoch
    hopst = 1 if f >= ANTWORT and f < GRUSS2 - 4 and (f // 4) % 2 or f >= ALLE and (f // 5) % 2 else 0
    y = 7 - hopst
    d = 1 if an else 0.45
    bild.rechteck(4, y, 5, 2, dimmen(MUETZE, d))
    bild.rechteck(4, y + 2, 5, 2, dimmen(HAUT, d))
    bild.setze(5, y + 2, (0, 0, 0))
    bild.setze(7, y + 2, (0, 0, 0))
    bild.rechteck(3, y + 4, 7, 14 - y - 4, dimmen(JACKE, d))
    bild.rechteck(10, y + 2, 1, 3, dimmen(JACKE, d))
    bild.rechteck(10, y - 1, 3, 3, LAMPE if an else dimmen(WARM, 0.35))
    # die Fenster antworten
    for i, j, teil in HAEUSER:
        if not teil:
            continue
        ein = f >= AN[(i, j)] or (i, j) == ERSTES and (blinkt(f, ANTWORT))
        if ein:
            u = f - ALLE - abs(i - 3) * 2           # von der Mitte aus glüht der ganze Hang auf
            if u >= 0:
                x, y = RX + i * 5, RY + j * 3
                for di, dj, dx, dy, breit, hoch in ((1, 0, 4, 0, 1, 2), (0, 1, 0, 2, 4, 1), (1, 1, 4, 2, 1, 1)):
                    if (i + di, j + dj, True) in HAEUSER and f - ALLE - 2 * max(abs(i - 3), abs(i + di - 3)) >= 8:   # die Lücke zum nächsten Haus des Herzens
                        bild.rechteck(x + dx, y + dy, breit, hoch, GLUT)
            haus(bild, i, j, WARM, DACHGLUT if u >= 0 else SCHNEE, SCHEIN)


bilder = szene("kammer", [],
    [eff("frage", 43, 9, 21, 4), eff("ausruf", ANTWORT + 3, 14, 20, 3), eff("herz", ALLE - 4, 18, 21, 6)],
    ende=226, hinten=hinten, extra=extra)

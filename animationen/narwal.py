"""Zwei Narwale tauchen im Eisloch auf und fechten mit ihren langen Zähnen. Der kleine Heuler schaut gebannt zu."""
import math

from basis import GELB, WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "narwal"
TITEL = "Das Duell der Narwale"
MODELL = "Opus 5.5"

KOERPER = ["...ssss....", "..ssssssss.", ".sssssskss.", "ssssssssss.", "ssswwwwwww.", "sswwwwwww.."]
FARBEN = {"s": (110, 130, 175), "w": (205, 215, 235), "k": (0, 0, 0)}


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 12, 64, 4, (200, 215, 245))
        b.rechteck(13, 12, 49, 4, (0, 35, 110))
        b.rechteck(12, 13, 1, 3, (120, 150, 210))
        b.rechteck(62, 13, 1, 3, (120, 150, 210))


def wal(bild, x, hoch, spitze, links):
    """x: linke Kante, hoch: wie weit er aus dem Wasser schaut, spitze: (dx, dy) des Zahns."""
    hoch = round(hoch)
    if hoch <= 0:
        return
    z = KOERPER[:hoch]
    y = 12 - hoch
    bild.figur(x, y, z, FARBEN, spiegeln=links)
    if hoch >= 3:
        mx = x + 10 if not links else x
        s = -1 if links else 1
        bild.linie(mx, y + 2, mx + s * spitze[0], y + 2 + spitze[1], (255, 235, 180))


def extra(bild, f, leer):
    hoch = zwischen(f, 24, 40, 0, 6) - zwischen(f, 230, 244, 0, 6)
    hoch2 = zwischen(f, 46, 62, 0, 6) - zwischen(f, 230, 244, 0, 6)
    if f < 92:
        a, b = (9, -5), (9, -5)
    elif f < 192:                               # sie fechten
        t = (f - 92) // 7 % 4
        a = [(9, -6), (10, -2), (9, -5), (10, -1)][t]
        b = [(10, -1), (9, -5), (10, -2), (9, -6)][t]
    else:
        a, b = (8, -6), (8, -6)
    nah = round(zwischen(f, 76, 92, 0, 3)) + (1 if 92 <= f < 192 and (f - 92) % 14 < 5 else 0)
    if 200 <= f:
        nah = 2
    wal(bild, 16 + nah, hoch, a, False)
    wal(bild, 46 - nah, hoch2, b, True)
    if 92 <= f < 192 and (f - 92) % 7 < 3:      # es klirrt
        for k in range(4):
            w = k * math.pi / 2 + f
            r = 1 + (f - 92) % 7
            bild.setze(37 + r * math.cos(w), 5 + r * math.sin(w), GELB if k % 2 else WEISS)
    for x in range(13, 62):                     # Wasseroberfläche
        y = 12 + (1 if math.sin(x / 2.5 + f // 4 * 0.8) > 0.4 else 0)
        for yy in range(12, 16):
            bild.setze(x, yy, (120, 180, 240) if yy == y else (0, 35, 110) if yy > y else bild.hole(x, yy))
    for t, x in ((24, 22), (46, 52)):           # Platsch
        u = f - t
        if 0 <= u < 16:
            for k in range(7):
                bild.setze(x + (k - 3) * u / 4, 11 - (4 + k % 3) * 4 * (u / 16) * (1 - u / 16), WEISS)


bilder = szene("schneefeld", [
    fig("heuler", P(0, 6, y=11, haltung="vorn", **R), P(26, 6, y=11, **R), P(96, 6, y=11, bewegung="huepfen", **R), P(192, 6, y=11, **R), P(246, 6, y=11))],
    [eff("ausruf", 28, 16, 6, 1), eff("herz", 204, 30, 37, 4)], ende=246, hinten=hinten, extra=extra)

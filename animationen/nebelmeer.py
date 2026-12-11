"""Nur die Gipfel schauen aus dem Nebelmeer. Da taucht ein Wal auf, springt über die Wolken und begeistert den Wanderer."""
import math

from basis import GELB, WEISS
from szene import P, R, L, eff, fig, szene, zwischen

NAME = "nebelmeer"
TITEL = "Das Nebelmeer"
MODELL = "Opus 5.5"

WAL = ["......bbbbbb..........", "...bbbbbbbbbbb......bb", ".bbbbbbbbbbbbbbb...bbb", "bbbkbbbbbbbbbbbbb.bbb.", "bbbbbbbbbbbbbbbbbbbb..", "wwwwwbbbbbbbbbbbbb....", ".wwwwwwwbbbbbb........", "...wwwww.bb..........."]
FARBEN = {"b": (50, 110, 220), "w": (215, 230, 250), "k": (0, 0, 0)}


def hinten(bild, f, leer):
    for b in (bild, leer):
        for y in range(16):                     # Morgenhimmel
            farbe = ((30, 10, 60), (90, 25, 70), (170, 60, 50), (220, 110, 40))[min(3, y // 3)]
            b.rechteck(0, y, 64, 1, farbe)
        for x0, oben, br in ((10, 11, 2), (60, 7, 1.0)):
            for y in range(oben, 16):
                h = (y - oben) * br + 2
                b.rechteck(round(x0 - h), y, round(2 * h) + 1, 1, (45, 30, 60))
    hoch = round(zwischen(f, 10, 120, 13, 4))
    bild.kreis(40, hoch, 3, GELB)


def wal(bild, x, y, winkel):
    c, s = math.cos(winkel), math.sin(winkel)
    for py in range(-12, 13):
        for px in range(-13, 14):
            qx, qy = round(px * c + py * s + 11), round(-px * s + py * c + 4)
            if 0 <= qy < len(WAL) and 0 <= qx < len(WAL[qy]):
                z = WAL[qy][21 - qx]
                if z != ".":
                    bild.setze(x + px, y + py, FARBEN[z])


def extra(bild, f, leer):
    for t in (70, 160):
        u = (f - t) / 56
        if 0 <= u <= 1:
            x = 18 + 34 * u
            y = 20 - 48 * u * (1 - u)
            wal(bild, round(x), round(y), -0.9 + 1.8 * u)
    for x in range(64):                         # der Nebel
        y = 12 + round(0.9 * math.sin(x / 6 + f // 6 * 0.25) + 0.5 * math.sin(x / 2.7 - f // 6 * 0.2))
        for yy in range(y, 16):
            bild.setze(x, yy, (235, 215, 220) if yy == y else (190, 165, 190))


bilder = szene("himmel", [
    fig("wanderer", P(0, 10, y=11, **R), P(76, 10, y=11, haltung="schaut", **R), P(130, 10, y=11, haltung="jubelt", bewegung="huepfen", **R), P(156, 10, y=11, **R), P(216, 10, y=11, haltung="jubelt", bewegung="huepfen", **R), P(250, 10, y=11))],
    [eff("ausruf", 86, 16, 16, 0), eff("herz", 130, 24, 20, 2), eff("herz", 218, 24, 20, 2)], ende=250, hinten=hinten, extra=extra)

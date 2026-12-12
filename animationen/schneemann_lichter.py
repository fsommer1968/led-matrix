"""Zwei Kinder wickeln dem Schneemann eine lange Lichterkette um den Bauch. Dann wird eingesteckt – und der Schneemann leuchtet bunt in der Nacht."""
import math

from basis import BUNT, WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "schneemann_lichter"
TITEL = "Der leuchtende Schneemann"
MODELL = "Opus 5.5"

WICKELN, STECKER = 30, 150
PUNKTE = [(32 + round((4 - k * 0.12) * math.cos(k * 0.9)), 12 - k // 3) for k in range(24)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, (4, 6, 30))
        b.rechteck(0, 13, 64, 1, (215, 225, 250))
        b.rechteck(0, 14, 64, 2, (120, 130, 175))
        for sx, sy in ((5, 2), (14, 6), (47, 1), (58, 4), (22, 1)):
            b.setze(sx, sy, (150, 150, 190))
        b.kreis(32, 10, 3, WEISS)
        b.kreis(32, 5, 2, WEISS)
        b.setze(31, 4, (0, 0, 0))
        b.setze(33, 4, (0, 0, 0))
        b.setze(34, 5, (255, 150, 0))
        b.rechteck(30, 1, 5, 1, (40, 40, 50))
        b.rechteck(31, 0, 3, 1, (40, 40, 50))
        b.rechteck(54, 8, 2, 5, (90, 90, 100))          # Steckdose am Pfosten
        b.setze(54, 9, (230, 230, 230))


def extra(bild, f, leer):
    n = round(zwischen(f, WICKELN, STECKER - 20, 0, len(PUNKTE)))
    an = f >= STECKER
    for k, (x, y) in enumerate(PUNKTE[:n]):
        bild.setze(x, y, BUNT[(k + f // 6) % len(BUNT)] if an else (70, 70, 80))
    if n:
        bild.linie(PUNKTE[n - 1][0], PUNKTE[n - 1][1], 53, 9, (60, 60, 70)) if f >= STECKER - 20 else None
    if an:                                              # der Schneemann lacht
        bild.linie(31, 6, 33, 6, (0, 0, 0))


bilder = szene("kammer", [
    fig("kind_rot", P(0, -6, **R), P(WICKELN, 24, **R), P(WICKELN + 30, 24, bewegung="huepfen", **R), P(STECKER - 30, 24, **R), P(STECKER, 24, haltung="jubelt"), P(240, 24, haltung="jubelt")),
    fig("kind_gelb", P(0, 70, **L), P(WICKELN, 40, **L), P(STECKER - 24, 40, **L), P(STECKER - 8, 51, **R), P(STECKER + 4, 46, haltung="jubelt"), P(240, 46, haltung="jubelt"))],
    [eff("stern", STECKER, 20, 32, 0), eff("herz", STECKER + 20, 30, 24, 0), eff("herz", STECKER + 30, 30, 46, 0)],
    ende=240, hinten=hinten, extra=extra)

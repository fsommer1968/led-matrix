"""Der Siebenschläfer schläft in seiner Baumhöhle. Der Wecker klingelt, er wirft ihn hinaus – und schnarcht weiter."""
import math

from basis import GELB, ROT, WEISS
from szene import eff, szene, zwischen

NAME = "siebenschlaefer"
TITEL = "Der Siebenschläfer"
MODELL = "Opus 5.5"

SCHLAEFT = ["......ggg....", "....ggggggg..", "gg.gggggggggg", "ggggggggkkgwn", ".gggggggggww.", "..wwwwwwww..."]
WACH = ["......g..g..", "......ggggg.", "ggg...gkgkgg", "gggg..ggwwgn", ".gggggggww..", "...gggwwww..", "...ggwwwwg..", "...gg..gg..."]
SAUER = ["......g..g..", "......ggggg.", "ggg...kkgkkg", "gggg..ggwwgn", ".gggggggwwgg", "...gggwwwwg.", "...ggwwww...", "...gg..gg..."]
FARBEN = {"g": (150, 150, 165), "w": (235, 235, 240), "k": (0, 0, 0), "n": (255, 120, 130)}
KLINGELT, WACHT, STELLT, SCHLAF = 58, 90, 136, 176


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, (74, 36, 12))  # Baumstamm
        for y in range(1, 15):                  # die Höhle
            halb = round(23 * math.sqrt(max(0, 1 - ((y - 7.5) / 8) ** 2)))
            b.rechteck(32 - halb, y, halb * 2, 1, (18, 8, 12))
        b.rechteck(20, 13, 24, 2, (170, 80, 10))  # Laub
        b.rechteck(20, 13, 24, 1, (215, 125, 20))


def wecker(bild, x, hoch, laut, f):
    bild.kreis(x + 2, 9 - hoch, 3, (230, 30, 30))
    bild.kreis(x + 2, 9 - hoch, 2, WEISS)
    bild.setze(x + 2, 9 - hoch, (0, 0, 0))
    bild.setze(x + 2, 8 - hoch, (0, 0, 0))
    bild.setze(x + 3, 9 - hoch, (0, 0, 0))
    for dx in (0, 4):
        bild.rechteck(x + dx, 5 - hoch, 1, 1, GELB)
        bild.setze(x + dx, 12 - hoch, (160, 20, 20))
    if laut:
        for s in (-1, 1):
            for k in range(2):
                bild.setze(x + 2 + s * (5 + k + f // 3 % 2), 5 - k - hoch, GELB)
                bild.setze(x + 2 + s * (5 + k + f // 3 % 2), 9 - hoch, GELB)


def extra(bild, f, leer):
    laut = KLINGELT <= f < STELLT
    w = (1 if f // 2 % 2 else -1) if laut else 0
    # der Wecker
    u = f - STELLT
    x = 40 + w + (round(u * 1.2) if u > 0 else 0)
    hoch = round(6 - 6 * ((u - 10) / 10) ** 2) if u > 0 else 0
    if u < 26:
        wecker(bild, x, hoch, laut, f)
    if f < WACHT or f >= SCHLAF:
        atmet = f // 14 % 2
        bild.figur(18, 8 - 0, SCHLAEFT[atmet and 0:], FARBEN)
        if atmet:
            bild.rechteck(23, 7, 5, 1, FARBEN["g"])
        u = (f if f < WACHT else f - SCHLAF) % 44
        if not laut:
            t = u // 4
            zx, zy = 30 + t // 2, 6 - t // 2
            for dx, dy in ((0, 0), (1, 0), (2, 0), (3, 0), (2, 1), (1, 2), (0, 3), (1, 3), (2, 3), (3, 3)):
                bild.setze(zx + dx, zy + dy - 2, (120, 160, 255))
    else:
        naeher = round(zwischen(f, WACHT + 16, STELLT - 8, 0, 8))
        bild.figur(19 + naeher, 6, SAUER if f < STELLT + 14 else WACH, FARBEN)


bilder = szene("kammer", [], [eff("ausruf", WACHT + 2, 16, 27, 1), eff("stern", STELLT + 28, 16, 58, 6)], ende=250, hinten=hinten, extra=extra)

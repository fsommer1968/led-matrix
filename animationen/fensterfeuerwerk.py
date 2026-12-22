"""Im großen dunklen Haus hat niemand eine Rakete, da schalten alle Nachbarn ihre Lichter an und aus. Ein Licht steigt von Fenster zu Fenster nach oben und platzt als bunte Blume über die ganze Hauswand, und zum Schluss leuchtet ein Herz."""
import math

from basis import mischen
from szene import eff, szene
from _stell import stell

NAME = "fensterfeuerwerk"
TITEL = "Das Fensterfeuerwerk"
MODELL = "Opus 5.6"

HIMMEL, MAUER, DUNKEL, SCHNEE, SCHATTEN, WARM = (12, 18, 76), (92, 48, 62), (24, 16, 40), (232, 238, 255), (140, 158, 215), (255, 190, 80)
HX, SP, ZE = 18, 15, 6                                  # linke Kante, Spalten, Zeilen der Fenster
ROT, GELB, BLAU, GRUEN, ROSA = (255, 50, 70), (255, 220, 60), (70, 160, 255), (70, 230, 120), (255, 110, 230)
ABEND = [(2, 1), (6, 3), (9, 0), (12, 4), (4, 4), (13, 1), (7, 5)]   # hier brennt anfangs Licht
AUS, START, HERZ, FREUT, ENDE = 26, 62, 166, 178, 232
# (Start, Spalte, Zeile, Farbe innen, Farbe außen)
BLUMEN = [(START, 7, 2, GELB, ROT), (START + 34, 3, 2, ROSA, BLAU), (START + 48, 11, 2, GELB, GRUEN), (START + 72, 7, 2, ROT, GELB)]
HERZFORM = [".xx...xx.", "xxxx.xxxx", "xxxxxxxxx", ".xxxxxxx.", "...xxx...", "....x...."]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(HX - 1, 1, SP * 3 + 1, 13, MAUER)
        b.rechteck(HX - 2, 0, SP * 3 + 3, 1, SCHNEE)
        for z in range(ZE):
            for s in range(SP):
                fenster(b, s, z, DUNKEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)


def fenster(b, s, z, farbe):
    if 0 <= s < SP and 0 <= z < ZE:
        b.rechteck(HX + 3 * s, 2 + 2 * z, 2, 1, farbe)


def leuchten(bild, f):
    if f < AUS + 14:                                    # ein ganz gewöhnlicher Abend
        for n, (s, z) in enumerate(ABEND):
            if f < AUS + 2 * n:
                fenster(bild, s, z, WARM)
    for t, s, z, innen, aussen in BLUMEN:
        u = f - t
        if 0 <= u < 12:                                 # das Licht steigt von Stockwerk zu Stockwerk
            h = 5 - (5 - z) * u // 11
            fenster(bild, s, h, (255, 255, 255))
            if h < 5:
                fenster(bild, s, h + 1, (255, 160, 50))
        elif 12 <= u < 34:
            r = (u - 12) * 0.42
            for zz in range(ZE):
                for ss in range(SP):
                    d = math.hypot((ss - s) * 0.95, zz - z)
                    if d <= r and d < 4.6:
                        rand = r - d
                        if rand < 1.2:
                            fenster(bild, ss, zz, (255, 255, 255) if u < 18 else aussen)
                        elif u < 27:
                            fenster(bild, ss, zz, innen if round(d) % 2 == 0 else aussen)
                        elif (ss + zz + u // 2) % 3 == 0:
                            fenster(bild, ss, zz, mischen(DUNKEL, aussen, 0.6))
    if f >= HERZ:                                       # und alle zusammen: ein Herz
        for zz, r in enumerate(HERZFORM):
            for ss, c in enumerate(r):
                if c == "x" and f >= HERZ + abs(ss - 4) + zz:
                    fenster(bild, ss + 3, zz, ROT if (f // 12) % 2 else (255, 90, 120))


def zuschauer(bild, f):
    for n, (name, x) in enumerate((("kind_rot", 4), ("kind_gelb", 11))):
        y, h = 13, "steht"
        platzt = any(12 <= f - b[0] < 26 for b in BLUMEN)
        if platzt or f >= FREUT:
            h = "jubelt"
            y -= (f // 5 + n) % 2
        stell(bild, name, x, y, h, 0, n == 1 and AUS + 8 <= f < START - 12)


def extra(bild, f, leer):
    leuchten(bild, f)
    zuschauer(bild, f)


bilder = szene("kammer", [], [eff("frage", AUS + 8, 18, 8, 0), eff("herz", FREUT, 30, 8, 3)], ende=ENDE, hinten=hinten, extra=extra)

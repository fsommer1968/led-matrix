"""Der Frosch im Glas klettert die Leiter hinauf, auf der ersten Sprosse regnet es draußen, auf der zweiten schneit es, auf der dritten scheint die Sonne. Um Mitternacht springt er auf die alleroberste, da platzt draußen das Feuerwerk."""
import math

from szene import eff, szene
from _buehne import huepft, scheibe, weich
from _figurinen import bogen
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import zu
from _strahlen import strahlen

NAME = "wetterfrosch"
TITEL = "Der Wetterfrosch"
MODELL = "Opus 5.6"

WAND, RAHMEN, BRETT = (66, 38, 100), (226, 160, 86), (150, 84, 44)
GLAS, GLAS_I, WASSER, LEITER = (190, 215, 250), (40, 44, 116), (60, 150, 230), (236, 170, 90)
FROSCH = [".gg.gg.", "gwkgkwg", "ggggggg", "grrrrrg", ".ghhhg.", "gg...gg"]
FROSCH_S = [".gg.gg.", "gwkgkwg", "ggggggg", "gmmmmmg", ".gmmmg.", "gg...gg"]
FF = {"g": (70, 210, 80), "w": (255, 255, 255), "k": (16, 20, 40), "r": (200, 50, 80), "h": (190, 245, 130), "m": (200, 50, 80)}
FX = 11                                                 # Mitte der Leiter
STUFE = (13, 11, 9, 7, 5)                               # Füße des Froschs
SPRUNG = (28, 74, 118, 166)                             # in diesen Bildern hüpft er eine Sprosse höher
ENDE = 252
HIMMEL = ((60, 70, 120), (56, 76, 126), (30, 44, 116), (90, 185, 250), (10, 14, 62))
BODEN = ((80, 130, 90), (60, 120, 90), (232, 238, 255), (80, 205, 90), (232, 238, 255))


def stufe(f):
    return sum(f >= t + 6 for t in SPRUNG)


def hinten(bild, f, leer):
    for b, n in ((leer, 0), (bild, stufe(f))):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 2, BRETT)
        b.rechteck(23, 0, 41, 14, RAHMEN)
        b.rechteck(24, 1, 39, 12, HIMMEL[n])
        b.rechteck(24, 11, 39, 2, BODEN[n])


def wetter(bild, f, n):
    """Was draußen vor dem Fenster los ist."""
    if n in (0, 1):                                     # graue Wolken
        for x, b in ((28, 11), (46, 13)):
            bild.rechteck(x, 1, b, 2, (150, 158, 190))
            bild.rechteck(x + 2, 3, b - 4, 1, (150, 158, 190))
    if n == 1:
        for k in range(9):                              # schräge Regentropfen
            y = (f * 0.8 + k * 3.7) % 7.5
            bild.rechteck(26 + k * 4 - round(y * 0.3), 3 + round(y), 1, 2, (120, 190, 255))
    elif n == 2:
        for k in range(8):
            y = (f * 0.25 + k * 2.9) % 10
            bild.setze(26 + k * 5 + round(1.4 * math.sin(f * 0.08 + k)), 1 + y, (245, 248, 255))
    elif n == 3:
        scheibe(bild, 55, 5, 3, (255, 226, 70))
        for x, c in ((29, (255, 90, 120)), (47, (255, 255, 255)), (59, (255, 130, 220))):
            bild.setze(x, 11, (30, 140, 60))
            bild.rechteck(x - 1, 9, 3, 1, c)
            bild.rechteck(x, 8, 1, 3, c)
            bild.setze(x, 9, (255, 220, 60))
    elif n == 4:
        t0 = SPRUNG[3] + 6
        for t, x, y, c, r in ((0, 32, 5, 0, 4), (8, 54, 5, 1, 4), (24, 43, 4, 2, 4), (34, 30, 5, 3, 4), (42, 56, 5, 0, 4), (54, 42, 5, 1, 4)):
            strahlen(bild, f, t0 + t, x, y, (((255, 215, 70), (255, 80, 120)), ((120, 235, 255), (255, 215, 70)), ((255, 130, 220), (255, 240, 200)), ((130, 240, 130), (255, 240, 200)))[c], r, HIMMEL[4], 26)


def draussen_maus(bild, f, n):
    """Die Maus vor dem Fenster richtet sich nach dem Wetter."""
    x = 41
    if n == 0:
        maus(bild, x, 12, f)
    elif n == 1:                                        # Regenschirm
        maus(bild, x, 12, f)
        bild.rechteck(x - 4, 6, 9, 1, (240, 50, 70))
        bild.rechteck(x - 2, 5, 5, 1, (240, 50, 70))
        bild.setze(x, 4, (240, 50, 70))
    elif n == 2:                                        # Bommelmütze und Schal
        maus(bild, x, 12, f, schal=(255, 215, 60))
        bild.rechteck(x - 2, 7, 4, 1, (255, 255, 255))
        bild.rechteck(x - 2, 6, 3, 1, (240, 50, 70))
        bild.setze(x - 1, 5, (255, 255, 255))
    elif n == 3:                                        # Sonnenbrille
        maus(bild, x, 12, f)
        bild.rechteck(x - 1, 10, 3, 1, (16, 16, 40))
    else:                                               # tanzt
        maus(bild, x + round(2 * math.sin(f * 0.2)), 12 - huepft(f, 1, 7), f, math.cos(f * 0.2) < 0)


def extra(bild, f, leer):
    n = stufe(f)
    wetter(bild, f, n)
    draussen_maus(bild, f, n)
    # das Glas mit der Leiter
    bild.rechteck(2, 1, 1, 13, GLAS)
    bild.rechteck(20, 1, 1, 13, GLAS)
    bild.rechteck(3, 1, 17, 13, GLAS_I)
    bild.rechteck(3, 12, 17, 2, WASSER)
    bild.rechteck(2, 14, 19, 1, GLAS)
    for x in (FX - 5, FX + 5):
        bild.rechteck(x, 5, 1, 9, LEITER)
    for y in (6, 8, 10, 12):
        bild.rechteck(FX - 5, y, 11, 1, LEITER)
    # der Frosch
    k = sum(f >= t + 12 for t in SPRUNG)
    y, springt = STUFE[k], False
    for i, t in enumerate(SPRUNG):
        if t <= f < t + 12:
            _, y = bogen((f - t) / 12, 0, STUFE[i], 0, STUFE[i + 1], 1.5 if i < 3 else 0.6)
            springt = True
        elif t - 6 <= f < t:                            # holt Schwung
            y = STUFE[i]
    froh = k == 4
    z = list(FROSCH_S if springt or froh and (f // 9) % 2 else FROSCH)
    if zu(f, 49) and not springt:
        z[1] = "ggggggg"
    if springt:
        z[5] = ".g...g."
    mal(bild, FX + 0.5, max(5, y), z, FF)
    if f < SPRUNG[0] and (f // 10) % 2:                 # Blasen im Wasser
        bild.setze(5, 12, GLAS)
        bild.setze(17, 13, GLAS)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 253)

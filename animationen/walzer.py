"""Unter dem Kronleuchter dreht sich ein Paar im Walzertakt. Um Mitternacht gibt es einen Kuss."""
import math

from basis import GELB, GOLD, WEISS
from szene import blume, eff, szene, zwischen

NAME = "walzer"
TITEL = "Walzer um Mitternacht"
MODELL = "Opus 5.5"

KUSS = 168
# Herr und Dame, gedreht: nebeneinander, hintereinander, vertauscht
SEITE = [".bb..yyy..", ".bh..hyy..", ".hh..hh...", ".kkhhrr...", ".kkhhrr...", ".kk..rr...", ".kk.rrrr..", ".kk.rrrrr.", ".k.krrrrrr", ".kkrrrrrrr"]
VORN = ["...yyy....", "...hhh....", "...hhh....", "..hrrrh...", "..hrrrh...", "...rrr....", "..rrrrr...", ".rrrrrrr..", ".rrrrrrrr.", "rrrrrrrrr."]
HINT = ["...bbb....", "...bbb....", "...hhh....", "..kkkkk...", "..kkkkk...", "..hkkkh...", "..rkkkr...", ".rrkkkrr..", ".rrk.krrr.", "rrrk.krrr."]
KUSSB = ["..bbyyy...", "..bhhyy...", "..hhhh....", "..kkrr....", ".kkkrrr...", "..kkrr....", "..kkrrr...", "..kkrrrr..", "..k.krrrr.", "..kkrrrrr."]
F = {"b": (95, 45, 15), "y": (255, 200, 40), "h": (235, 180, 140), "k": (50, 60, 140), "r": (255, 20, 70)}


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(32, 0, 1, 1, GOLD)           # der Kronleuchter
        b.rechteck(26, 2, 13, 1, GOLD)
        b.rechteck(32, 1, 1, 1, GOLD)
        for x in (26, 32, 38):
            b.setze(x, 1, (255, 240, 170))
        for x in (3, 58):                       # Säulen
            b.rechteck(x, 1, 3, 12, (120, 90, 110))
            b.rechteck(x - 1, 0, 5, 1, (170, 135, 150))
            b.rechteck(x - 1, 12, 5, 1, (170, 135, 150))
            b.rechteck(x, 1, 1, 11, (160, 125, 145))
    if f // 8 % 2:
        for x in (29, 35):
            bild.setze(x, 1, (255, 240, 170))


def extra(bild, f, leer):
    if f < KUSS:
        w = f / 26
        x = round(27 + 17 * math.sin(w))
        y = 4 + (1 if math.cos(w) > 0.3 else 0)
        n = f // 7 % 4
        z = (SEITE, VORN, SEITE, HINT)[n]
        bild.figur(x, y - (f // 7 % 3 == 0), z, F, spiegeln=n == 2)
    else:
        x0 = 27 + 17 * math.sin(KUSS / 26)
        x = round(zwischen(f, KUSS, KUSS + 14, x0, 27))
        bild.figur(x, 4, SEITE if f < KUSS + 14 else KUSSB, F)
    for k, (t, x, y, c) in enumerate(((186, 14, 5, (255, 80, 80)), (194, 50, 5, (80, 200, 255)), (206, 15, 8, (255, 210, 60)), (214, 49, 8, (120, 255, 80)), (224, 22, 5, (255, 90, 255)))):
        blume(bild, f, t, x, y, c)


bilder = szene("kammer", [], [eff("note", 10, 30, 12, 3), eff("note", 46, 30, 52, 3), eff("note", 84, 30, 14, 3), eff("note", 120, 30, 50, 3), eff("herz", KUSS + 14, 24, 31, 0), eff("herz", KUSS + 36, 24, 34, 0), eff("herz", KUSS + 56, 22, 29, 0)], ende=250, hinten=hinten, extra=extra)

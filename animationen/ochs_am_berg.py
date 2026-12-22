"""Das Kind steht mit dem Gesicht zur Tanne und zählt, von links schleicht der Hase heran und erstarrt jedes Mal, wenn es sich umdreht. Doch auch der Schneemann rechts ist jedes Mal ein Stück näher und tippt es am Ende als Erster an."""
import math

from szene import eff, gestalt, szene
from _pfad import pfad

NAME = "ochs_am_berg"
TITEL = "Eins, zwei, drei – umgedreht!"
MODELL = "Opus 5.6"

HIMMEL, TANNE, KANTE, SCHATTEN = (8, 14, 56), (0, 88, 42), (232, 238, 255), (130, 145, 200)
KIND = {"w": (255, 255, 255), "r": (235, 20, 30), "h": (225, 180, 150), "k": (10, 8, 20), "b": (0, 90, 235), "j": (225, 170, 40), "n": (90, 60, 150), "m": (170, 20, 30)}
VORN = ["...www...", "..rrrrr..", ".rrrrrrr.", ".wwwwwww.", ".hhhhhhh.", ".hhhhhhh.", ".hhhhhhh.", ".bbbbbbb.", "bbbbbbbbb", "h.bbbbb.h", "..nn.nn.."]
HINTEN = ["...www...", "..rrrrr..", ".rrrrrrr.", ".wwwwwww.", "hjjjjjjjh", "bjjjjjjjb", "bbjjjjjbb", ".bbbbbbb.", "..bbbbb..", "..bbbbb..", "..nn.nn.."]
MANN = {"z": (120, 70, 235), "g": (255, 200, 0), "w": (238, 242, 255), "s": (165, 180, 225), "k": (10, 8, 20), "o": (255, 110, 0)}
SCHNEEMANN = ["..zzzzz..", "..ggggg..", ".zzzzzzz.", "..wwwww..", ".wkwwwkw.", ".wwwowww.", "..wwwww..", ".wwwkwww.", "wwwwwwwww", "wwwwkwwww", "wwwwwwwww", ".sssssss."]
AST = (150, 90, 40)
# wann es zählt (Anfang, Ende); dazwischen dreht es sich um
ZAEHLT = ((8, 48), (76, 112), (140, 172))
TIPP, ENDE = 166, 228
HASE = [(12, 7, 0), (46, 13, 0), (80, 13, 0), (110, 18, 0), (144, 18, 0), (164, 21, 0)]
SCHNEE_WEG = [(14, 56, 0), (46, 52, 0), (80, 52, 0), (110, 48, 0), (142, 48, 0), (160, 44, 0)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        for x, y in ((3, 3), (10, 1), (62, 5)):
            b.setze(x, y, (150, 150, 190))
        for k in range(14):                             # die große Tanne in der Mitte
            halb = (1, 1, 3, 3, 5, 3, 5, 7, 7, 5, 7, 9, 9, 9)[k]
            b.rechteck(32 - halb, k, 2 * halb + 1, 1, TANNE)
        b.rechteck(0, 14, 64, 1, KANTE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)


def zaehlt(f):
    """Wie lange es schon zählt, oder None, wenn es sich umgedreht hat."""
    for a, e in ZAEHLT:
        if a <= f < e:
            return f - a
    return None


def kind(bild, f):
    z = zaehlt(f)
    y = 3
    if f >= ZAEHLT[2][1]:                               # erwischt: es hüpft vor Lachen
        y -= round(2 * abs(math.sin((f - ZAEHLT[2][1]) * 0.25))) if f > ZAEHLT[2][1] + 14 else 1 if f < ZAEHLT[2][1] + 6 else 0
    if z is not None:
        bild.figur(28, y, HINTEN, KIND)
        return
    bild.figur(28, y, VORN, KIND)
    if f >= ZAEHLT[2][1]:                               # schaut zum Schneemann und lacht
        blick = 1
    else:
        u = f - max(e for _, e in ZAEHLT if e <= f) if f >= ZAEHLT[0][1] else 0
        blick = 0 if u < 5 else -1 if u < 14 else 1 if u < 23 else 0
    for x in (30, 34):
        bild.rechteck(x + blick, y + 4, 1, 2, KIND["k"])
    if f >= ZAEHLT[2][1]:
        bild.rechteck(31, y + 6, 3, 1, KIND["m"])
    else:
        bild.setze(32, y + 6, KIND["m"])


def hase(bild, f):
    x = pfad(f, HASE)[0]
    laeuft = any(a <= f < e for (a, _, _), (e, _, _) in list(zip(HASE, HASE[1:]))[::2])
    if laeuft:
        zeilen, farben = gestalt("hase", "satz", (f // 4) % 2)
        y = 13 - 1.6 * abs(math.sin(f * 0.36))
    else:                                               # steht da wie aus Schnee
        zeilen, farben = gestalt("hase", "maennchen" if f < 178 else "steht", 0)
        y = 13
    bild.figur(round(x - len(zeilen[0]) / 2), round(y) - len(zeilen) + 1, zeilen, farben)


def schneemann(bild, f):
    x = round(pfad(f, SCHNEE_WEG)[0]) - 4
    y = 2
    if f > 196:
        y -= round(1.4 * abs(math.sin((f - 196) * 0.25)))
    bild.figur(x, y, SCHNEEMANN, MANN)
    if any(a <= f < e for (a, _, _), (e, _, _) in list(zip(SCHNEE_WEG, SCHNEE_WEG[1:]))[::2]) and (f // 3) % 2:
        bild.rechteck(x + 9, 12, 2, 1, KANTE)           # er rutscht, dass der Schnee stiebt
        bild.setze(x + 11, 11, KANTE)
    jubelt = f > 190
    bild.linie(x + 9, y + 8, x + 11, y + (5 if jubelt else 9), AST)
    if TIPP - 6 <= f < 190:                             # der Astarm tippt dem Kind auf die Schulter
        bild.linie(x - 1, y + 8, 36 if f % 8 < 5 or f > 176 else 37, y + 8, AST)
    else:
        bild.linie(x - 1, y + 8, x - 2, y + (5 if jubelt else 9), AST)


def extra(bild, f, leer):
    z = zaehlt(f)
    if z is not None and f < TIPP:                      # eins, zwei, drei
        for k in range(3):
            if z >= 4 + k * 9:
                bild.rechteck(17 + k * 4, 1, 2, 2, (255, 210, 0))
    hase(bild, f)
    schneemann(bild, f)
    kind(bild, f)


bilder = szene("kammer", [], [eff("frage", 124, 14, 42, 2), eff("ausruf", 173, 14, 26, 1), eff("frage", 184, 26, 14, 2), eff("herz", 200, 34, 55, 5)],
               ende=ENDE, hinten=hinten, extra=extra)

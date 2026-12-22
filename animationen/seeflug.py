"""Vier Enten sind auf dem kleinen See festgefroren, sie flattern alle zugleich, einmal, zweimal, und beim dritten Mal heben sie ab und nehmen das ganze Eis mit. Darauf fährt der Hase noch immer Schlittschuh, und unten im leeren Loch sitzt verdutzt der Fisch."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _buehne import weich
from _form import mal
from _raffen import gerafft
from _stell import zu

NAME = "seeflug"
TITEL = "Der fliegende See"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCH_D = (54, 104, 200), (236, 243, 255), (158, 180, 232)
EIS, EIS_H, EIS_D, GRUND, GRUND_D = (140, 215, 255), (228, 248, 255), (70, 150, 226), (130, 92, 74), (92, 62, 58)
ENTE = ["..gg....", ".gkgg...", "oogg...b", "..wwbbbb", "..bbbbbb", "...bbbb."]
AUF = [".....f..", "..gg.ff.", ".gkggff.", "oogg.ffb", "..wwbbbb", "..bbbbbb", "...bbbb."]
AB = ENTE[:3] + ["..wwbbbb", "..bffffb", "...bfff.", ".....ff."]
EF = {"g": (30, 160, 90), "k": (12, 20, 30), "o": (255, 170, 40), "w": (255, 255, 255), "b": (196, 134, 84), "f": (255, 226, 180)}
HASE = [".w..w.", ".p..p.", ".wwww.", ".kwwk.", ".rrrr.", ".wwww.", ".w..w.", ".s..s."]
HF = {"w": (246, 246, 255), "p": (255, 150, 180), "k": (20, 15, 40), "r": (240, 50, 80), "s": (255, 210, 80)}
FISCH = ["..oooo..o", ".owooooo.", ".okoooooo", "..oooo..o"]
FF = {"o": (255, 140, 50), "w": (255, 250, 235), "k": (20, 14, 40)}
L, R = 7, 56                                            # Ufer
ENTEN = (12, 21, 43, 52)
RUCK1, RUCK2, HEBT, SCHWEBT, WEG, LEER, ENDE = 48, 74, 100, 140, 160, 196, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 12, HIMMEL)
        b.rechteck(0, 12, 64, 1, SCHNEE)
        b.rechteck(0, 13, 64, 3, SCH_D)
    see(leer, 0)
    if f < HEBT:
        see(bild, ruck(f))
    # die leere Grube
    if f >= HEBT or ruck(f):
        bild.rechteck(L, 12, R - L + 1, 4, GRUND)
        bild.rechteck(L, 15, R - L + 1, 1, GRUND_D)
        bild.rechteck(L, 12, 2, 2, GRUND_D)
        bild.rechteck(R - 1, 12, 2, 2, GRUND_D)
        if f < HEBT:
            see(bild, ruck(f))


def ruck(f):
    """Zeilen, um die das Eis beim ersten und zweiten Versuch hüpft."""
    for t, h in ((RUCK1, 1), (RUCK2, 2)):
        if t + 6 <= f < t + 12:
            return h
    return 0


def see(b, hoch, dx=0, links=L, rechts=R):
    x0, x1 = links + dx, rechts + dx
    b.rechteck(x0, 12 - hoch, x1 - x0 + 1, 1, EIS_H)
    b.rechteck(x0, 13 - hoch, x1 - x0 + 1, 2, EIS)
    b.rechteck(x0 + 2, 15 - hoch, x1 - x0 - 3, 1, EIS_D)


def extra(bild, f, leer):
    fliegt = f >= HEBT
    hoch = ruck(f) if not fliegt else round(4 * weich(f, HEBT, SCHWEBT) - 0.8 * max(0, math.sin((f - HEBT) * 0.3))) if f < WEG else round(4 + 13 * weich(f, WEG, LEER))
    dx = 0 if f < WEG else round(16 * weich(f, WEG, LEER))
    # unten im Loch sitzt der Fisch
    if f >= HEBT + 10:
        bild.rechteck(26, 15, 14, 1, (90, 170, 240))     # ein Rest Wasser
        if hoch > 7 or f >= LEER - 10:
            z = list(FISCH)
            if zu(f, 30, 6):
                z[1], z[2] = ".oooooooo"[:9], ".okoooooo"
            mal(bild, 33, 14, z, FF)
    if fliegt and hoch < 17:
        see(bild, hoch, dx)
        for k in range(4):                              # es tropft herunter
            u = (f + 5 * k) % 14
            y = 16 - hoch + u
            if y < 15:
                bild.setze(L + 6 + 12 * k + dx, y, (90, 170, 240))
    # der Hase fährt unbeirrt Schlittschuh
    if hoch < 17:
        hx = 32 + 3.5 * math.sin(f * 0.13)
        z = list(HASE)
        if math.cos(f * 0.13) > 0:
            z[6], z[7] = ".w..w.", ".s...s"
        else:
            z[6], z[7] = ".w..w.", "s...s."
        if zu(f, 44, 10):
            z[3] = ".wwww."
        if 12 - hoch - 1 > 0:
            mal(bild, hx + dx, 11 - hoch, z, HF)
        # die vier Enten
        for n, x in enumerate(ENTEN):
            flattert = RUCK1 <= f < RUCK1 + 14 or RUCK2 <= f < RUCK2 + 16 or f >= HEBT - 6
            z = list(ENTE)
            if flattert:
                z = list(AUF if (f // 2) % 2 else AB)
            elif zu(f, 40, 5 + 9 * n):
                z[1] = ".gggg..."
            y = 12 - hoch + (1 if z is AB else 0)
            links = n < 2
            wackelt = (f // 3 + n) % 2 if 18 <= f < 40 and not flattert else 0
            mal(bild, x + dx + wackelt, min(13, y), z[:-1] if flattert and len(z) == 7 and (f // 2) % 2 == 0 else z, EF, links=not links)
            bild.rechteck(x + dx - 3, 12 - hoch, 7, 1, EIS_H)    # die Füße stecken im Eis
        if 22 <= f < 40:
            for x in (4, 60):
                ausruf(bild, x, 4)
    if f >= LEER:                                       # ganz klein ziehen sie am Himmel davon
        p = (f - LEER) / (ENDE - LEER)
        x, y = 2 + 40 * p, 6 - 4 * p
        x0, y0 = round(x), round(y)
        bild.rechteck(x0, y0 + 1, 13, 1, EIS_H)
        bild.rechteck(x0 + 1, y0 + 2, 11, 1, EIS_D)
        for k in (0, 3, 9, 12):
            bild.setze(x0 + k, y0, (196, 134, 84))
            bild.setze(x0 + k, y0 - 1 if (f // 3) % 2 else y0 + 1, (255, 226, 180))
        bild.rechteck(x0 + 6 + (f // 8) % 2, y0 - 1, 1, 2, (246, 246, 255))
        if f >= LEER + 10:
            frage(bild, 41, 8)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 232)

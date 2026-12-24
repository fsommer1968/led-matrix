"""Die Maus stößt den riesigen Würfel an, und er zeigt eine Eins, da blinzelt der eine Punkt wie ein Auge. Bei der Zwei schauen sie zwei Augen an, und bei der Drei hat er auch noch einen Mund und lacht. Bei der Sechs hüpfen alle sechs bunten Punkte in den Himmel und platzen als Feuerwerk."""
import math

from szene import szene
from _beiwerk import ausruf
from _figurinen import bogen
from _gestalten import huepft, maus
from _krimskrams import dreh, schneestaub, wegpunkt
from _raffen import gerafft
from _setzkasten import feuerblume, herzchen, nacht

NAME = "wuerfel_schaut"
TITEL = "Der Würfel macht die Augen auf"
MODELL = "Opus 5.6"

STERNE = ((4, 6), (24, 1), (43, 2), (61, 5))
WEISS, KANTE, K = (252, 252, 255), (176, 188, 232), (34, 24, 90)
BUNT = {"1": (255, 60, 80), "2": (255, 180, 30), "3": (40, 190, 90), "4": (50, 130, 255), "5": (220, 80, 240), "6": (255, 120, 40)}
FB = {"w": WEISS, "g": KANTE, "k": K, "r": (230, 50, 90), "z": (255, 140, 170), **BUNT}
WX = 32                                                 # linke Spalte ist WX - 6
WUERFE = (30, 82, 130, 182)                             # dann stößt sie an
ROLL = 16
PLATZT, ENDE = 212, 268
SECHS = (("1", 2, 1), ("2", 2, 5), ("3", 2, 9), ("4", 8, 1), ("5", 8, 5), ("6", 8, 9))
ZIELE = ((4, 4), (12, 3), (21, 3), (42, 3), (51, 3), (59, 4))


def seite(n, f, u, bunt=True):
    """Die Seite mit n Augen, 12 mal 12; u = Bilder, seit sie oben liegt."""
    z = [["w"] * 12 for _ in range(12)]
    for k in range(12):
        z[11][k] = "g"
        z[k][11] = "g"
    for x, y in ((0, 0), (11, 0), (0, 11), (11, 11)):
        z[y][x] = "."
    def tupfer(x, y, b, h, c):
        for dy in range(h):
            for dx in range(b):
                z[y + dy][x + dx] = c
    zu = u > 10 and (u - 10) % 22 in (0, 1, 2, 3)
    if n == 1:                                          # ein großes Auge
        if zu:
            tupfer(3, 6, 6, 1, "k")
        else:
            tupfer(4, 4, 4, 4, "k")
            if u > 8:
                z[5][5] = "w"
    elif n == 2 or n == 3:
        for x in (2, 7):
            if zu or n == 3 and u > 16 and (u // 9) % 2:
                tupfer(x, 4, 3, 1, "k")
            else:
                tupfer(x, 3 if n == 2 else 2, 3, 3, "k")
        if n == 3:
            if u < 8:
                tupfer(5, 7, 2, 3, "r")
            else:                                       # der dritte Punkt ist ein lachender Mund
                tupfer(3, 7, 6, 1, "k")
                tupfer(3, 8, 6, 1, "r")
                tupfer(4, 9, 4, 1, "z")
    elif n == 6 and u < 14:
        for c, x, y in SECHS:
            tupfer(x, y, 2, 2, c if bunt else "k")
    elif n == 6 and u >= 24:                            # ohne Punkte freut er sich trotzdem
        for x in (2, 8):
            tupfer(x, 4, 2, 1, "k")
            z[5][x - 1] = z[5][x + 2] = "k"
        tupfer(4, 8, 4, 1, "r")
    return ["".join(q) for q in z]


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def extra(bild, f, leer):
    werte = (6, 1, 2, 3, 6)
    n = sum(1 for t in WUERFE if f >= t + ROLL // 2)
    letzter = max([t + ROLL for t in WUERFE if f >= t] or [-99])
    u = f - letzter
    if u < 0:                                           # er hopst und kippt dabei um
        p = 1 + u / ROLL
        w = math.pi / 2 * p - (math.pi / 2 if p >= 0.5 else 0)
        z = seite(werte[n], f, 0, n > 0)
        dreh(bild, WX - 0.5, 7.5 - 0.6 * math.sin(math.pi * p), z, FB, w)
    else:
        z = seite(werte[n], f, u if n else 0, n > 0)
        bild.figur(WX - 6, 2, z, FB)
    for t in WUERFE:
        schneestaub(bild, WX, 13, f - t - ROLL, 7)
    # die sechs Punkte fliegen als Raketen davon und platzen
    start = WUERFE[3] + ROLL + 14
    if f >= start:
        for k, ((c, x, y), (zx, zy)) in enumerate(zip(SECHS, ZIELE)):
            t = start + (0, 6, 12, 3, 9, 15)[k]
            if f < t:
                bild.rechteck(WX - 6 + x, 2 + y, 2, 2, BUNT[c])
            elif f < t + 14:
                px, py = bogen((f - t) / 14, WX - 5 + x, 3 + y, zx, zy, 0.6)
                bild.rechteck(round(px), max(0, round(py)), 2, 2, BUNT[c])
                qx, qy = bogen((f - t - 2) / 14, WX - 5 + x, 3 + y, zx, zy, 0.6)
                bild.setze(qx, qy + 1, (255, 226, 110))
            else:
                feuerblume(bild, f - t - 14, zx, zy, BUNT[c], 3 if k in (2, 3) else 4, 40)
    # die Maus stößt ihn an, weicht zurück und staunt
    x = wegpunkt(f, ((8, 8), (WUERFE[0], 21), (WUERFE[0] + 14, 16), (WUERFE[1] - 10, 16), (WUERFE[1], 21), (WUERFE[1] + 14, 16), (WUERFE[2] - 10, 16), (WUERFE[2], 21),
                     (WUERFE[2] + 14, 16), (WUERFE[3] - 10, 16), (WUERFE[3], 21), (WUERFE[3] + 14, 14)))
    froh = f >= start + 20 or WUERFE[2] + ROLL + 14 <= f < WUERFE[3] - 12
    hop = 2 if WUERFE[0] + ROLL + 12 <= f < WUERFE[0] + ROLL + 18 else huepft(f, 2 if f < start else 1, 9) if froh else 0
    maus(bild, x, 13 - hop, f, schal=(255, 90, 150))
    if WUERFE[0] + ROLL + 10 <= f < WUERFE[0] + ROLL + 28:
        ausruf(bild, 16, 2)
    if WUERFE[2] + ROLL + 16 <= f < WUERFE[3] - 8:
        herzchen(bild, 21, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

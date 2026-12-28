"""Vier Pinguine mit bunten Partyhüten stehen in der Silvesternacht um das Eisloch und zählen herunter: drei, zwei, eins. Um Mitternacht schießt ein Fisch wie eine Rakete aus dem Wasser, und oben am Himmel öffnen sich lauter bunte Fische zu einem Feuerwerk, bevor sie alle wieder ins Eisloch plumpsen."""
import math

from szene import szene
from _brotdose import ziffer
from _gestalten import huepft
from _krimskrams import wegpunkt
from _neubau import WEISS
from _setzkasten import pingu

NAME = "pinguin_silvester"
TITEL = "Das Fischfeuerwerk"
MODELL = "Opus 5.6"

HIMMEL, EIS, EIS_D, WASSER, WASSER_H = (20, 30, 100), (206, 232, 255), (140, 180, 236), (30, 96, 200), (120, 200, 255)
FISCH = ["o..ooo.", "oooookw", "ooooooo", "o..ooo."]
FARBEN = ((255, 80, 90), (255, 214, 60), (90, 220, 130), (255, 140, 220), (255, 150, 50), (110, 210, 255))
HUETE = ((255, 80, 90), (255, 214, 60), (90, 220, 130), (255, 130, 220))
STEHEN = (4, 12, 51, 59)
DREI, ZWEI, EINS, NULL = 16, 38, 60, 82
AUF, WIEDER, RUNDE, ENDE = 12, 40, 56, 206
CX = 32


def fisch(b, x, y, farbe, links=False, f=0):
    x, y = round(x), round(y)
    for r, z in enumerate(FISCH):
        for q, c in enumerate(z):
            if c == "." or q == 0 and (f // 3) % 2 and r == 0:
                continue
            b.setze(x + (3 - q if links else q - 3), y - 1 + r, {"o": farbe, "k": (20, 14, 40), "w": tuple(min(255, v + 60) for v in farbe)}[c])


def spritzer(b, u):
    if 0 <= u < 12:
        for k in range(6):
            s = -1 if k % 2 else 1
            y = 12 - 5 * math.sin(math.pi * u / 12) * (0.5 + k / 10)
            b.setze(CX + s * (2 + k * 0.8 + u * 0.4), y, WASSER_H)
            b.setze(CX + s * (1 + k * 0.6 + u * 0.3), y + 1, WEISS)


def hintergrund(b):
    b.rechteck(0, 0, 64, 13, HIMMEL)
    b.rechteck(0, 13, 64, 1, WEISS)
    b.rechteck(0, 14, 64, 1, EIS)
    b.rechteck(0, 15, 64, 1, EIS_D)
    b.rechteck(CX - 7, 13, 15, 1, EIS_D)                # das Eisloch
    b.rechteck(CX - 8, 14, 17, 2, WASSER)


def extra(bild, f, leer):
    hintergrund(bild)
    hintergrund(leer)
    for t, z in ((DREI, "3"), (ZWEI, "2"), (EINS, "1")):
        if t <= f < t + 20:
            ziffer(bild, z, CX, 8 - (1 if f - t < 3 else 0), (255, 226, 70))
    for x in (CX - 5, CX + 2):                          # Wellen im Loch
        bild.rechteck(x + (f // 7) % 3, 14, 3, 1, WASSER_H)
    if f < NULL:                                        # es blubbert schon
        for k in range(2):
            v = (f + 10 * k) % 20
            if v < 9:
                bild.setze(CX - 3 + 5 * k + v % 2, 13 - v // 3, WASSER_H)
    else:
        for n in range(2):
            u = f - NULL - n * RUNDE
            if 0 <= u < AUF:                            # der erste steigt wie eine Rakete
                y = 12 - 7 * u / AUF
                fisch(bild, CX, y, FARBEN[4 if n == 0 else 1], False, f)
                for k in range(3):
                    if y + 3 + 2 * k < 13:
                        bild.rechteck(CX + (k + f // 2) % 3 - 1, round(y + 3 + 2 * k), 1, 1, WASSER_H)
            spritzer(bild, u)
            if AUF <= u < RUNDE:
                r = min(1, 0.4 + (u - AUF) / 10)
                faellt = max(0, (u - WIEDER) / (RUNDE - WIEDER))
                for k in range(6):
                    w = math.pi * k / 3
                    x, y = CX + 11 * r * math.cos(w), 5.5 + 4.2 * r * math.sin(w)
                    if faellt:                          # und alle plumpsen zurück ins Loch
                        x, y = x + (CX - x) * min(1, 1.3 * faellt), y + (14 - y) * faellt ** 1.5
                    if y < 13:
                        fisch(bild, x, y, FARBEN[(k + n) % 6], math.cos(w) < -0.1, f + 2 * k)
                    if not faellt and u > AUF + 6 and (f // 4 + k) % 2:
                        v = w + math.pi / 6
                        bild.setze(CX + 4 * math.cos(v), 5.5 + 2 * math.sin(v), FARBEN[(k + 3) % 6])
            spritzer(bild, u - RUNDE + 4)
    # Pinguine mit Hütchen
    for k, x in enumerate(STEHEN):
        froh = f >= NULL + AUF
        hop = huepft(f + 5 * k, 2, 8) if froh else 0
        y = 13 - hop
        pingu(bild, x, y, f, links=x > CX, froh=froh, versatz=11 * k, staunt=NULL <= f < NULL + AUF)
        for r, (a, n) in enumerate(((0, 1), (-1, 3), (-1, 3))):
            bild.rechteck(x + a - (1 if x < CX else 0), y - 10 + r, n, 1, WEISS if r == 0 else HUETE[k])


bilder = szene("kammer", [], [], ende=ENDE, extra=extra)

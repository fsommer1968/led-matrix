"""Drei Bienen bauen im dunklen Winterwald aus gelbem Wachs eine dicke Kerze, eine Schicht nach der anderen, doch als sie fertig ist, haben sie kein Licht dafür. Da kommt ein Glühwürmchen geflogen, setzt sich oben auf den Docht und leuchtet wie eine Flamme, und die Bienen kuscheln sich im warmen Schein zusammen und schlafen ein."""
import math

from szene import szene
from _beiwerk import frage
from _buehne import NACHT, draussen, scheibe, weich
from _flohmarkt import tanne
from _klimperkasten import biene
from _raffen import gerafft
from _stell import mischen

NAME = "bienenkerze"
TITEL = "Die Kerze der Bienen"
MODELL = "Opus 5.6"

CX = 32
WACHS, WACHS_H, WACHS_D = (255, 196, 70), (255, 230, 140), (214, 140, 40)
SCHICHT, FERTIG, RATLOS, KOMMT, SITZT, SCHLAF, ENDE = 13, 112, 120, 134, 164, 196, 254


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    schein = weich(f, SITZT, SITZT + 14)
    if schein > 0:                                      # der warme Schein in drei Ringen
        for r, p in ((12.6, 0.16), (8.6, 0.3)):
            for y in range(14):
                for x in range(CX - 15, CX + 16):
                    if math.hypot(x - CX, (y - 4) * 1.1) <= r * schein:
                        bild.setze(x, y, mischen(NACHT, (255, 150, 60), p))
        breit = round(16 * schein)
        bild.rechteck(CX - breit, 14, 2 * breit + 1, 1, (255, 232, 200))
    for x in (5, 58):
        for b in (bild, leer):
            tanne(b, x, 13)


def extra(bild, f, leer):
    # die Kerze wächst Schicht um Schicht
    n = min(8, f // SCHICHT)
    for k in range(n):
        y = 13 - k
        bild.rechteck(CX - 3, y, 7, 1, WACHS if k % 2 else WACHS_H)
        bild.setze(CX + 3, y, WACHS_D)
    if n == 8:
        bild.rechteck(CX, 4, 1, 2, (120, 70, 70))
    # die drei Bienen fliegen im Kreis und bringen Wachs
    plaetze = ((13, 10), (21, 6), (50, 10))
    schlaf = ((CX - 16, 13), (CX - 9, 13), (CX + 9, 13))
    for k in range(3):
        if f < FERTIG:
            w = 2 * math.pi * (f / 78 + k / 3)
            x, y = CX + 17 * math.cos(w), 8.6 + 3.6 * math.sin(w)
            links = math.sin(w) > 0
            px, py, u = *plaetze[k], weich(f, FERTIG - 16, FERTIG)
            x, y = x + (px - x) * u, y + (py - y) * u
            if u > 0.5:
                links = k == 2
        else:
            u = weich(f, SCHLAF - 14 + 4 * k, SCHLAF + 4 * k)
            x, y = plaetze[k]
            y += round(math.sin(f * 0.16 + 2 * k)) * (1 - u)
            x, y = x + (schlaf[k][0] - x) * u, y + (schlaf[k][1] - y) * u
            links = k == 2
        schlaeft = f >= SCHLAF + 4 * k
        if f < FERTIG - 14 and (f + 26 * k) % 78 < 40:
            bild.rechteck(round(x) + (-2 if links else 1), round(y) + 1, 2, 1, WACHS_H)
        biene(bild, x, y, f, links=links, schlaeft=schlaeft, versatz=k)
    if RATLOS <= f < KOMMT + 8:
        frage(bild, CX + 6, 0) if f < KOMMT else None
    # das Glühwürmchen
    if f >= KOMMT:
        u = weich(f, KOMMT, SITZT)
        x = 68 + (CX - 68) * u
        y = 5 + 2 * math.sin(6.3 * u) - 2.4 * u
        hell = (255, 246, 170)
        if f < SITZT:
            scheibe(bild, x, y, 1.2, (255, 220, 80))
            bild.setze(x, y, hell)
            bild.setze(x - 2, y, (150, 90, 70))
            bild.setze(x + (1 if f % 4 < 2 else 0), y - 2, (200, 235, 255))
        else:                                           # es sitzt auf dem Docht und leuchtet wie eine Flamme
            g = (f // 6) % 2
            bild.rechteck(CX - 1, 1, 3, 3, (255, 170, 50))
            bild.rechteck(CX, 0 + g, 1, 3 - g, hell)
            bild.rechteck(CX, 2, 1, 2, hell)
            bild.setze(CX - 1, 2, (24, 14, 34) if f % 50 > 4 else (255, 170, 50))
            bild.setze(CX + 1, 2, (24, 14, 34) if f % 50 > 4 else (255, 170, 50))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)

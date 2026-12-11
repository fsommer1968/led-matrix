"""Aus dem Wetterhäuschen kommt bei Schnee der Mann, bei Sonne die Frau. Heute treten beide zugleich heraus – da wird ein Regenbogen draus."""
import math

from basis import GELB, ROT, WEISS
from szene import eff, gestalt, szene, zwischen

NAME = "wetterhaeuschen"
TITEL = "Das Wetterhäuschen"
MODELL = "Opus 5.5"

BOGEN = [(255, 0, 0), (255, 220, 0), (0, 200, 60), (0, 120, 255)]
SONNE, BEIDE = 92, 164


def hinten(bild, f, leer):
    if f >= BEIDE + 14:                         # der Regenbogen
        bis = zwischen(f, BEIDE + 14, BEIDE + 50, math.pi, 0)
        for n, farbe in enumerate(BOGEN):
            r = 31 - n
            for k in range(160):
                w = math.pi * k / 160
                if w >= bis:
                    bild.setze(32 + r * math.cos(w), 15 - r * 0.5 * math.sin(w), farbe)
    if SONNE <= f:
        hoch = round(zwischen(f, SONNE, SONNE + 20, -5, 3))
        bild.kreis(8, hoch, 3, (255, 210, 0))
    if f < SONNE - 6 or BEIDE <= f < BEIDE + 50:             # es schneit
        for k in range(3):
            x = (k * 23) % 18 + (46 if f >= BEIDE or k % 2 else 0)
            y = (k * 5 + f // 5) % 13
            bild.setze(x, y, WEISS)


def extra(bild, f, leer):
    for b in (bild, leer):                      # das Häuschen
        for k in range(6):
            b.rechteck(31 - 2 * k - 1, k, 4 * k + 3, 1, (150, 70, 20) if k else (200, 110, 40))
        b.rechteck(21, 6, 23, 8, (170, 90, 30))
        for x in (23, 35):
            b.rechteck(x, 7, 7, 7, (25, 10, 8))
        b.rechteck(32, 6, 1, 8, (210, 130, 60))
        b.rechteck(31, 2, 3, 3, ROT)
        b.rechteck(32, 2, 1, 3, WEISS)
    mann = zwischen(f, 12, 30, 0, 1) - zwischen(f, SONNE - 14, SONNE, 0, 1) + zwischen(f, BEIDE - 8, BEIDE + 10, 0, 1)
    frau = zwischen(f, SONNE + 4, SONNE + 22, 0, 1)
    z, farben = gestalt("mama")
    x = round(36 + 10 * frau)
    if frau > 0.05:
        bild.rechteck(39, 13, max(0, x - 37), 1, (120, 62, 22))
        bild.figur(x, 4, z, farben)
    z, farben = gestalt("opa")
    x = round(25 - 11 * mann)
    if mann > 0.05:
        bild.rechteck(x + 1, 13, max(0, 26 - x), 1, (120, 62, 22))
        bild.figur(x, 4, z[1:], farben)
        for dy, (a, w) in enumerate(((x - 1, 5), (x - 3, 9))):  # Schirm
            bild.rechteck(a, 2 + dy, w, 1, (0, 130, 255))


bilder = szene("kammer", [], [eff("ausruf", BEIDE + 8, 16, 18, 0), eff("herz", BEIDE + 52, 22, 40, 0)], ende=236, hinten=hinten, extra=extra)

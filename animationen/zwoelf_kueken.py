"""Zwölf Eier liegen in einer Reihe im Stroh, und bei jedem Glockenschlag springt eines auf, und ein Küken schaut heraus. Doch nach dem zwölften Schlag rührt sich das letzte nicht, alle schauen gespannt hinüber, da macht es endlich knack, heraus kommt ein Küken mit einem Partyhütchen, und das Feuerwerk beginnt."""
import math

from szene import szene
from _beiwerk import frage
from _buehne import NACHT, draussen
from _form import mal
from _raffen import gerafft
from _strahlen import strahlen

NAME = "zwoelf_kueken"
TITEL = "Zwölf Küken um Mitternacht"
MODELL = "Opus 5.6"

ERSTES, TAKT, ENDE = 14, 10, 254
ZWOELF = ERSTES + 11 * TAKT
RUEHRT, KNACK, FEST = ZWOELF + 26, ZWOELF + 44, ZWOELF + 56
SCHALEN = ((255, 240, 225), (255, 190, 200), (190, 220, 255), (200, 245, 200))
TUPFEN = ((230, 190, 160), (240, 110, 140), (100, 150, 240), (90, 200, 110))
KUEKEN = [".yy.", "ykyo", "yyyy", "yyyy"]
KF = {"y": (255, 226, 60), "k": (30, 16, 30), "o": (255, 130, 40)}
GLOCKE = ["..g..", ".ghg.", ".ghg.", "ggggg", "..d.."]
GF = {"g": (255, 200, 50), "h": (255, 246, 190), "d": (220, 130, 40)}


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)


def stroh(b):
    for x in range(64):
        b.setze(x, 13, (255, 214, 110) if x % 12 < 8 else (214, 150, 60))


def extra(bild, f, leer):
    # die kleine Glocke schlägt zwölfmal
    n = (f - ERSTES) // TAKT if f >= ERSTES else -1
    u = (f - ERSTES) % TAKT if f >= ERSTES else 99
    s = 0
    if 0 <= n < 12:
        s = (-1, -1, -1, 1, 1, 1, 0, 0, 0, 0)[u]
        if u < 7:
            for k in (-1, 1):
                bild.setze(32 + k * (5 + u // 2), 2, (255, 236, 150))
                bild.setze(32 + k * (4 + u // 2), 0, (255, 236, 150))
    bild.rechteck(26, 0, 13, 1, (150, 96, 80))
    mal(bild, 32.5 + s, 5, GLOCKE, GF)
    # um Mitternacht endlich das Feuerwerk
    if f >= FEST:
        for t, x, y, c in ((0, 9, 3, ((255, 250, 210), (255, 120, 60))), (8, 42, 3, ((225, 245, 255), (90, 170, 255))), (16, 21, 3, ((255, 235, 245), (255, 90, 170))),
                           (28, 50, 3, ((230, 255, 225), (100, 230, 110))), (36, 9, 3, ((255, 235, 240), (255, 70, 90))), (44, 42, 3, ((255, 250, 210), (255, 120, 60)))):
            strahlen(bild, f, FEST + t, x, y, c, r=3, grund=NACHT, dauer=26)
    stroh(bild)
    for k in range(12):
        x = 4 + 5 * k
        c, t = SCHALEN[k % 4], TUPFEN[k % 4]
        auf = ERSTES + k * TAKT if k < 11 else KNACK
        v = f - auf
        if v < 0:                                       # noch ein ganzes Ei
            wackelt = 0
            if v >= -3 or k == 11 and RUEHRT <= f < KNACK and (f // 6) % 2:
                wackelt = 1 if f % 4 < 2 else -1
            mal(bild, x + wackelt, 13, [".cc.", "cccc", "cccc", "tttt", ".cc."], {"c": c, "t": t})
            if k == 11 and f >= RUEHRT + 8:             # der erste Riss
                bild.setze(x + wackelt - 1, 10, (90, 60, 90))
                bild.setze(x + wackelt, 11, (90, 60, 90))
            continue
        h = min(1, v / 5)
        z = list(KUEKEN)
        jubelt = f >= FEST + 2
        if (f + 7 * k) % 50 < 3 or jubelt and ((f + 3 * k) // 8) % 2:
            z[1] = "yyyo"
        hebt = max(0, round(1.4 * math.sin((f - FEST) * 0.3 - k * 0.55))) if jubelt else 0
        y = 12 - round(2 * h) - hebt
        gespannt = ZWOELF + 6 <= f < KNACK and k < 11 and (f // 7 + k) % 4 == 0
        y -= 1 if gespannt else 0
        mal(bild, x, y, z, KF)
        bild.rechteck(x - 2, y, 4, 12 - y, KF["y"])     # der Hals reckt sich aus der Schale
        if k == 11:                                     # das letzte trägt schon sein Hütchen
            oben = y - 4
            bild.rechteck(x - 2, oben, 4, 1, (255, 80, 170))
            bild.rechteck(x - 1, oben - 1, 2, 1, (255, 255, 255))
            bild.setze(x, oben - 2, (255, 80, 170))
        # die untere Hälfte der Schale mit Zacken
        bild.rechteck(x - 2, 12, 4, 2, c)
        bild.setze(x - 2, 11, c)
        bild.setze(x + 1, 11, c)
        if v < 9:                                       # der Deckel fliegt davon
            q = v / 9
            bild.rechteck(round(x - 1 + 1.5 * q), round(8 - 5 * q + 3 * q * q), 2, 1, c)
    if ZWOELF + 8 <= f < KNACK - 4:
        frage(bild, 58, 1)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 176)

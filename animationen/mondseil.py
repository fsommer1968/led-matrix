"""Zwei Sterne schwingen eine lange Luftschlange als Springseil, und der dicke Mond hüpft darüber, schneller und schneller. Da verheddert er sich darin, plumpst vom Himmel und bleibt lachend auf dem Hausdach sitzen."""
import math

from szene import eff, szene
from _buehne import weich
from _form import oval, strich
from _stell import zu

NAME = "mondseil"
TITEL = "Der Mond hüpft Seil"
MODELL = "Opus 5.6"

NACHT, SCHNEE, DACH, WAND, LICHT = (10, 14, 62), (236, 242, 255), (170, 50, 60), (150, 100, 70), (255, 220, 100)
MOND, MOND_D, BACKE, DUNKEL = (255, 232, 130), (232, 190, 80), (255, 170, 120), (70, 40, 60)
STERN = ["...x...", "...x...", "xxxxxxx", ".xkxkx.", "..xxx..", ".xx.xx.", ".x...x."]
SF = {"x": (255, 214, 60), "k": (60, 30, 50)}
SX, MX, MY = (7, 56), 31.5, 7.5                         # die beiden Sterne, der Mond
LOS, WIRR, FALL, AUF, ENDE = 18, 158, 172, 190, 254
TIEFE = 14                                              # so weit fährt die Kamera nach unten


def _drehung():
    """Winkel des Seils je Bild; es wird immer schneller. 0 = ganz unten."""
    w, liste = math.pi, []
    for f in range(WIRR + 1):
        if f > LOS:
            w += 2 * math.pi / (30 - 16 * weich(f, LOS, WIRR - 10))
        liste.append(w)
    return liste


WINKEL = _drehung()


def kamera(f):
    return round(TIEFE * weich(f, FALL + 2, AUF))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, NACHT)
    cam = kamera(f)
    for x, y in ((18, 2), (44, 1), (22, 12), (47, 11), (4, 15), (60, 18), (12, 21), (50, 22)):
        bild.setze(x, y - cam, (150, 160, 220))
        leer.setze(x, y, (150, 160, 220))
    for hx, breit, oben in ((8, 13, 26), (32, 25, 25), (57, 13, 27)):  # die Dächer unten
        y = oben - cam
        for k in range(4):
            bild.rechteck(hx - breit // 2 + 3 - k, y + k, breit - 6 + 2 * k, 1, SCHNEE if k < 2 else DACH)
        bild.rechteck(hx - breit // 2 + 1, y + 4, breit - 2, 4, WAND)
        for k in (-3, 2):
            bild.rechteck(hx + k, y + 4, 2, 2, LICHT)


def mond(bild, x, y, f, froh, schwindlig=False, platt=0.0):
    oval(bild, x, y, 5 + platt, 5 - platt, MOND)
    for dx, dy in ((-3, -3), (3, 3), (4, 0)):
        bild.setze(x + dx, y + dy, MOND_D)
    for s in (-1, 1):
        ex = round(x + 0.5 + 2.2 * s) - (1 if s < 0 else 0)
        ey = round(y) - 1
        if schwindlig:
            bild.setze(ex, ey, DUNKEL)
            bild.setze(ex + 1, ey + 1, DUNKEL)
            bild.setze(ex + 1, ey, (255, 255, 255))
            bild.setze(ex, ey + 1, (255, 255, 255))
        elif froh:
            bild.rechteck(ex, ey, 2, 1, DUNKEL)
        elif zu(f, 60):
            bild.rechteck(ex, ey + 1, 2, 1, DUNKEL)
        else:
            bild.rechteck(ex, ey, 1, 2, DUNKEL)
        bild.setze(ex + s, ey + 2, BACKE)
    if froh:
        bild.rechteck(round(x) - 1, round(y) + 1, 3, 2, (200, 60, 80))
        bild.setze(round(x) - 2, round(y) + 1, DUNKEL)
        bild.setze(round(x) + 2, round(y) + 1, DUNKEL)
    else:
        bild.rechteck(round(x) - 1, round(y) + 2, 3, 1, (200, 80, 90))


def stern(bild, n, y, f):
    z = [r.replace("k", "x") for r in STERN] if zu(f, 55, 10 + 21 * n) else STERN
    bild.figur(SX[n] - 3, round(y) - 3, z, SF)


def seil(bild, w, cam=0):
    """Die Luftschlange zwischen den Sternen, w = Drehwinkel."""
    for x in range(SX[0] + 3, SX[1] - 2):
        u = (x - SX[0] - 3) / (SX[1] - SX[0] - 6)
        y = 7 + 7.4 * math.cos(w) * math.sin(math.pi * u) ** 0.8 - cam
        y1 = 7 + 7.4 * math.cos(w) * math.sin(math.pi * min(1, u + 1 / 43)) ** 0.8 - cam
        for yy in range(round(min(y, y1)), max(round(min(y, y1)) + 1, round(max(y, y1)))):
            bild.setze(x, yy, ((255, 80, 150), (90, 220, 255), (255, 225, 80))[(x // 3) % 3])


def extra(bild, f, leer):
    cam = kamera(f)
    if f < WIRR:
        w = WINKEL[f]
        c, s = math.cos(w), math.sin(w)
        hoch = max(0, c) ** 1.5 * 2.4 if f > LOS else 0  # springt, wenn das Seil unten durchgeht
        vorn = s < 0                                    # von oben kommt es vorn herunter
        if not vorn:
            seil(bild, w)
        mond(bild, MX, MY - hoch, f, froh=f > LOS + 30)
        if vorn:
            seil(bild, w)
        wippt = -c
    else:
        wippt = 0
    for n in range(2):
        if f < WIRR:
            stern(bild, n, 7 + round(0.8 * wippt), f)
        else:                                           # die Sterne schauen ihm von oben nach
            unten = weich(f, AUF + 4, AUF + 22)
            y = 7 + (kamera(f) - 3) * unten - cam
            stern(bild, n, y if y > 0 else y, f)
    if f < WIRR:
        return
    # verheddert und heruntergefallen
    u = f - WIRR
    if f < FALL:
        x, y, platt = MX + (1 if (f // 2) % 2 else -1), MY, 0
    elif f < AUF:
        p = (f - FALL) / (AUF - FALL)
        x, y, platt = MX, MY + (20 - MY) * p * p - cam, 0
    else:
        v = f - AUF
        federt = 2.5 * abs(math.cos(v * 0.35)) * math.exp(-v / 9)
        platt = 0.8 if v < 3 else 0
        x, y = MX, 20 - cam - (federt if v > 3 else 0) + platt - ((f // 6) % 2 if v > 34 else 0)
    froh = f > AUF + 12
    mond(bild, x, y, f, froh, schwindlig=not froh, platt=platt)
    p = min(1, u / 10)
    xi, yi = round(x), round(y)
    for k, (yy, b) in enumerate(((-3, 4), (4, 3))):     # die Luftschlange ist um ihn gewickelt
        for dx in range(-b - 1, -b - 1 + round((2 * b + 3) * p)):
            bild.setze(xi + dx, yi + yy + (1 if dx > 1 else 0) * (1 if k == 0 else -1), ((255, 80, 150), (90, 220, 255), (255, 120, 60))[(dx // 2 + k) % 3])
    if f >= FALL:                                       # zwei Enden flattern
        for s in (-1, 1):
            w = (f // 6) % 2
            strich(bild, [(xi + 6 * s, yi + 1), (xi + 8 * s, yi + 2 - w), (xi + 11 * s, yi + 1 + w)], (255, 80, 150) if s < 0 else (90, 220, 255))
    if f >= AUF:                                        # Schnee stiebt
        v = f - AUF
        if v < 14:
            for k in range(8):
                s = (k - 3.5) * 0.6
                bild.setze(x + 1.4 * s * v, y + 4 - (3 + k % 3) * 4 * (v / 14) * (1 - v / 14), SCHNEE)


bilder = szene("kammer", [], [eff("ausruf", WIRR, 12, 42, 0), eff("herz", AUF + 26, 24, 19, 3), eff("herz", AUF + 36, 22, 42, 4)], ende=ENDE, hinten=hinten, extra=extra)

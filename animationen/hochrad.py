"""Die Maus fährt auf einem Hochrad durch die Silvesternacht, das große Rad dreht sich immer schneller und sprüht bunte Funken. Um Mitternacht löst es sich, rollt in den Himmel hinauf und platzt dort als riesiges Feuerrad, und die Maus fährt auf dem kleinen Rad weiter."""
import math

from szene import eff, szene
from _buehne import draussen, weich
from _gestalten import maus
from _raffen import gerafft
from _strahlen import strahlen

NAME = "hochrad"
TITEL = "Das Hochrad"
MODELL = "Opus 5.6"

NACHT = (14, 18, 84)
REIFEN, RAHMEN, NABE = (235, 240, 255), (250, 60, 80), (255, 225, 90)
BUNT = ((255, 70, 90), (255, 215, 60), (90, 230, 130), (80, 170, 255), (255, 110, 220), (255, 150, 50))
R = 4
LOS, PLATZT, FEUER, ENDE = 126, 158, 206, 254


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for b in (bild, leer):
        for x, y in ((6, 2), (24, 1), (57, 3)):
            b.setze(x, y, (165, 175, 235))


def rad(bild, cx, cy, r, dreh, bunt):
    """Rad mit sechs Speichen; bunt = wie viele davon schon leuchten."""
    cx, cy = round(cx), round(cy)
    for k in range(6):
        w = dreh + k * math.pi / 3
        c = BUNT[k] if k < bunt else (120, 130, 190)
        for q in range(1, int(r) + 1):
            bild.setze(cx + q * math.cos(w), cy + q * math.sin(w), c)
    for k in range(48):
        w = k * math.pi / 24
        bild.setze(cx + r * math.cos(w), cy + r * math.sin(w), REIFEN)
    bild.rechteck(round(cx), round(cy), 1, 1, NABE)


def kleinrad(bild, x, f):
    """Das kleine Hinterrad, vier Pixel hoch, die Speiche dreht sich."""
    x = round(x)
    bild.rechteck(x - 1, 10, 2, 4, REIFEN)
    bild.rechteck(x - 2, 11, 4, 2, REIFEN)
    bild.rechteck(x - 1, 11, 2, 2, NACHT)
    bild.setze(x - 1 + (f // 3) % 2, 11 + (f // 6) % 2, NABE)


def ort(f):
    """Wo das große Rad auf dem Boden steht: Die Maus fährt herein, zurück und noch einmal los."""
    if f < 52:
        return -10 + 58 * weich(f, 0, 52)
    if f < 92:
        return 48 - 30 * weich(f, 56, 92)
    return 18 + 10 * weich(f, 96, LOS)


def extra(bild, f, leer):
    x = ort(min(f, LOS))
    tempo = 0.09 * f + 0.0022 * f * f                   # Drehwinkel wächst immer schneller
    rueck = 56 <= f < 92
    s = -1 if rueck else 1
    bunt = 0 if f < 30 else min(6, 1 + (f - 30) // 14)
    cy = 13 - R
    # das große Rad
    if f < LOS:
        rad(bild, x, cy, R, tempo * s, bunt)
    elif f < PLATZT:                                    # rollt wie über eine Rampe in den Himmel
        p = (f - LOS) / (PLATZT - LOS)
        rx, ry = x + 20 * p, cy - 2.4 * p + 1.2 * math.sin(math.pi * p)
        rad(bild, rx, ry, R, tempo, 6)
    # Funken sprühen nach hinten
    if bunt and f < PLATZT:
        rx, ry = (x, cy) if f < LOS else (x + 20 * (f - LOS) / (PLATZT - LOS), cy - 1)
        for k in range(bunt + 1):
            u = (f + 3 * k) % 11
            sy = ry + 2 - (k % 4) + (u * u) * 0.05
            if sy < 13.5:
                bild.setze(rx - s * (R + 1 + u * 1.1), sy, BUNT[k % 6])
    # Rahmen, kleines Rad und Maus
    if f < LOS:
        hx = x - s * 6.5
        for q in range(8):                              # Bügel vom Sattel zum Hinterrad
            p = q / 7
            bild.setze(x - s * (1 + 5.5 * p), 5 + 5 * p * p, RAHMEN)
        bild.rechteck(round(x) - 1, 5, 3, 1, RAHMEN)
        kleinrad(bild, hx, f)
        maus(bild, x, 4, f, links=rueck)
    else:                                               # plumps: Sie sitzt nun auf dem kleinen Rad
        p = min(1, (f - LOS) / 9)
        ab = weich(f, FEUER + 6, ENDE - 6)
        hx = x - 6.5 + (14 * math.sin((f - LOS) * 0.045) if f > LOS + 12 else 0) * 0.5
        y = 4 + 5 * p - (2 * math.sin(math.pi * p) if p < 1 else 0)
        wackelt = round(math.sin(f * 0.5)) if f < PLATZT else 0
        kleinrad(bild, hx, f)
        maus(bild, x + (hx - x) * p + wackelt, y, f)
    # das Feuerrad: Es dreht sich am Himmel, wird größer und verglüht
    if PLATZT <= f < FEUER + 14:
        u = f - PLATZT
        cx, cy2 = 48, 7
        aus = weich(f, FEUER, FEUER + 14)
        r = min(8.5, 4.5 + u * 0.35)
        for k in range(6):
            w = tempo * 0.6 + k * math.pi / 3
            for q in range(1, int(r * 2)):
                q2 = q / 2
                if q2 > r or q2 < r * aus:
                    continue
                bx, by = cx + 1.25 * q2 * math.cos(w + q2 * 0.16), cy2 + q2 * math.sin(w + q2 * 0.16) * 0.8
                if by < 13:
                    bild.setze(bx, by, BUNT[k] if q2 < r * 0.75 else (255, 245, 200))
        if aus < 0.5:
            bild.rechteck(cx - 1, cy2 - 1, 3, 3, NABE)
    for t, sx, sy, c in ((24, 14, 4, 0), (38, 30, 4, 1)):
        strahlen(bild, f, PLATZT + t, sx, sy, (((255, 215, 70), (255, 80, 120)), ((120, 235, 255), (255, 215, 70)))[c], 4, NACHT, 26)
    for t, sx, sy, c in ((0, 48, 6, 0), (14, 28, 4, 1)):
        strahlen(bild, f, FEUER + 14 + t, sx, sy, (((140, 240, 140), (255, 240, 200)), ((255, 130, 220), (255, 215, 70)))[c], 4, NACHT, 24)


bilder = gerafft(szene("kammer", [], [eff("ausruf", LOS + 2, 14, 36, 0)], ende=ENDE, hinten=hinten, extra=extra), 226)

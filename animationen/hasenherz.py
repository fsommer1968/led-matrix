"""Zwei Hasen sitzen beleidigt Rücken an Rücken und hoppeln in weiten Bögen auseinander über das unberührte Schneefeld. Unten treffen sie sich Nase an Nase wieder, und ihre Spuren ergeben zusammen ein großes Herz."""
import math

from szene import gestalt, szene
from _pfad import pfad

NAME = "hasenherz"
TITEL = "Das Hasenherz"
MODELL = "Opus 5.6"

SCHNEE, HELL, SPUR = (52, 70, 128), (74, 94, 158), (10, 14, 48)
ROSA, ROT = (255, 90, 150), (255, 20, 70)
TANNE, KANTE, STAMM = (0, 84, 40), (225, 235, 255), (70, 34, 8)
LOS, DA, WEG, LAND, GLUT = 22, 128, 156, 172, 178


# rechte Hälfte des Herzens als Weg: oben in der Kerbe los, unten an der Spitze an
HERZ = [(0, 0, 4.6), (1, 2, 2.6), (2, 4.5, 1.2), (3, 8, 1), (4, 10.6, 2.2), (5, 11.8, 4.4), (6, 11, 6.8), (7, 8, 9.2), (8, 4, 11.6), (9, 0, 13.9)]


def herzpunkt(p):
    return pfad(p * 9, HERZ)


def gleich_weit(schritt):
    """Punkte in gleichem Abstand auf der Herzhälfte (Bogenlänge)."""
    fein = [herzpunkt(k / 600) for k in range(601)]
    weg, summe = [fein[0]], 0
    for a, b in zip(fein, fein[1:]):
        summe += math.dist(a, b)
        if summe >= schritt:
            weg.append(b)
            summe = 0
    return weg


WEGPUNKTE = gleich_weit(0.25)
TRITTE = gleich_weit(2.95)


def ort(f):
    """Wo der rechte Hase auf der Herzhälfte gerade ist."""
    p = min(1, max(0, (f - LOS) / (DA - LOS)))
    return WEGPUNKTE[round(p * (len(WEGPUNKTE) - 1))]


def tanne(b, x, fuss, hoch):
    for k in range(hoch):
        halb = k // 3 + k % 3
        b.rechteck(x - halb, fuss - hoch + k, 2 * halb + 1, 1, KANTE if k % 3 == 2 and k < hoch - 1 else TANNE)
    b.rechteck(x, fuss, 1, 1, STAMM)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, SCHNEE)
        for x, y, br in ((8, 13, 7), (47, 1, 6), (52, 14, 8), (14, 1, 5)):
            b.rechteck(x, y, br, 1, HELL)
        tanne(b, 4, 10, 9)
        tanne(b, 59, 10, 9)


def spuren(bild, f):
    vorbei = (f - LOS) / (DA - LOS) * len(TRITTE)
    for k, (dx, y) in enumerate(TRITTE):
        if f < LOS or k >= vorbei:
            continue
        glut = f - GLUT - (len(TRITTE) - 1 - k) * 2     # von der Spitze an fangen die Spuren an zu leuchten
        farbe = SPUR
        if glut >= 0:
            farbe = ROSA if (f // 10) % 2 else ROT
            if glut < 3:
                farbe = (255, 255, 255)
        for r in (1, -1):
            x = 31.5 + r * (dx + 0.5)
            bild.rechteck(round(x - 0.5), round(y), 2, 2, farbe)


KLEIN = ["xx..xx", "xxxxxx", ".xxxx.", "..xx.."]
GROSS = [".xx..xx.", "xxxxxxxx", ".xxxxxx.", "..xxxx..", "...xx..."]


def herzchen(bild, oben, form, farbe=ROSA):
    bild.figur(32 - len(form[0]) // 2, oben, form, {"x": farbe})


def hase(bild, x, y, haltung, k, links):
    zeilen, farben = gestalt("hase", haltung, k)
    bild.figur(round(x - len(zeilen[0]) / 2), round(y) - len(zeilen) + 1, zeilen, farben, spiegeln=links)


def extra(bild, f, leer):
    spuren(bild, f)
    for r in (1, -1):
        links = r < 0
        if f < LOS:                                     # Rücken an Rücken
            hase(bild, 31.5 + r * 6, 8, "steht", 0, links)
        elif f < DA:
            dx, y = ort(f)
            vor = ort(min(DA, f + 3))[0] - dx
            hopp = 1.6 * abs(math.sin(f * 0.42))
            dreh = links if vor > -0.05 else not links  # erst auseinander, dann aufeinander zu
            hase(bild, 31.5 + r * max(6, dx + 0.5), max(5, y + 3 - hopp), "satz", (f // 4) % 2, dreh)
        elif f < WEG:                                   # Nase an Nase
            hase(bild, 31.5 + r * 6, 14, "steht", 0, not links)
        elif f < LAND:                                  # ein Satz zur Seite, damit das Herz frei liegt
            p = (f - WEG) / (LAND - WEG)
            hase(bild, 31.5 + r * (6 + 14 * p), 14 - 5 * 4 * p * (1 - p) * 0.5, "satz", 0, links)
        else:
            hopp = 2 * abs(math.sin((f - LAND) * 0.3)) if f > GLUT + 28 else 0
            hase(bild, 31.5 + r * 20, 14 - hopp, "maennchen", (f // 12) % 2, not links)
    if DA + 4 <= f < WEG + 4:                           # über den Nasen steigt ein kleines Herz auf
        herzchen(bild, 9 - min(1, (f - DA - 4) // 5), KLEIN)
    elif f >= GLUT + 28:                                # mitten im großen Herzen schlägt ein kleines
        gross = (f // 10) % 2                           # immer in der anderen Farbe als die Spuren
        herzchen(bild, 8, GROSS if gross else KLEIN, ROT if gross else ROSA)


bilder = szene("kammer", [], ende=240, hinten=hinten, extra=extra)

"""In der Schachtel stehen fünf Buntstifte in Reih und Glied, um Mitternacht zischt einer nach dem anderen los und zieht einen farbigen Strich über den Himmel, bis ein ganzer Regenbogen darauf steht. Zurück bleibt der kleine gelbe Stummel, den keiner beachtet, da nimmt er Anlauf, saust hinauf und malt die Sonne in die Ecke."""
import math

from szene import szene
from _buehne import draussen, huepft, scheibe, weich
from _figurinen import bogen
from _raffen import gerafft
from _stell import zu

NAME = "buntstiftraketen"
TITEL = "Buntstifte als Raketen"
MODELL = "Opus 5.6"

HIMMEL = (20, 26, 98)
FARBEN = ((255, 50, 70), (255, 140, 30), (60, 220, 90), (50, 150, 255), (190, 80, 255))
HOLZ = (255, 214, 160)
GELB, STIRN = (255, 220, 60), (90, 40, 20)
KX, STARTS, FLUG = 32, (20, 44, 68, 92, 116), 26
TRAURIG, HOPSER, LAUF, SPRUNG, MALT, FERTIG, ENDE = 146, 158, 184, 194, 204, 226, 254
SX, SY = 63, 0                                          # die Sonne sitzt in der Ecke, wie Kinder sie malen


def ort(k, w):
    """Punkt auf dem k-ten Bogen, w von pi (links) bis 0 (rechts)."""
    return 32 + (30.5 - 1.6 * k) * math.cos(w), 14.4 - (14 - 1.5 * k) * math.sin(w)


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def stift(b, x, y, hoch, farbe):
    """Buntstift mit Holzspitze, 3 breit, unterste Zeile y."""
    x, y = round(x), round(y)
    b.rechteck(x - 1, y - hoch + 1, 3, hoch, farbe)
    b.rechteck(x + 1, y - hoch + 1, 1, hoch, tuple(c * 2 // 3 for c in farbe))
    b.rechteck(x - 1, y - hoch, 3, 1, HOLZ)
    b.setze(x, y - hoch - 1, farbe)


def extra(bild, f, leer):
    # der Regenbogen, Strich für Strich
    for k, t in enumerate(STARTS):
        p = weich(f, t + 6, t + 6 + FLUG)
        if p > 0:
            n = round(110 * p)
            for q in range(n + 1):
                x, y = ort(k, math.pi * (1 - q / 110))
                if y < 14:
                    bild.setze(x, y, FARBEN[k])
                    if q % 110 in range(8, 102):
                        bild.setze(x, min(13, round(y) + (1 if k < 4 else 0)), FARBEN[k])
            if p < 1:                                   # der Stift an der Spitze des Strichs
                w = math.pi * (1 - p)
                x, y = ort(k, w)
                x2, y2 = ort(k, w + 0.16)
                if y < 14:
                    bild.linie(round(x2), round(min(13, y2)), round(x), round(y), (255, 255, 255))
                    bild.rechteck(round(x) - 1, round(y) - 1, 2, 2, HOLZ)
                for m in range(3):
                    x3, y3 = ort(k, w + 0.3 + 0.12 * m)
                    if (f + m) % 2 and y3 < 13:
                        bild.setze(x3, y3 - 1, (255, 240, 150))
    # die Schachtel mit den Stiften
    for k, t in enumerate(STARTS):
        x = KX - 8 + 4 * k
        if f < t:
            wackelt = (1 if (f // 2) % 2 else 0) if f > t - 8 else 0
            stift(bild, x + wackelt, 12, 6, FARBEN[k])
        elif f < t + 8:                                 # hinaus und nach links zum Anfang des Bogens
            u = (f - t) / 8
            bx, by = bogen(u, x, 10, 3, 11, 3.4)
            bild.rechteck(round(bx) - 1, round(by) - 2, 2, 4, FARBEN[k])
            bild.rechteck(round(bx) - 1, round(by) - 3, 2, 1, HOLZ)
            bild.setze(round(bx), min(13, round(by) + 3), (255, 240, 150))
    bild.rechteck(KX - 11, 10, 23, 4, (255, 130, 180))
    bild.rechteck(KX - 11, 10, 23, 1, (255, 190, 214))
    # die Sonne in der Ecke
    if f >= MALT:
        scheibe(bild, SX, SY, 0.6 + 4.2 * weich(f, MALT, FERTIG), GELB)
        for k in range(5):                              # die Strahlen kommen einer nach dem anderen dazu
            if f >= FERTIG - 4 + 3 * k:
                w = math.pi / 2 + k * math.pi / 8
                for q in (6, 7) if (f // 8 + k) % 2 else (6,):
                    bild.setze(SX + q * math.cos(w), SY + q * math.sin(w), (255, 170, 30))
    # der gelbe Stummel
    x, y = 48, 13
    traurig = TRAURIG - 20 <= f < HOPSER
    if HOPSER <= f < LAUF:                              # er hüpft, aber es reicht nicht
        y = 13 - round(2 * abs(math.sin((f - HOPSER) * math.pi / 13)))
    elif LAUF <= f < SPRUNG:
        x = 48 - 6 * weich(f, LAUF, SPRUNG)
    elif SPRUNG <= f < MALT:
        x, y = bogen((f - SPRUNG) / (MALT - SPRUNG), 42, 13, 59, 5, 0.6)
    elif MALT <= f < FERTIG:
        w = (f - MALT) * 0.8
        x, y = 60 + 1.6 * math.cos(w), 5 + 1.2 * math.sin(w)
    elif f < FERTIG + 10 and f >= FERTIG:
        x, y = bogen((f - FERTIG) / 10, 59, 5, 48, 13, 1)
    elif f >= FERTIG:
        y = 13 - huepft(f, 1, 7)
    x, y = round(x), round(y)
    bild.rechteck(x - 2, y - 3, 5, 4, GELB)
    bild.rechteck(x + 2, y - 3, 1, 4, (214, 160, 30))
    bild.rechteck(x - 1, y - 4, 3, 1, HOLZ)
    bild.setze(x, y - 5, (255, 170, 30))
    if traurig or zu(f, 48, 10):
        bild.setze(x - 1, y - 1, STIRN)
        bild.setze(x + 1, y - 1, STIRN)
    else:
        bild.setze(x - 1, y - 2, STIRN)
        bild.setze(x + 1, y - 2, STIRN)
        if f >= FERTIG:
            bild.setze(x, y, (220, 40, 70))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 226)

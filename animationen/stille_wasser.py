"""Auf dem Weg liegt eine winzige Pfütze, der Elefant lacht darüber und springt hinein, und platsch, ist er ganz verschwunden, nur seine Mütze schwimmt noch obenauf. Die Maus schaut erschrocken hinunter, da liegt tief unter der kleinen Pfütze ein riesiger See, und der Elefant schwimmt vergnügt mit den Fischen darin herum."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import SCHNEE, weich
from _form import mal
from _fundus import elefant
from _gestalten import maus
from _raffen import gerafft
from _schwenk import Blick, flaeche
from _wunderkiste import spritzer

NAME = "stille_wasser"
TITEL = "Stille Wasser sind tief"
MODELL = "Opus 5.6"

HIMMEL, WASSER, WASSER_H, ERDE = (44, 58, 150), (24, 92, 200), (110, 200, 255), (96, 70, 130)
FISCH = [".oo..o", "okooo.", ".oo..o"]
SPRUNG, WEG, SCHAUT, SENKT, UNTEN, ENDE = 44, 62, 84, 108, 144, 254
PX = 34                                                 # Mitte der Pfütze


def extra(bild, f, leer):
    flaeche(leer, HIMMEL)
    dy = round(19 * weich(f, SENKT, UNTEN))
    b = Blick(bild, 0, dy)
    b.rechteck(0, 0, 64, 14, HIMMEL)
    # Elefant oben
    if f < WEG + 6:
        if f < SPRUNG:
            ex, ey = 11 + 2 * weich(f, 24, SPRUNG), 13
        else:
            u = f - SPRUNG
            p = min(1, u / 14)
            ex, ey = 13 + (PX - 13) * p, 13 + max(0, u - 11) ** 2 * 0.35
        elefant(b, ex, ey, f, [(0, 0), (2, -2), (3, -3 - (f // 4) % 2)] if f > 12 else [(0, 0), (1, 2), (1, 4)], froh=12 < f < 34, geht=34 <= f < SPRUNG)
        if ey < 24:
            b.rechteck(round(ex) - 2, round(ey) - 11, 7, 1, (255, 255, 255))
            b.rechteck(round(ex) - 1, round(ey) - 12, 5, 1, (240, 45, 60))
            b.rechteck(round(ex), round(ey) - 13, 3, 1, (240, 45, 60))
    # Boden, Pfütze, Schacht und See
    b.rechteck(0, 14, 64, 1, SCHNEE)
    b.rechteck(0, 15, 64, 6, ERDE)
    for k in range(9):                                  # Steine in der Erde
        x = (7 * k * k + 5 * k) % 62
        if not PX - 11 < x < PX + 10:
            b.rechteck(x, 16 + (3 * k) % 4, 2, 1, (140, 112, 176))
    b.rechteck(0, 21, 64, 20, WASSER)
    b.rechteck(PX - 7, 14, 14, 8, WASSER)
    b.rechteck(PX - 7, 14, 14, 1, WASSER_H)
    for x in range(64):                                 # die Decke des Sees ist rund
        if not PX - 8 <= x < PX + 8:
            h = 1 + round(1.2 + 1.2 * math.sin(x * 0.35))
            b.rechteck(x, 21, 1, h, ERDE)
    for k in range(3):
        spritzer(b, PX + 4 * (k - 1), 13, f - WEG + 3 - 2 * k, WASSER_H, n=7, kraft=2.6)
    # die Mütze schwimmt
    if f >= WEG + 4:
        y = 13
        s = round(math.sin(f * 0.1) * 1.2)
        b.rechteck(PX - 3 + s, y, 7, 1, (255, 255, 255))
        b.rechteck(PX - 2 + s, y - 1, 5, 1, (240, 45, 60))
        b.rechteck(PX - 1 + s, y - 2, 3, 1, (240, 45, 60))
        b.setze(PX + s, y - 3, (255, 255, 255))
    # die Maus am Rand
    if dy < 14:
        q = weich(f, SCHAUT, SCHAUT + 10)
        maus(b, 53 - 6 * q, 13, f, links=True)
        if WEG + 4 <= f < SCHAUT + 14:
            ausruf(b, round(52 - 6 * q), 2, (255, 60, 80))
    # unten im See
    if dy > 2:
        ex = 43 + 5 * math.sin((f - SENKT) * 0.07)
        ey = 33.5 + 0.8 * math.sin(f * 0.13)
        for k, (x0, y0, c) in enumerate(((13, 26, (255, 150, 40)), (6, 30, (255, 230, 80)), (17, 32, (255, 110, 190)))):   # die Fische
            mal(b, x0 + 3 * math.sin(f * 0.06 + k), y0 + round(math.sin(f * 0.1 + 2 * k) * 0.8), FISCH, {"o": c, "k": (20, 20, 60)}, links=True)
        elefant(b, ex, ey, f, [(0, 0), (2, -1), (3, -3)], links=True, froh=(f // 20) % 2 == 0, geht=True)
        for k in range(3):                              # Luftblasen aus dem Rüssel
            u = (f + 8 * k) % 24
            if ey - 10 - u // 3 > 23:
                b.setze(ex - 11 - k % 2, ey - 10 - u // 3, (190, 236, 255))

bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 200)

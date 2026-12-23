"""Mitten im dunklen Winter bibbert der Bär, da steckt die Maus einen Kern in den Schnee, und eine Sonnenblume wächst in die Höhe. Als sie aufgeht, ist es wirklich eine kleine Sonne, der Himmel wird hell, der Schnee ringsum wird grün, und der Bär legt sich mit der Sonnenbrille darunter, bis sie am Abend ihre Blätter zumacht."""
import math

from szene import szene
from _beiwerk import BAER, BAERF, baer, zzz
from _buehne import SCHATTEN, SCHNEE, scheibe, weich
from _figurinen import bogen
from _form import mal
from _fundgrube import BAERLIEGT, BLF
from _gestalten import huepft, maus
from _raffen import gerafft
from _stell import mischen, zu

NAME = "sonnenblume"
TITEL = "Die Sonnenblume im Winter"
MODELL = "Opus 5.6"

WINTER, TAG, ABEND = (22, 30, 84), (96, 184, 255), (190, 80, 110)
PFLANZT, WAECHST, BLUEHT, OFFEN, LIEGT, SINKT, ZU, ENDE = 18, 34, 84, 100, 126, 196, 218, 254
PX, BX = 32, 51


def farbe_himmel(f):
    if f < SINKT:
        return mischen(WINTER, TAG, round(weich(f, BLUEHT, OFFEN + 8) * 6) / 6)
    if f < ZU - 8:
        return mischen(TAG, ABEND, round(weich(f, SINKT - 6, ZU - 10) * 6) / 6)
    return mischen(ABEND, WINTER, round(weich(f, ZU - 8, ZU + 8) * 6) / 6)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, farbe_himmel(f) if b is bild else WINTER)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
    gruen = round(33 * weich(f, BLUEHT + 6, OFFEN + 24))
    if gruen:
        bild.rechteck(PX - gruen, 14, 2 * gruen + 1, 1, (90, 210, 90))
        bild.rechteck(PX - gruen, 15, 2 * gruen + 1, 1, (40, 140, 70))
        for k, (x, c) in enumerate(((5, (255, 255, 255)), (12, (255, 120, 190)), (41, (255, 255, 255)), (61, (255, 120, 190)))):
            if gruen > abs(x - PX) + 2 and f < ZU + 6:  # kleine Blumen am Boden
                bild.setze(x, 13, (60, 190, 80))
                bild.setze(x, 12, c)


def blume(b, f):
    h = 8 * weich(f, WAECHST, BLUEHT - 6)
    if h < 0.6:
        return
    oben = 14 - round(h)
    g, g2 = (70, 200, 80), (110, 230, 110)
    b.rechteck(PX, oben, 1, round(h), g)
    if h > 4:
        b.rechteck(PX + 1, 11, 2, 1, g2)
        b.setze(PX + 3, 10, g2)
    if h > 5:
        b.rechteck(PX - 2, 10, 2, 1, g2)
        b.setze(PX - 3, 9, g2)
    auf = weich(f, BLUEHT, OFFEN) * (1 - weich(f, ZU - 14, ZU))
    y = oben - 1
    if auf < 0.15:
        b.rechteck(PX - 1, y - 1, 3, 2, g2)
        b.setze(PX, y - 2, (255, 200, 60))
        return
    y = 6
    r = 1.4 + 1.8 * auf
    for k in range(12):                                 # die Blütenblätter sind Sonnenstrahlen
        w = k * math.pi / 6 + (0.26 if (f // 12) % 2 else 0)
        b.setze(PX + (r + 1.6) * math.cos(w), y + (r + 1.6) * math.sin(w), (255, 150, 30))
        b.setze(PX + (r + 0.8) * math.cos(w), y + (r + 0.8) * math.sin(w), (255, 180, 40))
    scheibe(b, PX, y, r, (255, 224, 70))
    if auf > 0.7:
        zu_ = zu(f, 50, 12) or f > SINKT
        for dx in (-1, 1):
            b.setze(PX + dx, y - 1, (150, 60, 20)) if not zu_ else b.setze(PX + 2 * dx, y - 1, (150, 60, 20))
            if zu_:
                b.setze(PX + dx, y - 1, (150, 60, 20))
        b.rechteck(PX - 1, y + 2, 3, 1, (150, 60, 20))
        b.setze(PX - 2, y + 1, (150, 60, 20))
        b.setze(PX + 2, y + 1, (150, 60, 20))


def stauchen(zeilen, hoch):
    """Dieselbe Figur, auf hoch Zeilen zusammengesunken."""
    return [zeilen[int((k + 0.5) * len(zeilen) / hoch)] for k in range(hoch)]


def extra(bild, f, leer):
    blume(bild, f)
    # der Bär bibbert, staunt und legt sich in die Sonne
    warm = f >= BLUEHT + 8
    if f < LIEGT:
        x = BX + (f % 2 if not warm and (f // 16) % 2 == 0 else 0)
        blau = {"b": (120, 130, 190), "o": (180, 195, 240)} if not warm else None
        if f < LIEGT - 8:
            baer(bild, x, 13, f, farben=blau, froh=warm)
        else:                                           # er lässt sich gemütlich nieder
            mal(bild, x, 13, stauchen(BAER, 11 - round(5 * weich(f, LIEGT - 8, LIEGT))), BAERF)
    else:
        z = list(BAERLIEGT)
        if (f // 14) % 2:
            z[1] = ".bbbbbbbbb."
        if f < SINKT + 10:
            z[2] = "kkskkbbbbbb"                        # mit Sonnenbrille
        mal(bild, BX, 13, z, {**BLF, "s": (255, 80, 120), "k": (30, 20, 60) if f < SINKT + 10 else BLF["k"]})
        if f >= ZU:
            zzz(bild, f, BX + 2, 5)
    # die Maus pflanzt den Kern und sonnt sich später mit
    if f < LIEGT:
        mx = 16 + 8 * weich(f, 2, PFLANZT - 6) - 3 * weich(f, WAECHST, WAECHST + 10)
    else:
        mx = 21 - 4 * weich(f, LIEGT, LIEGT + 10)
    hebt = huepft(f, 2, 9) if BLUEHT <= f < LIEGT else (f // 3) % 2 if f < PFLANZT - 6 else 0
    maus(bild, mx, 13 - hebt, f, zu_=f >= LIEGT + 20 and (f // 26) % 2 or f >= ZU)
    if f < PFLANZT + 8:                                 # der Kern
        x, y = (mx + 3, 8) if f < PFLANZT else bogen((f - PFLANZT) / 8, mx + 3, 8, PX, 13, 2)
        bild.rechteck(round(x), round(y) - 1, 1, 2, (255, 225, 170))
        bild.setze(round(x) + 1, round(y) - 1, (120, 80, 90))
    if f >= ZU + 4:
        zzz(bild, f + 20, 18, 5)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)

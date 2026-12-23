"""Der Bär hat schlechte Laune und brummt und brummt, die Blume der Maus hilft nicht und der Kuchen auch nicht. Da schiebt sie einen großen Karton mit vier Rädern um ihn herum und setzt sich ans Steuer, und schon ist das Brummen ein Motor, und die beiden brausen lachend durch den Schnee."""
import math

from szene import szene
from _beiwerk import BAER, BAERF
from _buehne import draussen, scheibe, weich
from _flohmarkt import strecke, tanne
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import zu

NAME = "brummbaer"
TITEL = "Der Brummbär"
MODELL = "Opus 5.6"

HIMMEL = (64, 112, 214)
BX = 34
BLUME, KUCHEN, KARTON, DRIN, LOS, LACHT, ENDE = 14, 56, 98, 122, 146, 168, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def baer(b, x, y, f, laune):
    z = list(BAER)
    z[0] = ".bb....bb."
    if laune == "mies":                                 # Augenbrauen zusammengezogen, Mund nach unten
        z[1] = "bbkbbbbkbb"
        z[2] = "bbbkbbkbbb"
        z[4], z[5] = ".bbnkknbb.", ".bbkkkkbb."
    elif laune == "froh":
        z[2] = "bbkbbbbkbb" if (f // 9) % 2 else "bbnbbbbnbb"
        z[4], z[5] = ".bknkknkb.", ".bbkzzkbb."
    if zu(f, 60, 25):
        z[2] = "bbbbbbbbbb"
    mal(b, x, y, z, {**BAERF, "z": (255, 100, 130)})


def brumm(b, f, x):
    """Zittrige Brummwellen neben dem Kopf."""
    for s in (-1, 1):
        for k in range(2):
            px = x + s * (8 + 3 * k) - (1 if s < 0 else 0)
            for y in range(4, 10):
                b.setze(px + ((y + f // 3) % 2), y, (255, 255, 255) if k == 0 else (190, 214, 255))


def blume(b, x, y, welk):
    c = (255, 90, 150)
    b.rechteck(x, y - 4, 1, 4, (60, 220, 110))
    if welk:
        b.setze(x + 1, y - 4, (60, 220, 110))
        b.rechteck(x + 2, y - 4, 2, 2, c)
    else:
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            b.setze(x + dx, y - 5 + dy, c)
        b.setze(x, y - 5, (255, 230, 90))


def kuchen(b, x, y):
    b.rechteck(x - 2, y - 2, 5, 3, (255, 210, 130))
    b.rechteck(x - 2, y - 3, 5, 1, (255, 255, 250))
    b.setze(x, y - 4, (250, 50, 70))


def extra(bild, f, leer):
    fahrt = 1.4 * max(0, f - LOS)
    strecke(bild, fahrt, [(o, lambda b, x: tanne(b, x, 13, (30, 130, 130), (70, 90, 150))) for o in (78, 100, 131, 150, 177, 196)])
    laune = "mies" if f < LOS else "froh" if f >= LACHT else "ruhig"
    motor = f >= DRIN + 6
    dy = (f // 2) % 2 if motor and f < LOS else (f // 5) % 2 if motor else 0
    drin = weich(f, DRIN, DRIN + 8)
    baer(bild, BX, 13 - round(2 * drin) - dy * (f >= LOS), f, laune)
    if 10 < f < KARTON and (f // 14) % 3 < 2:
        brumm(bild, f, BX)
    # die Maus bringt erst eine Blume, dann einen Kuchen
    for t, was in ((BLUME, 0), (KUCHEN, 1)):
        if t <= f < t + 40:
            q = weich(f, t, t + 14) - weich(f, t + 28, t + 40)
            x = -8 + 19 * q
            weg = f >= t + 28
            maus(bild, x, 13, f, links=weg)
            if was == 0:
                blume(bild, round(x) + (4 if not weg else 5), 12, weg)
            elif not weg:
                kuchen(bild, round(x) + 6, 11)
            else:
                kuchen(bild, round(x) - 5, 11)
    # Karton mit vier Rädern
    if f >= KARTON:
        kx = -18 + 56 * weich(f, KARTON, DRIN)
        k = round(kx)
        ky = 8 + dy
        if f < DRIN:
            maus(bild, kx - 16, 13, f)
        else:                                           # sie setzt sich ans Steuer
            p = weich(f, DRIN, DRIN + 14)
            if f < DRIN + 14:
                maus(bild, 22 + 26 * p, 13 - 5 * p - 7 * math.sin(math.pi * p), f)
            else:
                maus(bild, 47, 9 + dy, f, zu_=f > LACHT and (f // 12) % 3 == 0)
        bild.rechteck(k - 12, ky, 26, 4, (250, 74, 74))
        bild.rechteck(k - 12, ky, 26, 1, (255, 140, 120))
        bild.rechteck(k + 14, ky + 1, 1, 2, (255, 236, 120))
        for r in (-7, 8):
            scheibe(bild, k + r, 12, 1.6, (40, 40, 90))
            a = (f // 3) % 2 if f >= LOS or f < DRIN else 0
            bild.setze(k + r + a, 12 - (1 - a), (240, 240, 255))
            bild.setze(k + r - a, 12 + (1 - a), (240, 240, 255))
        if motor:
            for n in range(3):                          # Auspuff
                u = (f + 5 * n) % 15
                bild.setze(k - 14 - u * 0.7, 11 - u // 4, (226, 232, 255))
                if u > 5:
                    bild.setze(k - 15 - u * 0.7, 11 - u // 4, (226, 232, 255))
        if f >= DRIN + 14:                              # das Lenkrad
            bild.linie(51, 7 + dy, 52, 5 + dy, (40, 40, 90))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

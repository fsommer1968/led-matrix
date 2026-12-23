"""Kurz vor Mitternacht schleppt sich die Uhr auf ihren platten Rädern herein und bleibt schnaufend stehen, da springen zwei Mäuse herbei, wechseln ihr die Räder, und die eine poliert ihr das Gesicht. Die Fahne geht herunter, und auf zwei bunten Feuerrädern saust sie funkensprühend ins neue Jahr."""
import math

from szene import szene
from _beiwerk import ausruf, tropfen
from _buehne import draussen, scheibe, weich
from _figurinen import bogen
from _flohmarkt import strecke, tanne
from _fundus import faden
from _gestalten import maus
from _raffen import gerafft
from _stell import bluete, zu
from _zutaten import puff

NAME = "boxenstopp"
TITEL = "Boxenstopp um Mitternacht"
MODELL = "Opus 5.6"

HIMMEL = (28, 32, 108)
ROT, GOLD, BLATT, ZEIGER = (245, 60, 80), (255, 200, 60), (255, 250, 232), (60, 40, 110)
BUNT = ((255, 90, 110), (255, 220, 80), (110, 230, 255), (255, 130, 220), (130, 240, 140))
HAELT, MAEUSE, HINTEN, VORN, PUTZT, SAUBER, HOCH, START, WEG, FAHRT, ENDE = 38, 48, 72, 84, 98, 124, 138, 152, 170, 172, 256
UX = 34


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    if f >= FAHRT:
        for k, (x, y) in enumerate(((54, 5), (10, 4), (56, 4), (12, 5))):
            bluete(bild, f, FAHRT + 6 + 17 * k, x, y, BUNT[(k + 1) % 5], HIMMEL, 4)


def feuerrad(b, x, y, f, sprueht=False):
    """Buntes Rad, 5×5; sprueht = Funken fliegen davon."""
    x, y = round(x), round(y)
    for k, (dx, dy) in enumerate(((0, -2), (1, -2), (2, -1), (2, 0), (2, 1), (1, 2), (0, 2), (-1, 2), (-2, 1), (-2, 0), (-2, -1), (-1, -2))):
        b.setze(x + dx, y + dy, BUNT[((k - f // 2) // 3) % 4])
    b.rechteck(x - 1, y - 1, 3, 3, (255, 245, 200))
    b.setze(x, y, (255, 120, 40))
    if sprueht:
        for k in range(4):
            u = (f + 3 * k) % 10
            b.setze(x - 3 - u, y + 1 - round(2.4 * math.sin(math.pi * u / 10)) + k % 2, BUNT[(k + f // 10) % 5])


def uhr(b, x, y, f, muede=False, froh=False, sauber=True, zeit=-0.6, zu_=False):
    """Wecker auf einem kleinen Wagen; Mitte x, Unterkante des Wagens auf Zeile y."""
    x, y = round(x), round(y)
    b.rechteck(x - 7, y - 1, 15, 2, ROT)
    b.rechteck(x - 7, y - 1, 15, 1, (255, 140, 140))
    scheibe(b, x, y - 5, 4.6, GOLD)
    scheibe(b, x, y - 5, 3.6, BLATT if sauber else (204, 200, 206))
    if not sauber:
        for dx, dy in ((-3, -1), (3, 1), (-2, 2), (1, -3)):
            b.setze(x + dx, y - 5 + dy, (172, 160, 160))
    # Zeiger als Haarsträhnen über den Augen, der Mund darunter
    b.linie(x, y - 6, round(x + 2.6 * math.sin(zeit)), round(y - 6 - 2.6 * math.cos(zeit)), ZEIGER)
    k = (30, 20, 60)
    if muede or zu_ or zu(f, 44, 12) or froh and (f // 8) % 2:
        b.rechteck(x - 3, y - 5, 2, 1, k)
        b.rechteck(x + 2, y - 5, 2, 1, k)
    else:
        b.rechteck(x - 2, y - 6, 1, 2, k)
        b.rechteck(x + 2, y - 6, 1, 2, k)
    if froh:
        b.rechteck(x - 1, y - 3, 3, 1, (220, 50, 80))
    elif muede:
        b.rechteck(x, y - 3, 1, 1, k)
    else:
        b.rechteck(x - 1, y - 3, 2, 1, k)


def platt(b, x):
    b.rechteck(round(x) - 2, 12, 5, 2, (110, 104, 150))
    b.rechteck(round(x) - 3, 13, 7, 1, (110, 104, 150))
    b.setze(round(x), 12, (210, 210, 230))


def fahne(b, x, y, tief):
    """Karierte Fahne an der Stange; tief = 0 oben bis 1 unten."""
    x, y = round(x), round(y)
    w = 1.2 * tief
    sx, sy = x + 7 * math.sin(w), y - 7 * math.cos(w)
    faden(b, x, y, sx, sy, (230, 200, 160))
    for r in range(4):
        for c in range(6):
            b.setze(round(sx) + c, round(sy) + r - (1 if c > 2 else 0), (255, 255, 255) if (r // 2 + c // 2) % 2 else (60, 50, 110))


def extra(bild, f, leer):
    if f < FAHRT:
        # die Uhr schleppt sich herein, wird aufgebockt und saust davon
        if f < HAELT:
            p = f / HAELT
            x = -13 + (UX + 13) * p - 1.2 * math.sin(p * 6 * math.pi)
        else:
            x = UX
        if f >= START:
            u = (f - START) / (WEG - START)
            x = UX - 3 * math.sin(math.pi * min(1, u * 3)) + 48 * max(0, u - 0.25) ** 1.6 / 0.75 ** 1.6
        hoch = 2 * weich(f, HINTEN - 10, HINTEN - 4) - weich(f, VORN + 4, VORN + 9)
        y = 12 - round(hoch)
        if f < HAELT:
            y -= 1 if (f // 5) % 3 == 0 else 0
        zeit = -0.7 + 0.7 * weich(f, SAUBER, HOCH)
        uhr(bild, x, y, f, muede=f < HINTEN, froh=f > SAUBER, sauber=f >= SAUBER - 6, zeit=zeit)
        for n, (dx, t) in enumerate(((-7, HINTEN), (7, VORN))):
            if f < t:
                platt(bild, x + dx)
                rx = None
                if f >= MAEUSE - 4:                     # das neue Rad rollt heran
                    q = weich(f, MAEUSE - 4, t - 2)
                    rx = (-10 + (UX - 7 + 10 - 6) * q) if n == 0 else (76 - (76 - UX - 7 - 6) * q)
                    feuerrad(bild, rx, 11, f if q < 1 else 0)
            else:
                feuerrad(bild, x + dx, 11, f if f >= START else 0, sprueht=f >= START)
            puff(bild, UX + dx, 11, f - t + 2, 9, (240, 236, 255), r=5)
        if 8 < f < MAEUSE:                              # sie schnauft
            u = f % 14
            scheibe(bild, x - 9 - u * 0.4, 6 - u * 0.4, 1 if u < 9 else 0.5, (150, 156, 200))
            tropfen(bild, f, x + 7, 3)
        # die beiden Mäuse mit den roten Kappen
        if f >= MAEUSE - 8:
            ax = -16 + 32 * weich(f, MAEUSE - 4, HINTEN - 2)
            ay = 13 - ((f // 3) % 2 if f < HINTEN else 0)
            if PUTZT - 8 <= f < PUTZT:                  # hinauf auf den Wagen
                ax, ay = bogen((f - PUTZT + 8) / 8, 16, 13, 26, 8, 2)
            elif PUTZT <= f < SAUBER:
                ax, ay = 26, 8
            elif SAUBER <= f < SAUBER + 9:
                ax, ay = bogen((f - SAUBER) / 9, 26, 8, 4, 13, 1)
            elif f >= SAUBER + 9:
                ax, ay = 4, 13
            maus(bild, ax, ay, f)
            bild.rechteck(round(ax) - 1, round(ay) - 5, 3, 1, ROT)
            bx = 80 - 28 * weich(f, MAEUSE - 4, VORN - 2) + 26 * weich(f, SAUBER, HOCH)
            maus(bild, bx, 13 - (f // 3) % 2 * (f < VORN or SAUBER < f < HOCH), f, links=f < SAUBER)
            bild.rechteck(round(bx) - 1, 8 - (f // 3) % 2 * (f < VORN or SAUBER < f < HOCH), 3, 1, ROT)
            if PUTZT <= f < SAUBER:                     # das Tuch wischt über das Glas
                tx = 31 + 3 * math.sin((f - PUTZT) * 0.6)
                faden(bild, 28, 5, tx, 6, (185, 188, 210))
                bild.rechteck(round(tx), 5 + (f // 5) % 3, 3, 2, (110, 230, 255))
            if f >= SAUBER + 12:                        # die Startfahne
                fahne(bild, 7, 11, weich(f, START - 6, START))
        if SAUBER - 4 <= f < HOCH:
            for dx, dy in ((-6, -9), (6, -9)):
                if (f // 3) % 2:
                    bild.setze(UX + dx, 11 + dy, (255, 255, 255))
    else:                                               # hinaus ins neue Jahr
        s = 1.9 * (f - FAHRT)
        strecke(bild, s, [(o, lambda b, x: tanne(b, x, 13, (40, 130, 130))) for o in (6, 52, 74, 96, 121, 140, 158, 181)])
        x = -14 + 46 * weich(f, FAHRT, FAHRT + 20)
        h = max(0, round(1.4 * math.sin((f - FAHRT) * 0.25))) if f > FAHRT + 14 else 0
        uhr(bild, x, 11 - h, f, froh=True, zeit=0)
        for dx in (-7, 7):
            feuerrad(bild, x + dx, 11 - h, f, sprueht=dx < 0)
    if HAELT + 2 <= f < MAEUSE + 4:
        ausruf(bild, 46, 1)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

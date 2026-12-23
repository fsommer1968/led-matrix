"""Beim Festessen schlürfen zwei Mäuse am selben Nudelberg, eine links und eine rechts, und keine sieht die andere. Der Berg wird kleiner und kleiner, bis sie sich verdutzt anschauen, denn beide haben das Ende derselben Nudel im Mund, und die wird immer kürzer, bis sie sich küssen."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import weich
from _gestalten import maus
from _raffen import gerafft

NAME = "nudelkuss"
TITEL = "Der Nudelkuss"
MODELL = "Opus 5.6"

WAND = (58, 34, 88)
TUCH, TUCH_D, TELLER = (226, 60, 74), (166, 34, 60), (170, 206, 255)
NUDEL, NUDEL_D, SOSSE = (255, 220, 118), (226, 154, 56), (236, 60, 44)
BERG, WEG, SEHEN, ZIEHT, KUSS, ENDE = 12, 122, 128, 150, 204, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, WAND)
        b.rechteck(0, 13, 64, 1, (255, 236, 232))
        b.rechteck(0, 14, 64, 1, TUCH)
        b.rechteck(0, 15, 64, 1, TUCH_D)
        for x in range(2, 64, 8):
            b.rechteck(x, 15, 4, 1, TUCH)


def extra(bild, f, leer):
    p = weich(f, BERG, WEG)
    if f < ZIEHT:
        lx, rx = 9 + 7 * p, 54 - 7 * p
    else:
        q = weich(f, ZIEHT, KUSS)
        lx, rx = 16 + 13 * q, 47 - 12 * q
    schluerft = BERG <= f < SEHEN or ZIEHT <= f < KUSS
    bild.rechteck(19, 13, 26, 1, TELLER)
    # die Nudel, an der beide ziehen; sie wellt sich, solange sie locker ist
    a, e = round(lx) + 3, round(rx) - 4
    locker = 1.3 if f < ZIEHT else 1.3 * (1 - weich(f, ZIEHT, KUSS - 12))
    for x in range(a, e + 1):
        rand = min(x - a, e - x)
        wie = x - a if x < 32 else e - x
        dy = locker * min(1, rand / 4) * math.sin(wie * 0.9 + (f * 0.6 if schluerft else 0))
        bild.setze(x, round(10 + dy + 0.4 * locker), NUDEL)
        if locker > 0.9 and abs(dy) > 0.9:
            bild.setze(x, round(10 + dy + 0.4 * locker) + 1, NUDEL_D)
    # der Berg wird kleiner
    hoch, halb = 11.4 * (1 - p), 4 + 9 * (1 - p)
    if hoch > 0.6:
        for x in range(math.floor(32 - halb), math.ceil(32 + halb) + 1):
            s = 1 - ((x - 32) / (halb + 0.3)) ** 2
            n = round(hoch * math.sqrt(s)) if s > 0 else 0
            for k in range(n):
                y = 12 - k
                muster = (round(1.4 * math.sin(x * 0.75 + (y % 4) * 2 + f * 0.08)) + y) % 3
                bild.setze(x, y, NUDEL_D if muster == 0 else NUDEL)
            if n > hoch * 0.86 and hoch > 3:            # Tomatensoße obendrauf
                bild.rechteck(x, 13 - n, 1, 2 if abs(x - 32) % 3 else 3, SOSSE)
        if hoch > 3:
            bild.rechteck(31, 12 - round(hoch), 2, 1, (60, 190, 80))
    # die beiden Mäuse
    kuesst = f >= KUSS
    for x, links in ((lx, False), (rx, True)):
        kaut = (f // 3 + links) % 2 if schluerft else 0
        maus(bild, x, 12, f, links=links, zu_=kuesst or schluerft and f < SEHEN and (f // 16 + links) % 3 == 0, versatz=9 * links)
        if kaut or kuesst or f >= ZIEHT + 20:           # dicke, dann rote Backen
            bild.setze(round(x) + (0 if links else -1) + (0 if links else 1), 11, (255, 120, 150))
    if SEHEN <= f < ZIEHT:
        ausruf(bild, round(lx), 2)
        ausruf(bild, round(rx) - 1, 2)
    if kuesst:
        gross = (f // 9) % 2 == 0
        herz(bild, 32, 1 if gross else 2, gross=gross)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)

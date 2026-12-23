"""Drei Wollknäuel liegen im Schnee, und die Mützen von Maus, Pinguin und kleinem Bär haben keinen Bommel. Da zischt aus jedem Knäuel ein bunter Faden in den Himmel und platzt oben ganz leise als dicker Wollbommel, und einer nach dem anderen schwebt herunter und setzt sich auf seine Mütze."""
import math

from szene import szene
from _beiwerk import herz
from _buehne import draussen, scheibe, weich
from _figurinen import pinguin
from _form import strich
from _gestalten import huepft, maus
from _raffen import gerafft
from _sammelsurium import baerchen
from _spielkiste import ball

NAME = "bommelraketen"
TITEL = "Raketen aus Wolle"
MODELL = "Opus 5.6"

HIMMEL = (20, 30, 100)
# Figur, Kopfhöhe (Zeile der Mützenkante), Farbe der Mütze, Farbe der Wolle, Ort des Knäuels, Platz des Bommels am Himmel
WER = ((9, 8, (90, 160, 255), (255, 90, 120), 17, (15, 3)), (31, 6, (240, 60, 80), (255, 214, 60), 39, (39, 3)), (52, 6, (60, 190, 110), (190, 130, 255), 60, (59, 3)))
START, TAKT, STEIGT, SINKT, ENDE = 40, 30, 14, 128, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        for x, y in ((3, 2), (24, 4), (47, 1)):
            b.setze(x, y, (130, 145, 210))


def bommel(b, x, y, r, c, f):
    """Flauschiger runder Bommel; der große hat einen dunkleren, zotteligen Rand."""
    x, y = round(x), round(y)
    dunkel = tuple(v * 2 // 3 for v in c)
    if r >= 1.7:
        scheibe(b, x, y, r + 0.9, dunkel)
        for dx, dy in ((0, -3), (3, 1), (-3, 0), (1, 3), (-2, -2), (2, 2)):
            if r > 2.2:
                b.setze(x + dx, y + dy, c)
    scheibe(b, x, y, r, c)
    if r >= 1:
        b.setze(x - 1, y - 1, tuple(min(255, v + 90) for v in c))


def knaeuel(b, x, r, c, f, dreht):
    x = round(x)
    scheibe(b, x, 13 - int(r), r, c)
    dunkel = tuple(v * 2 // 3 for v in c)
    d = (f // 2) % 3 if dreht else 0
    strich(b, [(x - 1, 13 - int(r) + 1 - d), (x + 1, 13 - int(r) - 1 + d)], dunkel)


def muetze(b, x, y, c):
    """Mütze ohne Bommel: weißer Rand auf Zeile y, darüber zwei Zeilen."""
    x = round(x)
    b.rechteck(x - 2, y, 5, 1, (255, 255, 255))
    b.rechteck(x - 2, y - 1, 5, 1, c)
    b.rechteck(x - 1, y - 2, 3, 1, c)


def extra(bild, f, leer):
    froh = f >= SINKT + 66
    for k, (x, kopf, cm, cw, kx, (bx, by)) in enumerate(WER):
        t = START + TAKT * k
        u = f - t
        sitzt = SINKT + 16 * k + 26
        hoch = huepft(f, 1, 12) if froh and k == 0 else 0
        # das Knäuel wird kleiner, während der Faden steigt
        if u < 0:
            knaeuel(bild, kx, 2.3, cw, f, u > -10)
            for q in range(2):                          # ein loses Fadenende im Schnee
                bild.setze(kx - 3 - q, 13 - (q == 1), cw)
        elif u < STEIGT:
            knaeuel(bild, kx, 1.3, cw, f, True)
        # der Faden zischt hinauf
        if 0 <= u < STEIGT + 12:
            p = weich(u, 0, STEIGT)
            y = 12 + (by - 12) * p
            unten = 12 if u < STEIGT else 12 + (by - 12) * min(1, (u - STEIGT) / 11)
            for yy in range(round(y), round(unten) + 1):
                bild.setze(round(kx + (bx - kx) * (12 - yy) / (12 - by) + 1.1 * math.sin(yy * 1.1 + f * 0.4) * (0 if yy > 11 else 1)), yy, cw)
        # der Bommel geht auf und schwebt herunter
        if u >= STEIGT and f < sitzt:
            r = 0.4 + 2.0 * weich(u, STEIGT, STEIGT + 9)
            sx, sy = bx, by + 0.5 * math.sin(f / 7)
            q = weich(f, sitzt - 26, sitzt)
            zx, zy = x, kopf - 4
            r -= 0.9 * q
            sx += (zx - sx) * q + 1.4 * math.sin(q * math.pi * 2) * (1 - q)
            sy += (zy - sy) * q
            bommel(bild, sx, sy, r, cw, f)
        # die drei mit ihren Mützen
        if k == 0:
            maus(bild, x, 13 - hoch, f, versatz=3)
        elif k == 1:
            pinguin(bild, x + 0.5, 13 - hoch, f, froh=froh, versatz=11)
        else:
            baerchen(bild, x, 13 - hoch, f, froh=froh)
        mx = x - (1 if k == 0 else 0)
        muetze(bild, mx, kopf - hoch, cm)
        if f >= sitzt:
            ball(bild, mx + 0.5, kopf - 3 - hoch, cw)
    if froh:
        herz(bild, 20, 3 + (f // 10) % 2)
        herz(bild, 42, 3 + (f // 10 + 1) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)

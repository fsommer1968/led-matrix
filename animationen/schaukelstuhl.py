"""Die Oma strickt im Schaukelstuhl, und der Kater schläft daneben, sie schaukelt höher und höher, unter den Kufen sprühen Funken, um Mitternacht hebt der Stuhl ab und fliegt mit ihr einen Looping durch das Feuerwerk. Der Kater hängt am Wollfaden hinterher, dann landet sie sanft und strickt weiter, als wäre nichts gewesen."""
import math

from szene import szene
from _beiwerk import herz, zzz
from _buehne import draussen, huepft, weich
from _form import mal, strich
from _raffen import gerafft
from _stell import zu
from _strahlen import strahlen
from _werkbank import gedreht
from _zutaten import SCHLAFKATER

NAME = "schaukelstuhl"
TITEL = "Omas Looping"
MODELL = "Opus 5.6"

NACHT = (22, 28, 100)
OMA = ["...ww......", "..wwww.....", "c.whhkh....", "c.hhhhh....", "c..vvv.....", "c.vvvvhn...", "c.vvvvrry..", "ccvvvvyyr..", "cccccccvv..", ".c....cvv..", "b.c..c.hh.b", ".bbbbbbbbb."]
OF = {"b": (250, 176, 100), "w": (236, 238, 255), "h": (248, 206, 170), "k": (30, 22, 60), "c": (226, 140, 80), "v": (190, 100, 230), "n": (255, 255, 255), "r": (240, 60, 80), "y": (255, 215, 80)}
KATER = ["o...o..", "ooooo..", "okoko..", "ownwo..", ".ooooo.", ".ooooo.", ".o.o.oo"]
KF = {"o": (255, 140, 40), "k": (24, 14, 36), "w": (255, 245, 230), "n": (255, 90, 130)}
SX, KX = 42, 13                                         # Stuhl und Kater
KX2 = 21                                                # hier sitzt er nach der Landung
HOEHER, FUNKT, HEBT, LANDET, STEHT, ENDE = 20, 66, 100, 200, 208, 254


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for b in (bild, leer):
        for x, y in ((6, 3), (17, 1), (40, 2), (58, 4)):
            b.setze(x, y, (180, 190, 240))
        b.rechteck(27, 13, 31, 1, (170, 104, 70))        # die Veranda
        b.rechteck(27, 14, 31, 1, (120, 72, 60))
    for n in range(9):
        t = FUNKT - 16 + 15 * n
        strahlen(bild, f, t, (55, 6, 44, 12, 30, 57, 20, 40, 8)[n], (4, 4, 5, 6, 4, 5, 4, 5, 4)[n],
                 ((255, 250, 210), ((255, 90, 120), (110, 190, 255), (255, 205, 60), (225, 120, 255), (120, 240, 140))[n % 5]), 4, NACHT, 26)


def flug(f):
    """Ort und Drehung des Stuhls im Flug (die Mitte der Figur)."""
    if f < HEBT + 14:                                   # sanft abheben
        p = weich(f, HEBT, HEBT + 14)
        return SX, 7 - 0.6 * p, -0.35 * p
    if f < HEBT + 48:                                   # der Looping: einmal ganz herum
        q = weich(f, HEBT + 14, HEBT + 48)
        return SX + 3 * math.sin(q * 2 * math.pi), 6.4 + 0.8 * math.sin(q * 2 * math.pi), -0.35 - 2 * math.pi * q
    if f < HEBT + 68:                                   # rechts hinaus …
        p = (f - HEBT - 48) / 20
        return SX + 44 * p ** 1.4, 6.4, -0.35
    p = weich(f, HEBT + 68, LANDET)                     # … und links wieder herein
    return -18 + (SX + 18) * p, 6.4 + 0.6 * p, -0.35 * (1 - p)


def oma(b, x, y, winkel, f, froh=False):
    z = list(OMA)
    if zu(f, 50, 12) or froh and (f // 9) % 2:
        z[2] = "c.whhhh...."
    if (f // 4) % 2:                                    # die Nadeln klappern
        z[5] = "c.vvvvh.n.."
    if abs(winkel) < 0.04:
        mal(b, x, round(y + 5.5), z, OF)
    else:
        gedreht(b, x, y, z, OF, winkel)


def knaeuel(b, x, y):
    b.rechteck(round(x) - 1, round(y) - 2, 3, 3, OF["r"])
    b.setze(round(x) - 1, round(y) - 2, (255, 150, 150))


def extra(bild, f, leer):
    if f < HEBT or f >= LANDET:                         # sie schaukelt auf der Veranda
        if f < HEBT:
            weit = 0.12 + 0.34 * weich(f, HOEHER, HEBT - 6)
            takt = 26 - 12 * weich(f, HOEHER, HEBT)
        else:
            weit, takt = 0.1, 26
        w = weit * math.sin(2 * math.pi * f / takt)
        hop = 1 if weit > 0.36 and abs(w) > 0.3 else 0
        oma(bild, SX + 5 * math.sin(w), 6.5 - hop, w, f, froh=f > STEHT)
        if FUNKT <= f < HEBT:                           # Funken unter den Kufen
            for k in range(7):
                if (f + 2 * k) % 5 < 3:
                    s = -1 if k % 2 else 1
                    bild.setze(SX + s * (3 + (f * 2 + 3 * k) % 9), 13 - (f + 5 * k) % 3, ((255, 230, 110), (255, 150, 40), (255, 90, 90))[k % 3])
        hx, hy = SX, 7
    else:
        x, y, w = flug(f)
        oma(bild, x, y, w, f, froh=True)
        for k in range(1, 6):                           # ein Funkenschweif
            gx, gy, gw = flug(max(HEBT, f - 2 * k - 2))
            fx, fy = gx - 6 * math.sin(gw), gy + 6 * math.cos(gw)
            if (f + k) % 3:
                bild.setze(fx + (k * 5) % 3 - 1, fy, ((255, 230, 110), (255, 150, 40), (255, 90, 90))[k % 3])
        hx, hy = x, y
    # der Kater
    if f < HEBT + 8:
        wach = f > FUNKT + 6
        if not wach:
            z = list(SCHLAFKATER)
            if (f // 14) % 2:
                z[0] = ".o..oooooo."
            mal(bild, KX, 13, z, {"o": KF["o"], "k": (120, 50, 20)}, links=False)
            zzz(bild, f, KX + 2, 5)
        else:
            mal(bild, KX, 13 - (huepft(f, 1, 6)), KATER, KF)
        knaeuel(bild, KX + 10, 13)
        strich(bild, [(KX + 11, 13), (SX - 9, 13), (SX - 5, 12)], OF["r"])
    elif f < LANDET + 8:                                # er hängt am Faden hinterher
        kx, ky, _ = flug(min(LANDET - 1, f))
        p = weich(f, HEBT + 8, HEBT + 20)
        kx, ky = KX + (kx - 16 - KX) * p, 13 - 2.5 * p + 1.5 * p * math.sin(f * 0.3)
        q = weich(f, LANDET - 4, LANDET + 8)
        kx, ky = kx + (KX2 - kx) * q, ky + (13 - ky) * q
        strich(bild, [(hx - 5, hy + 2), (kx + 3, ky - 2)], OF["r"])
        z = list(KATER)
        z[0] = "oo.oo.."
        z[3] = "okkko.." if (f // 5) % 2 else "ownwo.."
        mal(bild, kx, min(13, ky), z, KF)
    else:                                               # alle Haare stehen ihm zu Berge
        x = KX2
        z = ["o..o..o", ".ooooo.", "owwowwo", ".wkwkw.", "ooknkoo", ".ooooo.", "ooooooo", ".o.o.o."]
        if zu(f, 30, 4):
            z[2], z[3] = "ooooooo", ".ooooo."
        mal(bild, x, 13, z, KF)
        for k in range(2):
            w = f * 0.4 + k * math.pi
            bild.setze(x + 5 * math.cos(w), 4 + 1.2 * math.sin(w), (255, 240, 120))
        strich(bild, [(x + 4, 12), (x + 8, 13), (SX - 5, 12)], OF["r"])
        if f > STEHT + 6:
            herz(bild, 32, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

"""Mitten im Schnee dampft die heiße Quelle, da kommt der kleine Bär mit einem riesigen Teebeutel und hängt ihn hinein, und langsam wird das ganze Wasser goldbraun. Die Maus wirft eine Zitronenscheibe hinterher und legt sich darauf wie auf ein Floß, und dann schlürfen sie alle mit langen Strohhalmen."""
import math

from szene import szene
from _buehne import scheibe, weich
from _figurinen import bogen, hase
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _sammelsurium import baerchen
from _wunderkiste import spritzer

NAME = "teebeutel"
TITEL = "Der große Teebeutel"
MODELL = "Opus 5.6"

HIMMEL = (66, 80, 180)
SCHNEE, SCHATTEN = (225, 232, 250), (140, 156, 210)
WASSER, WASSER_H, TEE, TEE_H = (60, 150, 230), (170, 226, 255), (196, 104, 20), (255, 180, 70)
KOMMT, HAENGT, FAERBT, WIRFT, SPRINGT, HALM, ENDE = 10, 44, 60, 118, 142, 170, 254
LI, RE = 13, 53                                         # die Ufer


def hinten(bild, f, leer):
    pegel = 9 + round(2 * weich(f, HALM + 16, ENDE - 16) * (1 if f < ENDE - 9 else 1))
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        b.rechteck(0, 9, 64, 1, SCHNEE)
        b.rechteck(0, 10, 64, 6, SCHATTEN)
        b.rechteck(LI, 9, RE - LI + 1, 7, HIMMEL)
        b.rechteck(LI, 9 if b is leer else pegel, RE - LI + 1, 7, WASSER)
        b.rechteck(LI, 9 if b is leer else pegel, RE - LI + 1, 1, WASSER_H)
    r = 46 * weich(f, FAERBT, FAERBT + 62)
    if r > 0.5:
        for x in range(LI, RE + 1):
            for y in range(pegel, 16):
                if math.hypot(x - 22, (y - 12) * 1.3) <= r:
                    bild.setze(x, y, TEE_H if y == pegel else TEE)


def beutel(b, x, y, nass):
    """Teebeutel, 7 breit und 5 hoch, oben mittig am Faden; y = oberste Zeile."""
    x, y = round(x), round(y)
    b.rechteck(x - 1, y, 3, 1, (255, 250, 235))
    b.rechteck(x - 3, y + 1, 7, 4, (255, 250, 235))
    b.rechteck(x - 2, y + 2, 5, 2, (150, 76, 30) if not nass else (120, 56, 24))


def extra(bild, f, leer):
    pegel = 9 + round(2 * weich(f, HALM + 16, ENDE - 16))
    # Dampf
    for k in range(3):
        u = (f + 13 * k) % 39
        if u < 30:
            x = (30, 49, 38)[k] + round(math.sin(u * 0.25 + k))
            if not (k and f > WIRFT):
                scheibe(bild, x, 7 - u // 5, 0.5 + 0.7 * math.sin(u * math.pi / 30), (190, 204, 246))
    # der kleine Bär
    bx = -8 + 15 * weich(f, KOMMT, KOMMT + 22)
    trinkt = f >= HALM + 6
    baerchen(bild, bx, 8, f, geht=KOMMT < f < KOMMT + 22, froh=trinkt and (f // 20) % 2 == 0)
    # der Teebeutel an der Schnur
    q = weich(f, KOMMT + 24, HAENGT)
    if f < KOMMT + 24:
        tx, ty = bx + 8, 3
    else:
        tx, ty = 15 + 7 * q, 3 + 7 * q
        if f < FAERBT + 60:
            ty += round(0.7 * math.sin(f * 0.2)) if f > HAENGT else 0
    if f >= HAENGT - 4:
        ty = max(ty, 10)
    beutel(bild, tx, ty, f > HAENGT)
    if f > KOMMT + 24:
        bild.linie(round(bx) + 3, 4, round(tx), 3, (255, 255, 255))
        bild.linie(round(tx), 3, round(tx), round(ty), (255, 255, 255))
    bild.rechteck(round(bx) + 3, 4, 2, 3, (255, 80, 90))       # das Schildchen in der Pfote
    spritzer(bild, 22, 9, f - HAENGT + 2, WASSER_H, n=5, kraft=1.8)
    # Zitronenscheibe
    if f >= WIRFT:
        if f < WIRFT + 14:
            zx, zy = bogen((f - WIRFT) / 14, 56, 6, 40, 8, 4)
            scheibe(bild, zx, zy, 2.5, (255, 230, 40))
            scheibe(bild, zx, zy, 1.2, (255, 250, 170))
        else:
            zy = pegel - 1
            bild.rechteck(35, zy, 11, 1, (255, 250, 160))
            bild.rechteck(34, zy + 1, 13, 1, (255, 220, 30))
            for k in (37, 40, 43):
                bild.setze(k, zy, (255, 220, 30))
    # die Maus wirft und springt hinterher
    if f < SPRINGT:
        mx, my = 59, 8
        if f < WIRFT and f > WIRFT - 26:
            scheibe(bild, 54, 5, 2.5, (255, 230, 40))
            scheibe(bild, 54, 5, 1.2, (255, 250, 170))
    else:
        mx, my = bogen((f - SPRINGT) / 14, 59, 8, 41, pegel - 2, 2)
    maus(bild, mx, my, f, links=True, zu_=f > SPRINGT + 14 and (f // 16) % 2 == 0)
    # der Hase kommt dazu
    if f >= SPRINGT + 6:
        hase(bild, 60 + 10 * (1 - weich(f, SPRINGT + 6, HALM - 4)), 8, f, froh=trinkt)
    # die Strohhalme
    if f >= HALM:
        for k, (x0, y0, x1) in enumerate(((11, 6, 16), (37, pegel - 5, 31), (56, 5, 50))):
            for s in range(15):
                p = s / 14
                x = x0 + (x1 - x0) * p
                y = y0 + (pegel + 1 - y0) * p * p
                bild.setze(round(x), round(y), (255, 60, 80) if (s // 2 + f // 5) % 2 else (255, 255, 255))
    if f >= HALM + 20:
        herzen(bild, f, HALM + 20, ((26, 2), (48, 2)), farbe=(255, 110, 160))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)

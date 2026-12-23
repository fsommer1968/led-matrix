"""Das kleine Auto kommt den verschneiten Weg nicht voran, seine Räder drehen durch, dass der Schnee nur so spritzt. Da zieht ihm die Maus rote Stiefel an, und nun stapft es wie auf Beinen los, erst vorsichtig, dann immer schneller, und am Ende hüpft es vor Freude."""
import math

from szene import szene
from _buehne import SCHNEE, draussen, weich
from _figurinen import bogen
from _form import mal
from _gestalten import huepft, maus
from _kramladen import rad
from _raffen import gerafft
from _zutaten import puff

NAME = "stiefelauto"
TITEL = "Das Auto mit den Stiefeln"
MODELL = "Opus 5.6"

HIMMEL = (40, 76, 172)
AUTO = ["....yyyyyyyy......", "...ybbbybbbyy.....", "..yybbbybbbbyy....", "yyyyyyyyyyyyyyyyy.", "yyyyyyyyyyyyyyyyww", "yyyyyyyyyyyyyyyyyy", "ooooooooooooooooog"]
AF = {"y": (255, 206, 50), "b": (150, 226, 255), "w": (255, 255, 255), "o": (226, 120, 40), "g": (210, 216, 240)}
STIEFEL = ["www.", "rrr.", "rrr.", "rrrr"]
SF = {"w": (255, 255, 255), "r": (235, 40, 60)}
AX = 28                                                 # Mitte des Autos
STECKT, MAUS, DA, HINTEN, VORN, STEIGT, GEHT, SCHNELL, HALT, ENDE = 14, 56, 80, 90, 106, 122, 134, 170, 214, 254


def strecke(f):
    return 10 * max(0, min(f, SCHNELL) - GEHT) / 36 + 60 * (max(0, min(f, HALT) - SCHNELL) / 44)


def haus(b, x, wand, breit=11):
    x = round(x)
    b.rechteck(x, 8, breit, 6, wand)
    for k in range(4):
        b.rechteck(x - 1 + 1 * k, 7 - k, breit + 2 - 2 * k, 1, SCHNEE if k > 0 else (180, 196, 236))
    b.rechteck(x + 2, 10, 2, 2, (255, 220, 110))
    b.rechteck(x + breit - 4, 10, 2, 4, (120, 60, 70))


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b, s in ((bild, strecke(f)), (leer, 0)):
        for ort, c in ((2, (70, 60, 150)), (50, (96, 60, 140)), (72, (70, 60, 150)), (120, (96, 60, 140))):
            x = ort - s
            if -14 < x < 66:
                haus(b, x, c)


def extra(bild, f, leer):
    froh = f >= HALT
    dreht = STECKT <= f < DA - 4
    laeuft = GEHT <= f < HALT
    takt = 5 if f < SCHNELL else 3
    schritt = (f // takt) % 2 if laeuft else 0
    ax = AX + ((f // 2) % 2 if dreht else 0)
    hops = huepft(f, 2, 9) if froh else schritt if laeuft else 0
    unten = 10 - hops                                   # unterste Zeile der Karosserie
    mal(bild, ax, unten, AUTO, AF)
    # Räder oder Stiefel
    for hint, x0, t in ((True, ax - 5, HINTEN), (False, ax + 5, VORN)):
        if f < t:
            rad(bild, x0, 11, f * 0.9 if dreht else 0, (50, 40, 84), (90, 90, 140), nabe=(214, 220, 244))
        else:
            for k in range(2):
                hebt = (1 if (k == schritt) else 0) if laeuft else 0
                vor = (1 if k == schritt else -1) if laeuft else 0
                mal(bild, x0 + (-2 if k == 0 else 2) + vor * 0.99, 13 - hebt - (hops if froh else 0), STIEFEL, SF)
            puff(bild, x0, 11, f - t, dauer=10, r=5)
    # der Schnee, in dem es steckt
    if f < HINTEN + 6:
        for x0 in (AX - 5, AX + 5):                     # kleine Schneewehen vor den Rädern
            bild.rechteck(x0 + 2, 12, 2, 1, SCHNEE)
            bild.rechteck(x0 + 1, 13, 4, 1, SCHNEE)
    if dreht:
        for k in range(8):                              # es spritzt nach hinten
            u = (f * 0.9 + 3 * k) % 12
            y = 12 - 1.5 * u * (0.6 + 0.1 * (k % 4)) + 0.1 * u * u
            if y < 14:
                bild.rechteck(round(ax - 8 - u * 1.1), round(y), 1 + k % 2, 1, (255, 255, 255))
    # die Maus bringt die Stiefel und fährt dann mit
    if MAUS <= f < STEIGT:
        if f < DA:
            mx = 68 - 22 * weich(f, MAUS, DA)
            geht = True
        elif f < HINTEN + 2:
            mx, geht = 46, False
        else:
            mx, geht = 46, False
        my = 13 - ((f // 3) % 2 if geht else 1 if HINTEN - 4 <= f < HINTEN or VORN - 4 <= f < VORN else 0)
        maus(bild, mx, my, f, links=True)
        for n, t in ((0, HINTEN), (1, VORN)):           # zwei Paar Stiefel, eins nach dem anderen
            if f < t - 6:
                mal(bild, mx + (4 * n - 2) + 0.5, my - 5, STIEFEL, SF)
            elif f < t:
                x, y = bogen((f - t + 6) / 6, mx - 2, my - 5, ax + (5 if n else -5), 12, 1.0 if n else 2.0)
                mal(bild, x, y, STIEFEL, SF)
    elif f >= STEIGT:
        q = weich(f, STEIGT, STEIGT + 10)
        mx = 46 - 12 * q
        my = 13 - (13 - unten + 4) * q - 3 * math.sin(math.pi * q)
        maus(bild, mx, my, f, links=f < GEHT, zu_=froh and (f // 9) % 2)
    if laeuft and f >= SCHNELL:                         # Fahrtwind
        for k in range(3):
            u = (f * 3 + 6 * k) % 16
            bild.rechteck(17 - u, 5 + 3 * k, 3, 1, (170, 196, 250))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)

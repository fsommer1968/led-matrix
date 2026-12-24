"""Immer wird der kleine Christbaum geschmückt, heute will er selbst einmal schmücken. Er hüpft zum Bären, wirft ihm eine Kugel nach der anderen ans Fell und zuletzt den Stern auf den Kopf. Nun ist er selbst ganz grün und leer, aber der Bär leuchtet wie ein Christbaum, und die beiden tanzen."""
import math

from szene import szene
from _beiwerk import baer
from _figurinen import bogen
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import herzchen, nacht
from _spielkiste import baeumchen

NAME = "rollentausch"
TITEL = "Der Baum schmückt den Bären"
MODELL = "Opus 5.6"

STERNE = ((8, 2), (30, 1), (59, 3))
FARBEN = ((255, 60, 80), (80, 190, 255), (255, 214, 60), (255, 110, 225), (120, 240, 130))
AM_BAUM = ((-3, -2), (1, -2), (-3, -4), (2, -4), (0, -8))     # linke obere Ecken, bezogen auf Mitte und Fuß
AM_BAER = ((-4, -4), (2, -4), (-1, -3), (-4, -1), (2, -1))
BX = 42
KOMMT, DA, WURF, TAKT, STERN, OBEN, TANZT, ENDE = 14, 44, 54, 20, 164, 180, 192, 258


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def kugel(b, x, y, c, f=0, n=0, blinkt=False):
    x, y = round(x), round(y)
    b.rechteck(x, y, 2, 2, tuple(min(255, v + 90) for v in c) if blinkt and (f // 5 + n) % 5 == 0 else c)


def sternspitze(b, x, y, c=(255, 224, 80)):
    x, y = round(x), round(y)
    b.figur(x - 2, y - 1, ["..s..", "sssss", ".s.s."], {"s": c})


def extra(bild, f, leer):
    tanzt = f >= TANZT
    wiegt = round(1.5 * math.sin((f - TANZT) * 2 * math.pi / 26)) if tanzt else 0
    # der Baum
    tx = wegpunkt(f, ((KOMMT, 14), (DA, 24)))
    hop = round(1.6 * abs(math.sin((f - KOMMT) * math.pi / 10))) if KOMMT <= f < DA else 0
    for t in [WURF + TAKT * k for k in range(5)] + [STERN]:
        if t - 3 <= f < t + 5:
            hop = 2
    if tanzt:
        hop = round(2 * abs(math.sin((f - TANZT) * math.pi / 13)))
    tx, ty = round(tx) - wiegt, 13 - hop
    baeumchen(bild, tx, ty, f, augen=True, froh=tanzt)
    bx, by = BX + wiegt, 13
    staunt = any(WURF + TAKT * k + 8 <= f < WURF + TAKT * k + 15 for k in range(5))
    baer(bild, bx, by, f, froh=tanzt, schreck=staunt and not tanzt)
    for k, c in enumerate(FARBEN):
        t = WURF + TAKT * k
        ax, ay = tx + AM_BAUM[k][0], ty + AM_BAUM[k][1]
        zx, zy = bx + AM_BAER[k][0], by + AM_BAER[k][1]
        if f < t:
            kugel(bild, ax, ay, c)
        elif f < t + 11:
            x, y = bogen((f - t) / 11, ax, ay, zx, zy, 1.4 if k < 4 else 0.7)
            kugel(bild, x, max(0, y), c)
        else:
            kugel(bild, zx, zy, c, f, k, blinkt=f >= OBEN)
    if f < STERN:
        sternspitze(bild, tx, ty - 11 if ty - 11 > 0 else 1)
    elif f < OBEN:
        x, y = bogen((f - STERN) / (OBEN - STERN), tx, 2, bx, 2, 0.2)
        sternspitze(bild, x, y)
    else:
        sternspitze(bild, bx, 2, (255, 224, 80) if (f // 8) % 2 else (255, 250, 200))
    if tanzt:
        herzchen(bild, 33, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)

"""Die Maus soll den Schnee fegen, doch statt des Besens erwischt sie den Schneebesen aus der Küche, sie rührt und rührt, da wird der Schnee ganz steif und wächst zu einem Berg aus Schlagsahne. Der Bär mit dem richtigen Besen staunt, sie setzt oben eine Kirsche darauf, und er wirft den Besen weg und holt einen Löffel."""
import math

from szene import szene
from _beiwerk import ausruf, baer
from _buehne import draussen, huepft, scheibe, weich
from _figurinen import bogen
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft

NAME = "schneebesen"
TITEL = "Der Schneebesen"
MODELL = "Opus 5.6"

HIMMEL = (70, 136, 226)
SAHNE, SAHNE_D, STAHL, GRIFF = (255, 250, 232), (255, 206, 186), (52, 38, 130), (240, 60, 90)
KOMMT, FEGT, RUEHRT, VOLL, KIRSCHE, WIRFT, LOEFFEL, ISST, ENDE = 4, 30, 56, 134, 146, 168, 186, 200, 254
BX = 35                                                 # Mitte des Sahnebergs


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def schneebesen(b, x, y, neigung=0):
    """Schneebesen, Kopf unten bei (x, y): 5 breit, mit Griff 10 hoch."""
    x, y = round(x), round(y)
    for dy, spalten in ((0, (-1, 0, 1)), (-1, (-2, 0, 2)), (-2, (-2, 0, 2)), (-3, (-2, 0, 2)), (-4, (-1, 0, 1)), (-5, (0,))):
        for dx in spalten:
            b.setze(x + dx + round(-neigung * dy / 5), y + dy, STAHL)
    for dy in (-6, -7, -8, -9):
        b.setze(x + round(-neigung * dy / 5), y + dy, GRIFF)


def besen(b, x, y, s=0):
    """Reisigbesen, Borsten unten bei (x, y)."""
    x, y = round(x), round(y)
    for k in range(3):
        b.rechteck(x - 1 - (k > 0), y - 2 + k, 3 + 2 * (k > 0), 1, (255, 214, 90) if k < 2 else (230, 160, 50))
    b.linie(x, y - 3, x + s, y - 10, (190, 120, 80))


def berg(b, h, biss):
    """Sahneberg in vier Wülsten mit h Zeilen; biss = wie viele Löffel rechts schon fehlen."""
    n = round(h)
    for k in range(n):                                  # k = 0 unten
        wulst, z = divmod(k, 3)
        halb = (10, 7, 4, 1)[min(3, wulst)] - (z == 2)
        if n < 6:
            halb = round(halb * (0.5 + n / 12))
        b.rechteck(BX - halb, 13 - k, 2 * halb + 1, 1, SAHNE)
        if z == 0:
            b.rechteck(BX - halb + 2, 13 - k, 2 * halb - 1, 1, SAHNE_D)
    for q in range(biss):
        scheibe(b, BX + 10 - 1.5 * q, 11 - 1.6 * q, 2.6, HIMMEL)


def extra(bild, f, leer):
    h = 9 * weich(f, RUEHRT + 10, VOLL)
    biss = sum(f >= ISST + 9 + 14 * k for k in range(3))
    berg(bild, h, biss)
    # die Maus fegt, dann rührt sie
    if f < VOLL + 6:
        x = -8 + 32 * weich(f, KOMMT, FEGT)
        if f < KOMMT + 24:
            wx, neig = x + 5, 0
        elif f < RUEHRT:                                # so geht das Fegen nicht
            wx, neig = x + 6 + 2 * math.sin((f - FEGT) * 0.35), 0
        else:                                           # aber rühren!
            x = 24 - 5 * weich(f, RUEHRT + 8, VOLL - 30)
            wx, neig = x + 6 + 1.6 * math.cos(f * 0.45), 1.2 * math.sin(f * 0.45)
        schneebesen(bild, wx, 13, neig)
        maus(bild, x, 13 - (1 if RUEHRT <= f and (f // 3) % 2 else 0), f)
        if RUEHRT <= f < VOLL:                          # es spritzt
            for k in range(4):
                u = (f + 3 * k) % 12
                bild.setze(BX + (k - 1.5) * (2 + u * 0.7), 11 - h * 0.8 - u * 0.6 + u * u * 0.07, SAHNE)
    else:                                               # sie bringt die Kirsche
        x = 19
        maus(bild, x, 13 - (huepft(f, 2, 9) if f > WIRFT and f < 246 else 0), f)
        if f < KIRSCHE:
            kx, ky = 19, 7
        else:
            kx, ky = bogen((f - KIRSCHE) / 12, 19, 7, BX, 4, 2)
        bild.rechteck(round(kx) - 1, max(1, round(ky) - 1), 3, 2, (230, 20, 60))
        bild.setze(round(kx) - 1, max(1, round(ky) - 1), (255, 150, 160))
        bild.setze(round(kx) + 1, max(0, round(ky) - 2), (80, 210, 90))
    # der Bär mit dem richtigen Besen
    x = 74 - 20 * weich(f, KOMMT, FEGT)
    staunt = VOLL - 30 <= f < WIRFT
    isst = f >= ISST
    baer(bild, x + (0 if not isst else -2 * weich(f, ISST - 8, ISST)), 13 - (1 if isst and (f // 5) % 2 else 0), f, froh=isst, schreck=staunt)
    if f < WIRFT:
        s = 2 * math.sin(f * 0.3) if f < VOLL - 34 else 0
        besen(bild, x - 8 + s, 13)
    elif f < WIRFT + 16:                                # der Besen fliegt davon
        u = f - WIRFT
        besen(bild, 46 + 1.7 * u, 13 - 1.3 * u + 0.03 * u * u, 3)
    if f >= LOEFFEL:                                    # ein großer Löffel
        q = (f - ISST) % 14 / 14 if isst and biss < 3 else 0
        lx = 47 - 3 * math.sin(q * math.pi) if isst else 47
        ly = 9 + (1 if q else 0)
        bild.rechteck(round(lx) - 1, ly - 1, 3, 3, (255, 224, 110))
        bild.linie(round(lx) + 2, ly, round(lx) + 4, ly + 1, (255, 224, 110))
        if isst and 0.5 < q:
            bild.rechteck(round(lx) - 1, ly - 1, 3, 2, SAHNE)
    if VOLL - 24 <= f < VOLL - 4:
        ausruf(bild, 61, 1)
    if f >= ISST + 6:
        herzen(bild, f, ISST + 6, ((18, 3), (60, 3)), farbe=(255, 90, 140))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

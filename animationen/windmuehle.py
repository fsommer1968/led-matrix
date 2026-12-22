"""Die alte Windmühle steht still, und die Maus pustet vergeblich, da kommt eine dicke Wolke und bläst die Backen auf, die Flügel drehen sich schneller und schneller und werden zum bunten Feuerrad. Um Mitternacht hebt die ganze Mühle ab und fliegt mit der winkenden Maus davon."""
import math

from szene import szene
from _beiwerk import herz, tropfen
from _buehne import draussen, scheibe, weich
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import zu
from _strahlen import strahlen

NAME = "windmuehle"
TITEL = "Die fliegende Windmühle"
MODELL = "Opus 5.6"

NACHT = (20, 26, 96)
STEIN, STEIN_D, KAPPE = (104, 124, 206), (70, 86, 168), (112, 52, 130)
BUNT = ((255, 60, 80), (255, 200, 40), (70, 210, 100), (80, 160, 255), (220, 90, 255))
MX, NABE = 39, 5                                        # Mühle und Achse
PUSTET, MUEDE, WOLKE, BLAEST, HINEIN, BUNT_AB, HEBT, FORT, ENDE = 18, 48, 56, 78, 96, 116, 164, 182, 254


def winkel(f):
    """Die Flügel stehen, rucken ein wenig und drehen dann immer schneller."""
    a = 0.0
    if PUSTET <= f < MUEDE:
        a += 0.12 * max(0, math.sin((f - PUSTET) * 0.4))
    if f >= BLAEST:
        u = f - BLAEST
        a += 0.0022 * u * u if u < 90 else 17.8 + 0.4 * (u - 90)
    return a


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for b in (bild, leer):
        for x, y in ((25, 2), (57, 3), (61, 9)):
            b.setze(x, y, (180, 190, 240))
    for t, x, y, c in ((HEBT, 24, 5, 0), (HEBT + 16, 10, 4, 3), (HEBT + 34, 30, 5, 1), (HEBT + 52, 50, 5, 4), (HEBT + 58, 16, 6, 2)):
        strahlen(bild, f, t, x, y, ((255, 250, 210), BUNT[c]), 5, NACHT, 28)


def muehle(b, f, x, y):
    """Mühle mit der Mitte x; y = um so viele Zeilen gehoben."""
    x = round(x)
    for k in range(9):
        h = 3 + k // 3
        b.rechteck(x - h, 5 + k - y, 2 * h + 1, 1, STEIN)
        b.rechteck(x + h - 1, 5 + k - y, 2, 1, STEIN_D)
    b.rechteck(x - 3, 4 - y, 7, 1, KAPPE)
    b.rechteck(x - 2, 3 - y, 5, 1, KAPPE)
    b.rechteck(x - 1, 2 - y, 3, 1, KAPPE)
    b.rechteck(x - 2, 10 - y, 5, 4, (50, 30, 80))        # die Tür
    drin = f >= HINEIN + 14
    if drin:                                            # die Maus schaut heraus und winkt
        kopf = ["a...a", "bbbbb", "bkbkb", ".bab."]
        if zu(f, 30, 4):
            kopf[2] = "bbbbb"
        mal(b, x + 0.5, 13 - y, kopf, {"a": (255, 130, 165), "b": (196, 200, 226), "k": (16, 12, 30)})
        if f >= HEBT and (f // 5) % 2:
            b.rechteck(x + 3, 10 - y, 2, 2, (196, 200, 226))
    a = winkel(f)
    cy = NABE - y
    if f < BUNT_AB:
        for k in range(4):                              # vier Flügel mit Segeltuch
            w = a + k * math.pi / 2
            for q in range(1, 6):
                px, py = x + q * math.cos(w), cy + q * math.sin(w)
                if q > 1:
                    b.setze(px - 1.1 * math.sin(w), py + 1.1 * math.cos(w), (255, 244, 214))
                b.setze(px, py, (222, 140, 70))
    else:                                               # ein buntes Feuerrad
        for py in range(-6, 7):
            for px in range(-6, 7):
                r = math.hypot(px, py)
                if r > 5.4 or r < 1:
                    continue
                w = (math.atan2(py, px) - a * 0.5) / (math.pi / 2) % 4
                if w % 1 < 0.6:
                    b.setze(x + px, cy + py, BUNT[(0, 1, 2, 3)[int(w)]])
        for k in range(5):                              # Funken fliegen davon
            u = (f + 3 * k) % 12
            w = k * 2.4 + (f // 12) * 1.3
            b.setze(x + (5 + u * 0.8) * math.cos(w), cy + (5 + u * 0.8) * math.sin(w), BUNT[k])
    b.setze(x, cy, (255, 255, 255))


def wolke(b, f, x, y, blaest):
    """Dicke Wolke mit Gesicht, schaut nach rechts."""
    c, d = (240, 243, 255), (176, 188, 232)
    for dx, dy, r in ((-6, 1, 3), (-2, -1, 3.6), (3, 0, 3.6), (6, 2, 2.4), (0, 2, 3)):
        scheibe(b, x + dx, y + dy, r, c)
    b.rechteck(round(x) - 7, y + 5, 14, 1, d)
    k = (40, 50, 110)
    if zu(f, 40, 12) or blaest:
        b.rechteck(round(x), y - 1, 2, 1, k)
        b.rechteck(round(x) + 5, y - 1, 2, 1, k)
    else:
        b.rechteck(round(x) + 1, y - 2, 1, 2, k)
        b.rechteck(round(x) + 5, y - 2, 1, 2, k)
    if blaest:                                          # dicke Backen
        scheibe(b, x + 5, y + 2, 2.2, (255, 190, 205))
        b.rechteck(round(x) + 8, y + 1, 1, 2, k)
    else:
        b.rechteck(round(x) + 2, y + 2, 4, 1, k)


def extra(bild, f, leer):
    hoch, x = 0, MX
    if f >= HEBT:
        hoch = round(2 * weich(f, HEBT, FORT))
        x = MX + ((f // 2) % 2 if f < HEBT + 12 else 0)
        if f >= FORT:
            p = (f - FORT) / (ENDE - 16 - FORT)
            x = MX + 36 * p * p
            hoch = 2 + round(5 * p * p * p)
    muehle(bild, f, x, hoch)
    if HEBT <= f < FORT + 6:                            # Schnee wirbelt unter ihr auf
        for k in range(6):
            u = (f + 5 * k) % 14
            s = 1 if k % 2 else -1
            bild.setze(MX + s * (4 + u), 13 - (u * (14 - u)) // 16, (235, 240, 255))
    # die Wolke
    if f >= WOLKE:
        wx = -12 + 24 * weich(f, WOLKE, BLAEST - 4)
        blaest = BLAEST <= f < HEBT - 10
        wolke(bild, f, wx - (1 if blaest and (f // 3) % 2 else 0), 5 + (f // 20) % 2, blaest)
        if blaest:
            for k in range(3):
                u = ((f * 2 + 11 * k) % 33) / 33
                bild.rechteck(round(wx + 10 + 14 * u), round(6 + (k - 1) * 3 * u + 0.6), 3, 1, (205, 225, 255))
    # die Maus unten
    if f < HINEIN + 14:
        if f < HINEIN:
            mx = -5 + 29 * weich(f, 0, PUSTET) - 4 * weich(f, MUEDE, MUEDE + 8)
        else:
            mx = 20 + (MX - 20) * (f - HINEIN) / 14
        pustet = PUSTET <= f < MUEDE and (f // 8) % 3 > 0
        geht = f < PUSTET or f >= HINEIN
        maus(bild, mx + (1 if pustet else 0), 13 - ((f // 3) % 2 if geht else 0), f, zu_=pustet)
        if pustet:
            for k in range(2):
                u = (f + 4 * k) % 8
                bild.rechteck(round(mx) + 5 + u, 11 - k * 2, 2, 1, (205, 225, 255))
        if MUEDE <= f < WOLKE + 14:
            tropfen(bild, f, round(mx) + 3, 7)
    if f >= FORT + 10:
        herz(bild, 24, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 226)

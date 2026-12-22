"""Die Maus tippt einen Dominostein an, einer nach dem anderen fällt um, und der letzte stößt eine Kugel an. Die rollt auf eine Wippe, die schleudert einen Ball gegen die Glocke, und mit dem Ton platzt über allem ein buntes Feuerwerk."""
import math

from szene import eff, szene
from _buehne import draussen, weich
from _form import strich
from _stell import bluete, stell

NAME = "kettenreaktion"
TITEL = "Die Kettenreaktion"
MODELL = "Opus 5.6"

HIMMEL = (16, 24, 92)
BRETT, BRETT_D = (190, 120, 60), (120, 70, 35)
STEINE = [(255, 70, 80), (255, 160, 40), (255, 225, 60), (90, 220, 110), (80, 170, 255), (200, 110, 255)]
KUGEL, KUGEL_H, BALL = (240, 40, 70), (255, 170, 180), (255, 230, 90)
GOLD, GOLD_H = (255, 180, 40), (255, 235, 140)
BY = 9                                                  # Oberkante des Regals
SX, ABSTAND = 13, 4                                     # erster Stein und Abstand
TIPPT, FALL, STOSS, KANTE, WIPPT, KLINGT, FREUT, ENDE = 24, 7, 75, 95, 102, 118, 124, 196
WX, WIPPE = 49, 12                                      # Mitte der Wippe, Höhe des Auflagers
GX = 57                                                 # die Glocke


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for b in (bild, leer):
        b.rechteck(0, BY, 41, 1, BRETT)
        for x in (3, 36):
            b.rechteck(x, BY + 1, 2, 4, BRETT_D)
        b.rechteck(GX - 6, 0, 13, 1, BRETT)             # Galgen für die Glocke


def steine(bild, f):
    for n, c in enumerate(STEINE):
        t = TIPPT + 6 + n * FALL
        x = SX + ABSTAND * n
        p = min(1, max(0, (f - t) / 10))
        letzter = n == len(STEINE) - 1
        w = (1.25 if letzter else 0.95) * p * p         # jeder lehnt sich an den nächsten
        for k in range(5):
            bild.rechteck(round(x + k * math.sin(w)), round(BY - 1 - k * math.cos(w)), 2, 1, c)


def kugel(bild, f):
    """Rollt über das Regal, fällt auf die Wippe und bleibt dort liegen."""
    x0 = 37
    if f < STOSS:
        x, y = x0, BY - 2
    elif f < KANTE:
        x, y = x0 + 6 * ((f - STOSS) / (KANTE - STOSS)) ** 1.6, BY - 2
    elif f < WIPPT:
        p = (f - KANTE) / (WIPPT - KANTE)
        x, y = 43 + 1.5 * p, BY - 2 + 1.5 * p * p
    else:
        p = weich(f, WIPPT, WIPPT + 5)
        x, y = 44.5, BY - 0.5 + 2.6 * p
    x, y = round(x), round(y)
    bild.rechteck(x - 1, y - 1, 3, 3, KUGEL)
    dreh = (f // 4) % 4 if STOSS <= f < WIPPT else 0
    dx, dy = ((-1, -1), (1, -1), (1, 1), (-1, 1))[dreh]
    bild.setze(x + dx, y + dy, KUGEL_H)


def wippe(bild, f):
    p = weich(f, WIPPT, WIPPT + 5)
    h = 1.6 - 3.2 * p                                   # links oben → links unten
    strich(bild, [(WX - 6, WIPPE - h), (WX + 6, WIPPE + h)], (230, 235, 250))
    bild.rechteck(WX - 1, 13, 3, 1, (110, 200, 255))
    bild.setze(WX, 12, (110, 200, 255))


def ball(bild, f):
    if f < WIPPT + 3:
        x, y = WX + 6, 12
    elif f < KLINGT:
        p = (f - WIPPT - 3) / (KLINGT - WIPPT - 3)
        x, y = WX + 6 - 1.5 * p, 10 - 5 * math.sin(math.pi / 2 * p)
    else:                                               # prallt ab und hüpft im Schnee aus
        u = f - KLINGT
        x = WX + 4 - 0.12 * min(u, 30)
        y = 5 + 0.09 * u * u if u < 10 else 13 - 3 * abs(math.sin((u - 10) * 0.25)) * max(0, 1 - (u - 10) / 40)
        y = min(13, y)
    bild.rechteck(round(x), round(y) - 1, 2, 2, BALL)


def glocke(bild, f):
    w = 0
    if f >= KLINGT:
        u = f - KLINGT
        w = 0.55 * math.sin(u * 0.42) * max(0.35, 1 - u / 70)
    c, s = math.cos(w), math.sin(w)
    breit = {1: 1.0, 2: 1.6, 3: 1.8, 4: 2.2, 5: 3.4}
    for y in range(1, 8):
        for x in range(GX - 7, GX + 7):
            dx, dy = x - GX, y - 0.4
            v, u = dx * s + dy * c, dx * c - dy * s
            halb = breit.get(round(v), 0)
            if halb and abs(u) <= halb:
                bild.setze(x, y, GOLD_H if u < -0.8 and v < 5 else GOLD)
    bild.setze(GX + 6 * math.sin(w * 1.5), 6.6, (190, 110, 20))
    if f >= KLINGT and (f // 5) % 2 and f < KLINGT + 60:
        for sx in (-6, 5):
            bild.setze(GX + sx, 4, GOLD_H)
            bild.setze(GX + sx, 6, GOLD_H)


def maus(bild, f):
    x, y, h = 5, BY - 1, "steht"
    if TIPPT <= f < TIPPT + 10:                         # stups
        x = 5 + 3 * math.sin(math.pi * (f - TIPPT) / 10)
    elif TIPPT + 10 <= f < KLINGT:                      # gespannt schaut sie zu
        y -= 1 if (f // 12) % 2 else 0
    elif f >= FREUT:
        y -= round(2 * abs(math.sin((f - FREUT) * 0.26)))
    stell(bild, "maeuschen", x, y, h, 0)


def extra(bild, f, leer):
    for t, x, y, c in ((KLINGT + 2, 24, 4, (255, 90, 120)), (KLINGT + 12, 38, 4, (255, 225, 80)), (KLINGT + 28, 20, 4, (90, 230, 255)), (KLINGT + 40, 34, 4, (190, 130, 255))):
        bluete(bild, f, t, x, y, c, HIMMEL, 5)
    steine(bild, f)
    wippe(bild, f)
    kugel(bild, f)
    glocke(bild, f)
    ball(bild, f)
    maus(bild, f)


bilder = szene("kammer", [], [eff("note", KLINGT + 4, 18, 45, 5), eff("herz", FREUT + 14, 28, 14, 5)], ende=ENDE, hinten=hinten, extra=extra)

"""Das Wägelchen der Maus hat Räder aus Eiswürfeln, und bei jeder Umdrehung rumpelt es und wirft sie in die Höhe. Doch bei jedem Rumpeln splittert eine Ecke ab, und auf einmal sind die Räder rund, und sie saust davon wie der Wind."""
import math

from szene import szene
from _beiwerk import herz
from _buehne import draussen, scheibe, weich
from _figurinen import bogen
from _flohmarkt import strecke, tanne
from _gestalten import maus
from _raffen import gerafft
from _schelme import fahrtwind
from _spielkiste import vieleck

NAME = "eckige_raeder"
TITEL = "Räder aus Eiswürfeln"
MODELL = "Opus 5.6"

HIMMEL = (34, 70, 170)
EIS, EIS_H, EIS_D = (170, 226, 255), (240, 252, 255), (90, 160, 226)
WAGEN, WAGEN_H = (240, 70, 80), (255, 170, 90)
LOS, RUND, ENDE = 22, 172, 254
R = 3.0
# wann welche Ecke abspringt (vorn und hinten zugleich)
ECKEN = (70, 96, 122, 148)


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def tempo(f):
    if f < LOS:
        return 0.0
    if f < RUND:
        return 0.5 * weich(f, LOS, LOS + 16) + 0.25 * weich(f, 70, RUND)
    return 0.75 + 1.1 * weich(f, RUND, RUND + 26)


WEG = [0.0]
for _t in range(ENDE + 1):
    WEG.append(WEG[-1] + tempo(_t))


def punkte(f, w):
    """Umriss des Rades um (0, 0): ein Würfel, dem nach und nach die Ecken fehlen, zuletzt ein Kreis."""
    if f >= RUND:
        return [(R * math.cos(k * math.pi / 8), R * math.sin(k * math.pi / 8)) for k in range(16)]
    ab = sum(f >= t for t in ECKEN)
    liste = []
    for k in range(4):
        a = w + math.pi / 4 + k * math.pi / 2
        if k < ab:                                      # Ecke fehlt: zwei stumpfe Punkte
            liste += [(R * 1.02 * math.cos(a - 0.36), R * 1.02 * math.sin(a - 0.36)), (R * 1.02 * math.cos(a + 0.36), R * 1.02 * math.sin(a + 0.36))]
        else:
            liste.append((R * 1.38 * math.cos(a), R * 1.38 * math.sin(a)))
    return liste


def hoehe(f, w):
    """So hoch liegt die Achse über dem Boden."""
    return max(y for _, y in punkte(f, w))


def rad(b, x, y, f, w):
    if f >= RUND:
        y = 10
        scheibe(b, x, y, 3.2, EIS)
    else:
        vieleck(b, [(x + px, y + py) for px, py in punkte(f, w)], EIS)
    a = w + 0.4
    for q in (1.2, 2.2):                                # Glanzstrich dreht sich mit
        b.setze(x + q * math.cos(a), y + q * math.sin(a), EIS_H)
    b.setze(x + 2.2 * math.cos(a + math.pi), y + 2.2 * math.sin(a + math.pi), EIS_D)
    b.setze(x, y, (60, 80, 160))


def extra(bild, f, leer):
    s = WEG[f]
    strecke(bild, s * 0.6, [(8 + 21 * k, lambda b, x, k=k: tanne(b, x, 13, (30, 100, 160) if k % 2 else (26, 90, 150))) for k in range(16)])
    w = s / R
    x = 27 + 9 * weich(f, RUND, RUND + 40)
    h1, h2 = hoehe(f, w), hoehe(f, w)
    y1, y2 = 13.4 - h1, 13.4 - h2
    mitte = (y1 + y2) / 2
    boden = round(mitte) - 1                            # Unterkante des Kastens
    # die Maus hüpft im Wagen mit
    my = boden - 2 - (round(1.6 * max(0, math.sin(4 * w - 1.2))) if LOS + 8 < f < RUND - 10 else 0)
    maus(bild, x + 1, my, f, zu_=LOS + 10 < f < RUND - 10 and math.sin(4 * w) > 0.5)
    # der Wagen
    bild.rechteck(round(x) - 9, boden - 2, 19, 1, WAGEN_H)
    bild.rechteck(round(x) - 9, boden - 1, 19, 2, WAGEN)
    rad(bild, round(x) - 7, y1, f, w)
    rad(bild, round(x) + 7, y2, f, w)
    # Splitter
    for t in ECKEN:
        u = f - t
        if 0 <= u < 16:
            for rx in (-7, 7):
                for k in range(3):
                    sx, sy = bogen(u / 15, x + rx, 12, x + rx - 7 - 3 * k, 13, 3 + k)
                    bild.setze(sx, sy, EIS_H)
                    if k == 1:
                        bild.setze(sx + 1, sy, EIS)
    if f >= RUND + 8:
        fahrtwind(bild, f, round(x) - 13, 5, 3, 9)
        herz(bild, round(x) + 14, 1 + (f // 9) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)

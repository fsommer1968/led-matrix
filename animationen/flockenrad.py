"""Eine riesige Schneeflocke schwebt vom Himmel und bleibt aufrecht im Schnee stehen, und drei Mäuse klettern auf ihre Arme. Der Fuchs gibt ihr einen Schubs, und sie dreht sich mit allen als Riesenrad."""
import math

from szene import eff, szene
from _buehne import draussen, weich
from _form import strich
from _stell import platzer, stell, zu

NAME = "flockenrad"
TITEL = "Das Flockenrad"
MODELL = "Opus 5.6"

HIMMEL = (14, 22, 92)
EIS, EIS_H, EIS_D = (150, 215, 255), (255, 255, 255), (80, 140, 225)
CX, CY, R = 38, 8, 5.8
FAELLT, STEHT, STAUNEN, STEIGT, SITZT, SCHUBS, DREHT, FREUT, ENDE = 4, 44, 52, 72, 116, 126, 132, 150, 238
MUETZEN = [(255, 50, 70), (255, 215, 60), (90, 230, 120)]
START = [52, 58, 61]


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)


def winkel(f):
    if f < STEHT:
        return 0.02 * (STEHT - f)
    if f < DREHT:
        return 0.0
    u = f - DREHT                                       # langsam anfahren, dann gleichmäßig
    return 0.0011 * u * u if u < 30 else 0.99 + 0.066 * (u - 30)


def mitte(f):
    y = -10 + (CY + 10) * weich(f, FAELLT, STEHT) if f < STEHT else CY
    return CX + (2.5 * math.sin((STEHT - f) * 0.13) if f < STEHT else 0), y


def flocke(bild, f):
    x, y = mitte(f)
    w = winkel(f)
    for k in range(6):
        a = w + k * math.pi / 3
        dx, dy = math.sin(a), -math.cos(a)
        strich(bild, [(x, y), (x + R * dx, y + R * dy)], EIS)
        for s in (-1, 1):                               # die kleinen Seitenzweige
            b = a + s * 0.95
            bild.setze(x + 3.4 * dx + 1.6 * math.sin(b), y + 3.4 * dy - 1.6 * math.cos(b), EIS_D)
        bild.setze(x + R * dx, y + R * dy, EIS_H)
    bild.rechteck(round(x) - 1, round(y) - 1, 3, 3, EIS_H)
    bild.setze(x, y, EIS_D)


def maeuschen(bild, x, y, n, f, links=True):
    """Winzige Maus, Mitte bei x, Füße auf y: Mütze, Kopf, Bauch und Schwänzchen."""
    x, y = round(x), round(y)
    s = -1 if links else 1
    bild.rechteck(x - 1, y - 3, 3, 1, MUETZEN[n])
    bild.rechteck(x - 1, y - 2, 3, 2, (190, 190, 205))
    bild.rechteck(x - 1, y, 3, 1, (150, 150, 170))
    bild.setze(x + s, y - 2, (15, 15, 25) if not zu(f, 30 + 7 * n) else (150, 150, 170))
    bild.setze(x + 2 * s, y - 1, (255, 120, 150))
    bild.setze(x - 2 * s, y, (255, 120, 150))


def sitz(f, n):
    """Sitzplatz der Maus n am Ende eines Arms."""
    a = winkel(f) + (1 + 2 * n) * math.pi / 3
    x, y = mitte(f)
    return x + R * math.sin(a), min(13, y - R * math.cos(a) + 1.2)


def maeuse(bild, f):
    for n in range(3):
        t = STEIGT + 14 * n
        if f < t:
            x = START[n] + 14 * (1 - weich(f, STAUNEN - 8 + 3 * n, STAUNEN + 12 + 3 * n))
            y = 13 - (1 if f < STAUNEN + 12 + 3 * n and (f // 3) % 2 else 0)
            maeuschen(bild, x, y, n, f)
        else:
            p = min(1, (f - t) / 13)
            zx, zy = sitz(f, n)
            maeuschen(bild, START[n] + (zx - START[n]) * p, 13 + (zy - 13) * p - (20 * p * (1 - p) if p < 1 else 0), n, f, f < SITZT or n != 1)


def fuchs(bild, f):
    if f < STAUNEN - 10:
        return
    if f < SCHUBS - 14:
        x, h = -12 + 24 * weich(f, STAUNEN - 10, STAUNEN + 26), "geht" if f < STAUNEN + 26 else "steht"
    elif f < SCHUBS:                                    # er nimmt Anlauf
        x, h = 12 + 8 * weich(f, SCHUBS - 10, SCHUBS), "geht"
    elif f < SCHUBS + 10:
        x, h = 20, "steht"
    else:
        x = 20 - 9 * weich(f, SCHUBS + 10, SCHUBS + 24)
        h = "geht" if f < SCHUBS + 24 else "sitzt"
    y = 13 - (1 if f >= FREUT and (f // 9) % 2 else 0)
    stell(bild, "fuchs", x, y, h, f // 5)


def extra(bild, f, leer):
    fuchs(bild, f)
    flocke(bild, f)
    maeuse(bild, f)
    bild.rechteck(CX - 3, 14, 7, 1, (225, 232, 250))
    platzer(bild, f, STEHT, CX, 13, EIS_H, 7, 9)
    platzer(bild, f, SCHUBS, 29, 8, EIS_H, 4, 7)


bilder = szene("kammer", [], [eff("ausruf", STAUNEN - 2, 16, 51, 3), eff("herz", FREUT + 4, 30, 14, 3), eff("herz", FREUT + 46, 30, 56, 4)], ende=ENDE, hinten=hinten, extra=extra)

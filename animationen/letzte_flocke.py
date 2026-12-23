"""Auf der Bank im Schnee sitzt das Schwein, dann kommt der kleine Bär dazu und zuletzt der dicke Elefant, und die Bank biegt sich und knarrt, doch sie hält. Alle atmen auf, da schwebt eine einzige winzige Schneeflocke herab und setzt sich dazu, und krach, bricht die Bank mitten entzwei."""
import math

from szene import szene
from _allerlei import schwein
from _buehne import draussen, weich
from _fundus import elefant
from _figurinen import bogen
from _raffen import gerafft
from _sammelsurium import baerchen

NAME = "letzte_flocke"
TITEL = "Die letzte Flocke"
MODELL = "Opus 5.6"

HIMMEL = (24, 42, 104)
X0, X1 = 5, 59                                          # die Bank
HOLZ, HOLZ_D = (236, 150, 84), (160, 90, 60)
SX, BX, EX = 30, 15, 48                                 # Schwein, Bär, Elefant
BKOMMT, BSITZT, EKOMMT, ESITZT, RUHE, FAELLT, LANDET, KRACH, ENDE = 18, 48, 56, 94, 128, 136, 186, 196, 254
FX = 21.5                                               # hier setzt sich die Flocke hin


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL, boden=15)


def biegung(f):
    """So tief hängt die Mitte der Bank."""
    return 1.0 * weich(f, BSITZT, BSITZT + 6) + 1.0 * weich(f, ESITZT, ESITZT + 8)


def tief(x, b):
    return b * (1 - ((x - 32) / 27) ** 2)


def flocke(b, x, y, f=0):
    x, y = round(x), round(y)
    c = (255, 255, 255)
    for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
        b.setze(x + dx, y + dy, c if (dx, dy) != (0, 0) else (170, 220, 255))


def extra(bild, f, leer):
    kaputt = f >= KRACH
    b = biegung(f)
    knarrt = ESITZT <= f < ESITZT + 26 or BSITZT <= f < BSITZT + 8
    zittert = (f // 2) % 2 if knarrt else 0
    bild.rechteck(X0 + 1, 12, 2, 3, HOLZ_D)
    bild.rechteck(X1 - 2, 12, 2, 3, HOLZ_D)
    if not kaputt:
        for x in range(X0, X1 + 1):
            y = 11 + round(tief(x, b))
            bild.setze(x, y, HOLZ)
            bild.setze(x, y + 1, HOLZ_D)
        if knarrt and (f // 4) % 2:                     # es knarrt in der Mitte
            for dx, dy in ((0, 2), (-2, 2), (2, 2)):
                bild.setze(40 + dx, 5 + dy, (255, 230, 120))
    else:                                               # zwei Hälften liegen schräg im Schnee
        for x in range(X0, X1 + 1):
            if 20 <= x <= 23:                           # genau unter der Flocke ist sie durchgebrochen
                continue
            y = 11 + round(3 * ((x - X0) / 14 if x < 20 else (X1 - x) / 35))
            bild.setze(x, y, HOLZ)
            if y < 14:
                bild.setze(x, y + 1, HOLZ_D)
    fall = min(1, (f - KRACH) / 5) if kaputt else 0
    auf = 0
    if kaputt and f < KRACH + 14:
        auf = round(2 * math.sin(math.pi * min(1, max(0, (f - KRACH - 5) / 9))))
    froh = f >= KRACH + 26
    schaut = LANDET - 40 < f < KRACH

    def fuss(x):
        if kaputt:
            return round(10 + tief(x, b) + (14 - 10 - tief(x, b)) * fall) - auf
        return 10 + round(tief(x, b))
    # das Schwein
    schwein(bild, SX, fuss(SX), f, links=FAELLT <= f < KRACH, zu_=froh and (f // 9) % 2 or KRACH <= f < KRACH + 10)
    # der kleine Bär
    if f < BSITZT:
        p = f - (BSITZT - 12)
        if p < 0:
            x, y = -6 + 7 * min(1, max(0, (f - BKOMMT) / (BSITZT - 12 - BKOMMT))), 14
        else:
            x, y = bogen(p / 12, 1, 14, BX, 10, 3)
        baerchen(bild, x, y, f, geht=p < 0)
    else:
        baerchen(bild, BX, fuss(BX), f, froh=froh, staunt=knarrt and f >= ESITZT or KRACH <= f < KRACH + 24 or LANDET <= f < KRACH)
    # der Elefant kommt von rechts und setzt sich ganz vorsichtig
    if f < ESITZT:
        p = (f - (ESITZT - 10)) / 10
        if p < 0:
            x, y = 74 - 18 * weich(f, EKOMMT, ESITZT - 10), 14
        else:
            x, y = 56 - (56 - EX) * p, 14 - 4 * min(1, 1.4 * p)
        if x < 73:
            elefant(bild, x, round(max(10, y)), f, [(0, 0), (0, 2), (0, 5)], links=True, geht=p < 0)
    else:
        elefant(bild, EX, fuss(EX), f, [(0, 0), (-1, 2), (0, 4)], links=True, froh=froh, zu_=RUHE - 10 <= f < RUHE or KRACH <= f < KRACH + 10)
    # die Flocke
    if FAELLT <= f < LANDET:
        p = (f - FAELLT) / (LANDET - FAELLT)
        flocke(bild, FX + 1.6 * math.sin(p * 11) * (1 - p), 1 + (9 + tief(FX, b) - 1) * p)
    elif LANDET <= f < KRACH:
        flocke(bild, FX, 9 + round(tief(FX, b)) + 0)
    elif kaputt:
        flocke(bild, FX, 13 - auf)
    # Schneestaub beim Krach
    if kaputt and f < KRACH + 14:
        u = f - KRACH
        for k in range(10):
            s = -1 if k % 2 else 1
            bild.setze(FX + s * (2 + u * 1.2 + 2 * (k // 2)), 12 - (k % 5) - u // 4, (236, 242, 255))
        for k in range(5):
            bild.setze(FX + (k - 2) * (1 + u * 0.5), 10 - u * 0.6 + 0.07 * u * u + (k % 2), HOLZ)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)

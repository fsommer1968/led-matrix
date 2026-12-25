"""Auf dem langen Ast liegt dick der Schnee, und daneben hält der kleine Bär sein Schläfchen. Der Ast hält und hält, da setzt sich ganz außen ein winziger Spatz darauf. Das ist zu viel, der Ast biegt sich langsam, der ganze Schnee rutscht herunter, und aus dem Haufen schauen nur noch zwei Augen heraus."""
import math

from szene import szene
from _fundgrube import baerliegt
from _gestalten import huepft
from _krabbelkiste import ruck
from _krimskrams import wegpunkt
from _kramkiste import winternacht
from _raffen import gerafft
from _sammelkiste import huegel
from _setzkasten import herzchen
from _wunderkammer import schaubaer, spatz
from _zettelkasten import schlafz

NAME = "nur_ein_spatz"
TITEL = "Nur ein kleiner Spatz"
MODELL = "Opus 5.6"

KOMMT, SITZT, BIEGT, TIEF, LEER, SCHNELLT, AUGEN, RAUS, ENDE = 42, 70, 84, 124, 156, 160, 172, 206, 264
X0, X1, BAER = 6, 43, 54                                # Ast von der Rinde bis zur Spitze, Schlafplatz
HOLZ, HOLZ_D, SCHNEE, SCHATTEN = (176, 108, 72), (126, 74, 56), (250, 252, 255), (176, 196, 244)


def hinten(bild, f, leer):
    winternacht(bild, leer, ((12, 2), (24, 1)))
    for b in (bild, leer):                              # der Stamm links
        b.rechteck(0, 0, 6, 14, HOLZ_D)
        b.rechteck(1, 0, 2, 14, HOLZ)
        b.rechteck(0, 13, 8, 1, SCHNEE)


def extra(bild, f, leer):
    sinkt = wegpunkt(f, ((BIEGT, 0), (TIEF, 4), (SCHNELLT, 4), (SCHNELLT + 4, 0)))
    if f >= SCHNELLT + 4:
        sinkt = 1.6 * ruck(f - SCHNELLT - 4, 1.0, 5.0, 30)

    def ast(x):
        return 7 + sinkt * ((x - X0) / (X1 - X0)) ** 1.6

    # der Schnee rutscht langsam an der Spitze herunter
    rutscht = wegpunkt(f, ((TIEF - 14, 0), (LEER, X1 - X0 + 3)))
    for x in range(X0, X1 + 1):
        y = round(ast(x))
        bild.rechteck(x, y, 1, 2 if x < X1 - 2 else 1, HOLZ)
        if x >= X0 + 1 + rutscht and f < SCHNELLT:
            bild.rechteck(x, y - 2, 1, 2, SCHNEE)
    # der Bär schläft, dann liegt der Haufen auf ihm
    hoch = wegpunkt(f, ((TIEF - 4, 0), (LEER + 2, 7)))
    if f < RAUS:
        if hoch < 5.5:
            baerliegt(bild, BAER, 13, f)
        if hoch > 0.5:
            huegel(bild, BAER - 9, BAER + 9, hoch, SCHNEE, SCHNEE)
            bild.rechteck(BAER - 8, 13, 17, 1, SCHATTEN)
        if f >= AUGEN:                                  # zwei Augen gehen auf
            zu = f % 26 in (0, 1, 2) or f < AUGEN + 5
            bild.rechteck(BAER - 4, 9, 9, 3, (190, 114, 54))    # ein Stück vom braunen Gesicht
            bild.rechteck(BAER - 1, 11, 3, 1, (245, 208, 155))
            for s in (-1, 1):
                bild.rechteck(BAER + 2 * s + (s > 0) - (s < 0), 10 if zu else 9, 1, 1 if zu else 2, (24, 14, 34))
    else:                                               # er lacht und hat eine Schneehaube auf
        for s in (-1, 1):
            huegel(bild, BAER + s * 7 - 3, BAER + s * 7 + 3, 2, SCHNEE, SCHNEE)
        schaubaer(bild, BAER, 13, f, blick=2 if f < RAUS + 14 else 0, froh=f >= RAUS + 14, haube=3 if f < RAUS + 40 else 2)
    if TIEF - 8 <= f < LEER:                            # Brocken fallen von der Spitze
        for k in range(3):
            u = (f + 5 * k) % 15
            bild.rechteck(X1 + 1 + u // 2 + 2 * k, round(ast(X1)) - 1 + u // 4, 2, 2, SCHNEE)
    if f < KOMMT - 4 or SITZT <= f < TIEF - 16:
        schlafz(bild, f, 56, 4)
    # der Spatz
    if KOMMT <= f < SITZT:
        p = (f - KOMMT) / (SITZT - KOMMT)
        spatz(bild, 70 - 30 * p, round(1 + 3 * math.sin(p * math.pi) * (1 - p) + 3 * p), f, links=True, fliegt=True)
    elif SITZT <= f < SCHNELLT:
        spatz(bild, 40, round(ast(40)) - (3 if rutscht < 34 else 1), f, links=True)
    elif SCHNELLT <= f < RAUS + 14:                     # er flattert auf und schaut nach
        p = min(1, (f - SCHNELLT) / 10)
        spatz(bild, 38, round(9 - 4 * p + math.sin(f / 4)), f, fliegt=True)
    elif f >= RAUS + 14:
        spatz(bild, 32, 6 - huepft(f, 1, 9), f, froh=True)
    if f >= RAUS + 18:
        herzchen(bild, 43, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 206)

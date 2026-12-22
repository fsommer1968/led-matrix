"""Bunte Pakete fallen wie Bausteine auf den großen Schlitten und passen genau ineinander, nur ganz oben bleibt eine lange Lücke, das nächste Paket ist zu dick dafür und purzelt herunter. Da legt sich der Kater der Länge nach hinein und schnurrt, und nun kann der Schlitten losfahren."""
import math

from szene import szene
from _beiwerk import frage, herz
from _buehne import draussen, weich
from _figurinen import bogen, paket
from _form import glanz, mal
from _raffen import gerafft
from _stell import stell
from _tiere import rentier
from _zutaten import ORANGE

NAME = "schlittentetris"
TITEL = "Der Kater passt genau"
MODELL = "Opus 5.6"

NACHT = (20, 28, 92)
X0 = 7                                                  # linke Kante der Ladung, Feld 3×3
ROT, ROT_D, GOLD = (226, 40, 56), (150, 24, 44), (255, 205, 70)
# Felder (Spalte, Zeile von unten), Farbe, erstes Bild, Spalten, um die der Stein beim Fallen noch rückt
STEINE = ((((4, 0), (5, 0), (6, 0), (7, 0)), (240, 60, 70), 8, 2),
          (((0, 0), (1, 0), (2, 0), (0, 1)), (60, 130, 255), 26, 2),
          (((8, 0), (9, 0), (10, 0), (8, 1)), (50, 200, 90), 44, -2),
          (((1, 1), (2, 1), (3, 1), (3, 0)), (255, 200, 40), 62, 1),
          (((9, 1), (10, 1), (11, 1), (11, 0)), (190, 90, 250), 80, -1))
TAKT = 3
DICK, RUTSCHT, FORT, KATER, LIEGT, BLITZ, ZIEHT, ENDE = 100, 122, 142, 146, 172, 178, 200, 254
LIEGEKATER = ["o..o........", "oooo........", "ozozoooooooo", "oooooodoodoo", "oowwoodoodoo"]
KF = {"o": (255, 140, 40), "z": (110, 44, 20), "d": (214, 96, 20), "w": (255, 240, 220)}


def feld(bild, x, y, farbe):
    bild.rechteck(x, y, 3, 3, farbe)
    if farbe != (255, 255, 255):
        bild.rechteck(x, y + 2, 3, 1, tuple(c * 3 // 4 for c in farbe))


def stein(bild, zellen, farbe, dx, dy):
    for c, r in zellen:
        feld(bild, X0 + 3 * c + dx, 9 - 3 * r + dy, farbe)


def schlitten(bild, dx):
    bild.rechteck(X0 - 2 + dx, 12, 41, 1, ROT)
    bild.rechteck(X0 - 3 + dx, 8, 2, 5, ROT)
    bild.rechteck(X0 + 37 + dx, 10, 2, 3, ROT)
    bild.rechteck(X0 + 38 + dx, 8, 2, 2, ROT)
    bild.rechteck(X0 - 1 + dx, 13, 40, 1, GOLD)
    bild.setze(X0 + 39 + dx, 12, GOLD)
    for x in (3, 18, 33):
        bild.setze(X0 + x + dx, 13, ROT_D)


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for b in (bild, leer):
        for x, y in ((22, 1), (61, 4)):
            b.setze(x, y, (170, 180, 230))


def extra(bild, f, leer):
    weg = 62 * weich(f, ZIEHT, ENDE + 6)
    dx = round(weg)
    trab = f >= ZIEHT
    # das Rentier wartet und zieht am Ende los
    rentier(bild, 56 + dx, 13 - (1 if trab and (f // 6) % 2 else 0), f, links=False, geht=trab, zu_=BLITZ <= f < BLITZ + 8)
    bild.linie(X0 + 40 + dx, 10, 51 + dx, 9, (255, 225, 140))
    schlitten(bild, dx)
    fertig = []
    for zellen, farbe, t, rueck in STEINE:
        if f < t:
            continue
        s = (f - t) // TAKT
        if s >= 6:
            fertig.append((zellen, farbe))
            continue
        seit = rueck * 3 * max(0, 3 - s) / 3
        stein(bild, zellen, farbe, round(seit / 3) * 3, -3 * (6 - s))
    blitzt = BLITZ <= f < BLITZ + 12 and (f // 3) % 2 == 0
    for zellen, farbe in fertig:
        for c, r in zellen:
            feld(bild, X0 + 3 * c + dx, 9 - 3 * r, (255, 255, 255) if blitzt and r else farbe)
    # das dicke Paket passt nicht in die Lücke
    if DICK <= f < FORT:
        if f < RUTSCHT:
            y = min(5, -3 + 3 * ((f - DICK) // TAKT))
            x = X0 + 18 + ((f // 2) % 2 if DICK + 12 <= f < DICK + 18 else 0)
        else:
            p = (f - RUTSCHT) / (FORT - RUTSCHT)
            x = X0 + 18 - 36 * p
            y = 5 - round(1.6 * abs(math.sin(p * 9)))
        paket(bild, x, y, 16, 4, (255, 120, 200), (255, 255, 255))
        if DICK + 10 <= f < RUTSCHT + 4:
            frage(bild, 50, 0)
    # der Kater springt hinauf und legt sich in die Lücke
    if KATER <= f < LIEGT:
        p = (f - KATER) / (LIEGT - KATER)
        if p < 0.6:
            x, y = bogen(p / 0.6, -8, 9, 12, 5, 4)
            stell(bild, "kater", x, y, "springt", 0, farben=ORANGE)
        else:
            x = 12 + (X0 + 18 - 12) * (p - 0.6) / 0.4
            stell(bild, "kater", x, 5, "geht", f // 4, farben=ORANGE)
    elif f >= LIEGT:
        z = list(LIEGEKATER)
        if blitzt:
            z[2:] = ["w" * 12] * 3
        mal(bild, X0 + 18 + dx, 8, z, KF)
    if f >= BLITZ + 10:
        herz(bild, X0 + 28 + dx, 1 + (f // 10) % 2)
    if BLITZ <= f < BLITZ + 16:
        for x, y in ((X0 + 3, 3), (X0 + 32, 3)):
            glanz(bild, 0 if (f // 4) % 2 else 9, x, y)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 214)

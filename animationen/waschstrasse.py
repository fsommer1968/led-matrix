"""Am Neujahrsmorgen ist der kleine Elefant von oben bis unten voll Konfetti, da stapft er in die Waschstraße, und die großen bunten Bürsten drehen sich, und der Schaum fliegt. Blitzblank kommt er wieder heraus, da muss er niesen, und aus dem Rüssel fliegt noch eine ganze Ladung Konfetti, und er ist so bunt wie zuvor und die Maus dazu."""
import math
import random

from szene import szene
from _beiwerk import ausruf
from _buehne import draussen, scheibe, weich
from _gestalten import maus
from _raffen import gerafft
from _spielkiste import elefantchen

NAME = "waschstrasse"
TITEL = "Der Elefant in der Waschstraße"
MODELL = "Opus 5.6"

HIMMEL = (72, 48, 116)
L, R = 16, 36                                           # Pfosten der Waschstraße
WARTET, FAEHRT, STEHT, KITZELT, NIEST, ENDE = 36, 52, 146, 160, 180, 254
KONFETTI = ((255, 80, 100), (255, 220, 60), (110, 230, 120), (240, 110, 255), (255, 150, 40))
MX = 59
_z = random.Random(5)
FLECK = [(-5 + _z.randrange(9), 1 + _z.randrange(6), KONFETTI[_k % 5]) for _k in range(14)]
BODEN = [(1 + _k * 3 % 14, KONFETTI[_k % 5]) for _k in range(6)]
# Konfetti aus dem Rüssel: Richtung, Schwung, Farbe
WOLKE = [(-9 + _k * 1.25, 2.0 + _z.random() * 1.0, KONFETTI[_k % 5], _k % 3) for _k in range(20)]


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        for x, c in BODEN:                              # Konfetti vom Fest liegt noch im Schnee
            b.setze(x, 14, c)


def elefant_x(f):
    if f < WARTET:
        return -8 + 16 * weich(f, 0, WARTET - 4)
    return 8 + 37 * weich(f, FAEHRT, STEHT)


def buerste(b, x, f, farbe, hell, halb):
    """Stehende Rollbürste: schräge Streifen laufen nach unten."""
    for y in range(2, 14):
        w = halb + ((y + f // 2) % 3 == 0)
        for dx in range(-w, w + 1):
            c = hell if (dx + y - f // 2) % 4 == 0 else farbe
            b.setze(x + dx, y, c)


def extra(bild, f, leer):
    x = elefant_x(f)
    drin = L - 2 < x < R + 2
    laeuft = 4 < f < WARTET - 4 or FAEHRT + 4 <= f < STEHT - 4
    sauber = weich(x, L + 4, R - 2)
    an = FAEHRT - 12 <= f < STEHT - 8
    g = f if an else 0
    kitzelt = KITZELT <= f < NIEST
    niest = NIEST <= f < NIEST + 24
    y = 13 - ((f // 5) % 2 if laeuft else 0)
    bild.rechteck(L, 1, R - L + 1, 13, (34, 64, 150))
    if an:
        buerste(bild, (L + R) // 2, f, (255, 110, 170), (255, 190, 215), 2)
    ruck = -1 if kitzelt and (f // 5) % 2 else 0
    elefantchen(bild, x + ruck, y, f, froh=f >= NIEST + 34, zu_=drin or niest, ruessel=kitzelt or niest or f >= NIEST and (f // 16) % 2)
    if niest or kitzelt and f >= NIEST - 6:             # zugekniffene Augen, damit man sieht, wo vorn ist
        bild.rechteck(round(x) + 1 + ruck, y - 5, 3, 1, (24, 20, 60))
    if sauber < 1:                                      # das Konfetti wird von vorn nach hinten abgebürstet
        for dx, dy, c in FLECK:
            if sauber == 0 or dx < 5 - 11 * sauber:
                bild.setze(round(x) + dx, y - dy, c)
    elif f < NIEST and (f // 6) % 2:                    # er blitzt vor Sauberkeit
        dx, dy = ((-4, -5), (1, -7), (-1, -3))[(f // 12) % 3]
        for q, p in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            bild.setze(round(x) + dx + q, y + dy + p, (255, 255, 255))
    if f >= NIEST + 22:                                 # nun ist er wieder bunt
        for k, (dx, dy, c) in enumerate(FLECK):
            if f >= NIEST + 22 + k:
                bild.setze(round(x) + dx, y - dy, c)
    # die Maus wartet auf ihn
    schreck = KITZELT + 8 <= f < NIEST + 20
    maus(bild, MX, 13 - (1 if NIEST <= f < NIEST + 4 else 0), f, links=True, zu_=f >= NIEST + 26 and (f // 12) % 2 == 0)
    if f >= NIEST + 22:
        for dx, dy, c in ((-2, 9, 0), (1, 10, 1), (0, 12, 2), (2, 11, 3), (-1, 11, 4)):
            bild.setze(MX + dx, dy, KONFETTI[c])
    if schreck and f < NIEST:
        ausruf(bild, MX, 1)
    # vordere Bürsten, Schaum und Portal
    buerste(bild, L + 4, g, (70, 150, 255), (180, 220, 255), 1)
    buerste(bild, R - 4, g, (255, 200, 60), (255, 240, 170), 1)
    if an:
        for k in range(8):
            u = (f + 11 * k) % 33
            sx = L + 2 + (k * 7) % 17 + 1.2 * math.sin(u / 4 + k)
            scheibe(bild, sx, 12 - u * 0.3, 1.2 if u < 24 else 0.5, (245, 250, 255))
    bild.rechteck(L - 1, 1, 2, 13, (240, 70, 90))
    bild.rechteck(R, 1, 2, 13, (240, 70, 90))
    bild.rechteck(L - 1, 0, R - L + 3, 2, (240, 70, 90))
    for k in range(4):
        c = (255, 240, 150) if (f // 8 + k) % 2 else (255, 150, 140)
        bild.rechteck(L + 2 + 5 * k, 0, 2, 1, c)
    # hatschi: das Konfetti fliegt aus dem Rüssel hoch und regnet auf beide herab
    if f >= NIEST:
        rx, ry = x + 6, 5
        for vx, vy, c, spaet in WOLKE:
            u = f - NIEST - spaet * 3
            if u >= 0:
                px = rx + vx * (1 - math.exp(-u / 14))
                py = ry - vy * 2.4 * (1 - math.exp(-u / 6)) + 0.0085 * u * u
                if py < 13.4:
                    bild.setze(px, max(0, py), c)
                else:
                    bild.setze(px, 14, c)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 180)

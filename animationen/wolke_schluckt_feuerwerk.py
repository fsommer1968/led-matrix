"""Gerade will das Feuerwerk losgehen, da schiebt sich eine dicke Wolke davor, und man sieht nichts mehr. Die Raketen platzen in ihrem Bauch, und sie leuchtet rot und grün und golden, und es kitzelt sie. Da fängt sie an zu schneien, lauter bunten Schnee, und Bär und Maus stehen in einem bunten Garten."""
import math

from szene import szene
from _buehne import scheibe
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _kramkiste import winternacht
from _raffen import gerafft
from _setzkasten import aufstieg, herzchen
from _strahlen import strahlen
from _wunderkammer import schaubaer

NAME = "wolke_schluckt_feuerwerk"
TITEL = "Bunter Schnee"
MODELL = "Opus 5.6"

HIMMEL = (14, 22, 84)
KOMMT, DAVOR, START, SCHNEIT, VOLL, ENDE = 34, 68, (80, 104, 128), 158, 226, 282
FARBEN = ((255, 80, 100), (80, 226, 120), (255, 214, 60), (255, 130, 220), (90, 190, 255))
WEISS = (240, 244, 255)
MX, BX = 57, 7


def misch(a, b, p):
    return tuple(round(u + (v - u) * p) for u, v in zip(a, b))


def grosse_wolke(b, x, c, f, augen, lacht):
    """Breite Wolke mit Gesicht, 33 breit und 9 hoch."""
    for dx, y, r in ((-12, 5, 3.4), (12, 5, 3.4), (-6, 3, 3.6), (5, 3, 3.6), (0, 4, 4.2), (-9, 5, 3.4), (9, 5, 3.4)):
        scheibe(b, x + dx, y, r, c)
    b.rechteck(round(x) - 12, 4, 25, 4, c)
    b.rechteck(round(x) - 3, 0, 7, 4, c)
    b.rechteck(round(x) - 13, 8, 27, 1, misch(c, (90, 110, 190), 0.4))
    k = (60, 40, 110)
    for s in (-1, 1):
        ex = round(x) + 4 * s
        if augen == "zu":
            b.rechteck(ex - 1, 3, 3, 1, k)
            b.setze(ex - 2, 4, k)                       # lachende Bögen
            b.setze(ex + 2, 4, k)
        else:
            b.rechteck(ex, 2, 2 if augen == "weit" else 1, 3 if augen == "weit" else 2, k)
    if lacht:
        b.rechteck(round(x) - 2, 5, 5, 1, (200, 40, 90))
        b.rechteck(round(x) - 1, 6, 3, 1, (255, 120, 150))
    else:
        b.rechteck(round(x) - 1, 6, 3, 1, k)


def hinten(bild, f, leer):
    winternacht(bild, leer, ((4, 3), (60, 2)))
    strahlen(bild, f, 20, 32, 5, ((255, 250, 210), FARBEN[0]), 5, HIMMEL, 26)
    aufstieg(bild, f - 8, 32, 5, 13, 12)
    for t, x in zip(START, (23, 41, 23)):               # sie steigen auf und verschwinden in der Wolke
        aufstieg(bild, f - t, x, 4, 13, 12)


def extra(bild, f, leer):
    # die Wolke: nach jeder Rakete leuchtet ihr Bauch in einer anderen Farbe
    c, zeigt = WEISS, "auf"
    for k, t in enumerate(START):
        u = f - t - 12
        if 0 <= u < 24:
            c = misch(WEISS, FARBEN[k], 1 if u < 12 else round((1 - (u - 12) / 12) * 4) / 4)
            zeigt = "weit" if u < 12 else "zu"
    schneit = f >= SCHNEIT
    if schneit:
        zeigt = "zu" if (f // 14) % 2 else "auf"
    x = wegpunkt(f, ((KOMMT, 84), (DAVOR, 32)))
    kitzelt = (1 if (f // 2) % 2 else -1) if SCHNEIT - 14 <= f < SCHNEIT + 10 else 0
    if f >= KOMMT:
        grosse_wolke(bild, x + kitzelt, c, f, zeigt, schneit or f >= SCHNEIT - 14)
        for t, sx, k in zip(START, (23, 41, 23), range(3)):     # drinnen platzt es
            if t + 12 <= f < t + 24:
                strahlen(bild, f, t + 12, sx, 4, ((255, 255, 240), (255, 246, 200)), 3, None, 14)
    # bunter Schnee fällt und bleibt liegen
    if schneit:
        for k in range(12):
            sx = 15 + (k * 13) % 35
            u = (f - SCHNEIT + 5 * k) * 0.32
            y = 9 + u % 6
            if f - SCHNEIT > 2 * k:
                bild.rechteck(sx, round(y), 2, 1, FARBEN[k % 5])
        hoch = min(1, (f - SCHNEIT - 8) / (VOLL - SCHNEIT))
        for k in range(16):                             # lauter bunte Häufchen
            hx = 4 * k
            h = round(max(0, hoch * 1.4 - 0.4 * ((k * 5) % 7) / 7) * 2)
            if h > 0:
                bild.rechteck(hx, 14, 4, 1, FARBEN[(k * 2) % 5])
                if h > 1:
                    bild.rechteck(hx + 1, 13, 2, 1, FARBEN[(k * 2) % 5])
    froh = f >= SCHNEIT + 14
    traurig = DAVOR - 6 <= f < START[0]
    schaubaer(bild, BX, 13 - (huepft(f, 2, 9) if froh or 24 <= f < 44 else 0), f, blick=0 if froh else 1, froh=froh, zu_=traurig)
    maus(bild, MX, 13 - (huepft(f + 4, 2, 9) if froh or 24 <= f < 44 else 0), f, links=True, schal=(255, 90, 110), zu_=traurig)
    if f >= VOLL:
        herzchen(bild, 14, 0 + (f // 10) % 2)
        herzchen(bild, 50, 0 + (f // 10 + 1) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

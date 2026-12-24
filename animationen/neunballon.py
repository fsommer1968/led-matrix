"""Dem riesigen Christbaum fehlt der Stern, und die Maus kommt nicht hinauf. Da zieht sie an der großen 9 auf dem Türchen, und die bläst sich auf und ist ein blauer Luftballon an einer Schnur, und er trägt die Maus an allen Lichtern vorbei hinauf, bis sie den Stern auf die Spitze steckt."""
import math

from szene import szene
from _buehne import scheibe, weich
from _figurinen import stern, zittern
from _gestalten import maus
from _raffen import gerafft
from _schwenk import Blick
from _setzkasten import NACHT, SCHATTEN, SCHNEE, herzchen, sternenfeld, wird
from _stell import mischen

NAME = "neunballon"
TITEL = "Die Neun hebt ab"
MODELL = "Opus 5.6"

NEUN = ["..yyyyy..", ".yyyyyyy.", "yyy...yyy", "yy.....yy", "yyy...yyy", ".yyyyyyyy", "..yyyy.yy", ".......yy", "......yy.", "...yyyy.."]
FB = {"y": (255, 214, 60)}
STERNE = sternenfeld(26, -38, 12)
GRUEN, KANTE, STAMM = (0, 128, 74), (0, 170, 96), (190, 116, 76)
BX, SPITZE = 47, -30                                    # Baum: Mitte und Zeile der Spitze
TX = 12                                                 # Mitte der Neun auf dem Türchen
LICHT = ((255, 80, 90), (255, 220, 70), (90, 200, 255), (255, 130, 220), (255, 150, 60))
HOCH, RUNTER, GEHT, ZIEHT, GROSS, STEIGT, OBEN, STECKT, ENDE = 10, 44, 62, 80, 118, 122, 200, 206, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, NACHT)


def halb(y):
    """Halbe Breite des Baums in der Zeile y: fünf Stufen, die nach unten breiter werden."""
    n = y - SPITZE
    return round(n * 0.26 + (n % 9) * 0.42)


def welt(b, f):
    for x, y in STERNE:                                 # ruhige Sterne in der ganzen Höhe
        b.setze(x, y, (190, 200, 250))
    b.rechteck(BX - 1, 11, 4, 3, STAMM)
    for y in range(SPITZE, 12):
        h = halb(y)
        b.rechteck(BX - h, y, 2 * h + 1, 1, GRUEN)
        if (y - SPITZE) % 9 == 8 or y == 11:
            b.rechteck(BX - h, y, 2 * h + 1, 1, KANTE)
    for n in range(4, 40, 4):                           # Lichter in schrägen Reihen
        y = SPITZE + n
        for k, dx in enumerate(range(-halb(y) + 2, halb(y) - 1, 5)):
            c = LICHT[(k + n // 4) % 5]
            b.setze(BX + dx, y + k % 2, c if (f // 9 + k + n) % 4 else (255, 255, 255))
    b.rechteck(0, 14, 64, 1, SCHNEE)
    b.rechteck(0, 15, 64, 1, SCHATTEN)
    b.rechteck(1, 1, 22, 13, (255, 190, 80))
    b.rechteck(2, 2, 20, 12, (206, 36, 62))


def extra(bild, f, leer):
    # der Blick fährt zur kahlen Spitze und wieder herunter, später folgt er dem Ballon
    hoch = weich(f, HOCH, HOCH + 18) * (1 - weich(f, RUNTER - 6, GEHT - 2))
    steigt = 35 * weich(f, STEIGT, OBEN)
    dy = -36 * hoch if f < STEIGT else -36 * weich(f, STEIGT, OBEN)
    b = Blick(bild, 0, dy)
    welt(b, f)
    # die Maus holt sich die Neun
    x = 29 - 6 * weich(f, GEHT, ZIEHT - 2)
    if f >= STEIGT:                                     # hinauf und oben hinüber zur Spitze
        x = 23 + 9 * weich(f, STEIGT + 26, OBEN)
    y = 13 - steigt
    p = weich(f, ZIEHT + 14, GROSS)
    if f < ZIEHT + 14:                                  # erst rutscht die ganze Neun zu ihr herüber
        wird(b, TX - 0.5 + 15 * weich(f, ZIEHT, ZIEHT + 14), 12, NEUN, NEUN, FB, 0)
    else:                                               # aus dem Kringel wird der Ballon, aus dem Schwanz die Schnur
        kx = x + 4
        ky = 5 - p if f < STEIGT else y - 9
        wackelt = zittern(f) if ZIEHT + 4 <= f < GROSS else 0
        r = 3.3
        farbe = mischen(FB["y"], (80, 184, 255), round(min(1, p * 1.5) * 5) / 5)
        for k in range(6, 10):                          # Schnur bis zur Pfote
            b.setze(kx + round(math.sin(k * 0.9 + f * 0.1) * 0.7), ky + k - 2, (255, 236, 190))
        scheibe(b, kx + wackelt, ky, r, farbe)
        if p < 0.55:
            scheibe(b, kx + wackelt, ky, 1.8 * (1 - p * 1.8), (206, 36, 62))
        else:
            b.rechteck(round(kx) - 2, round(ky) - 2, 1, 2, (255, 190, 200))
            b.setze(kx, ky + r + 1, farbe)
    steckt = f >= STECKT
    links = GEHT <= f < STEIGT
    maus(b, x, y, f, links=links, zu_=f >= STECKT + 10 and (f // 10) % 3 == 0)
    # der Stern: erst neben der Maus im Schnee, dann trägt sie ihn, dann sitzt er oben
    if not steckt:
        stern(b, x + 7, y - 2)
    else:
        q = weich(f, STECKT, STECKT + 8)
        sx, sy = x + 7 + (BX - x - 7) * q, y - 2 + (SPITZE - 3 - y + 2) * q
        stern(b, sx, sy)
        if q >= 1:
            for k, (dx, dz) in enumerate(((5, 0), (4, 3), (-4, 3), (6, -2))):
                if (f // 5 + k) % 2:
                    b.setze(BX + dx, SPITZE - 3 + dz, (255, 236, 150))
    if f >= STECKT + 18:
        herzchen(bild, 57, 3 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 185)

"""Dem Weihnachtsmann ist sein Kakao viel zu dunkel, da schiebt der kleine Engel eine dicke Wolke herbei und drückt sie aus, bis der Kakao im Glas schön hell ist. Das letzte kleine Wölkchen plumpst als Sahnehaube obendrauf."""
import math

from basis import mischen
from szene import eff, szene
from _buehne import huepft, weich
from _form import oval
from _gesichter import muetze, santa
from _raffen import gerafft
from _stell import stell

NAME = "wolkenmilch"
TITEL = "Die Wolkenmilch"
MODELL = "Opus 5.6"

HIMMEL, TISCH, TISCH_D = (26, 34, 112), (150, 88, 44), (104, 56, 28)
DUNKEL, HELL, GLAS, MILCH = (96, 40, 14), (232, 176, 116), (150, 200, 250), (250, 252, 255)
WOLKE_D = (184, 200, 240)
SX, GX, OBEN = 11, 33, 8                                # Weihnachtsmann, Mitte und Rand des Glases
KOMMT, DRUECKT, TAKT, MAL, PLUMPS = 50, 78, 18, 5, 172
LAND, ENDE = 184, 250


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, TISCH)
        b.rechteck(0, 15, 64, 1, TISCH_D)
        for x, y in ((24, 2), (45, 11), (61, 5), (56, 12)):
            b.setze(x, y, (150, 160, 220))


def gedrueckt(f):
    """Wie oft schon gedrückt wurde und wie weit der jetzige Druck ist (0 bis 1)."""
    u = f - DRUECKT
    if u < 0:
        return 0, 0
    n = u // TAKT
    return (MAL, 0) if n >= MAL else (n, (u % TAKT) / TAKT)


def glas(bild, f):
    n, p = gedrueckt(f)
    hell = min(1, (n + p) / MAL)
    farbe = mischen(DUNKEL, HELL, round(hell * 5) / 5)
    voll = 10 - round(min(1, hell * 1.2))               # Zeile des Kakaospiegels
    bild.rechteck(GX - 6, voll, 13, 14 - voll, farbe)
    if n < MAL and p > 0.45:                            # helle Schlieren
        for k in range(3):
            bild.setze(GX - 3 + 3 * k + round(math.sin(f * 0.4 + k)), voll + 1 + k % 2, HELL)
    for x in (GX - 7, GX + 7):
        bild.rechteck(x, OBEN, 1, 6, GLAS)
    bild.rechteck(GX + 8, 9, 2, 1, GLAS)                # Henkel
    bild.rechteck(GX + 9, 9, 1, 4, GLAS)
    bild.rechteck(GX + 8, 12, 2, 1, GLAS)
    bild.rechteck(GX - 5, 11, 1, 2, mischen(farbe, MILCH, 0.5))


def wolke(bild, x, y, r, druck=0):
    """r = halbe Breite; beim Drücken wird sie schmaler und höher."""
    b = r * (1 - 0.3 * druck)
    if r > 4:
        for dx, h, d in ((-0.62, 1.4, 0.6), (0.62, 1.4, 0.6), (0, 2.2, 0)):
            oval(bild, x + dx * b, y + d, b * 0.45, h, MILCH)
        bild.rechteck(round(x - b * 0.8), round(y + 2), round(2 * b * 0.8), 1, WOLKE_D)
    else:
        oval(bild, x, y, 3, 1.4, MILCH)
        bild.rechteck(round(x) - 2, round(y) + 1, 4, 1, WOLKE_D)


def extra(bild, f, leer):
    # der Weihnachtsmann
    schmeckt_nicht = 18 <= f < 42
    dx = (1 if (f // 4) % 2 else -1) if schmeckt_nicht else 0
    froh = f >= LAND + 6
    hoch = huepft(f, 1, 9) if froh else 0
    santa(bild, SX + dx, 6 - hoch, f, "zu" if schmeckt_nicht else "froh" if froh else "weit" if KOMMT <= f < DRUECKT else "auf")
    muetze(bild, SX + dx, 6 - hoch, 13, 6, (225, 30, 45))
    glas(bild, f)
    n, p = gedrueckt(f)
    # die Wolke und der Engel
    r = 10 - 1.4 * (n + min(1, p * 1.6))
    druck = math.sin(math.pi * p) if n < MAL else 0
    if KOMMT <= f < PLUMPS:
        x = GX + 46 * (1 - weich(f, KOMMT, DRUECKT - 4))
        if n < MAL and 0.2 < p < 0.85:                  # die Milch strömt
            bild.rechteck(GX - 1, 4, 3, 6, MILCH)
            bild.rechteck(GX - 1, 4, 1, 5, WOLKE_D)
        wolke(bild, x, 2, r if f < PLUMPS - 12 else 3, druck)
        ex = x + r * (1 - 0.3 * druck) + 3
        engel = (max(ex, GX + 13), 7 + round(0.6 * math.sin(f * 0.3)))
    else:
        engel = (GX + 17, 8 + round(0.6 * math.sin(f * 0.3)) - (huepft(f, 2, 8) if f > LAND else 0))
    if f >= PLUMPS:                                     # Sahnehaube
        q = min(1, (f - PLUMPS) / (LAND - PLUMPS))
        y = 2 + 5 * q * q
        if q < 1:
            wolke(bild, GX, y, 3)
        else:
            platt = 1 if f < LAND + 5 else 0
            oval(bild, GX, 7, 6 + 0.4 * platt, 1.2, MILCH)
            oval(bild, GX, 6 + platt, 3, 1.2, MILCH)
            bild.rechteck(GX - 5, 8, 11, 1, WOLKE_D)
            bild.rechteck(GX, 4 + platt, 2, 1, (240, 40, 70))
            bild.setze(GX, 4 + platt, (255, 150, 160))
    if f >= KOMMT:
        stell(bild, "engel", engel[0], engel[1], "geht", f // 5, links=f < LAND)


bilder = gerafft(szene("kammer", [], [eff("herz", LAND + 12, 24, 23, 4), eff("herz", LAND + 26, 24, 56, 3)], ende=ENDE, hinten=hinten, extra=extra), 244)

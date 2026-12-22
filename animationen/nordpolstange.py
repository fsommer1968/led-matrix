"""Pinguin und Maus entdecken gleichzeitig den Nordpol mit der rot-weißen Stange und jubeln, da kommt der Eisbär und schleckt daran, denn sie ist eine Zuckerstange. Sie wird kürzer und kürzer, bis nur die goldene Kugel übrig ist, die setzt er sich auf den Kopf und ist nun selbst der Nordpol."""
import math

from szene import eff, szene
from _buehne import draussen, huepft, weich
from _figurinen import bogen, pinguin
from _gestalten import baer, maus
from _raffen import gerafft

NAME = "nordpolstange"
TITEL = "Die Nordpolstange"
MODELL = "Opus 5.6"

HIMMEL = (56, 108, 208)
WEISS_, ROT, GOLD_, GOLD_H, ZUNGE = (252, 252, 255), (240, 36, 58), (255, 205, 50), (255, 246, 180), (255, 110, 150)
EISBAER = {"b": (240, 244, 255), "o": (190, 208, 246), "n": (200, 214, 248)}
SX = 32
DA, KOMMT, BAER_DA, TAKT, SCHLECKE, AUF, ENDE = 44, 66, 92, 16, 6, 202, 254
FERTIG = BAER_DA + 6 + TAKT * SCHLECKE                  # 194


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for b in (bild, leer):
        for x, y in ((4, 2), (20, 1), (60, 2)):
            b.setze(x, y, (150, 190, 245))


def hoehe(f):
    """So viele Zeilen der Stange sind noch da."""
    h = 11
    for k in range(SCHLECKE):
        t = BAER_DA + 6 + TAKT * k
        h -= (2 if k < 5 else 1) * weich(f, t + 5, t + 9)
    return round(h)


def stange(bild, f, h):
    for y in range(h):
        for x in range(4):
            bild.setze(SX - 2 + x, 13 - y, ROT if ((x + y) // 2) % 2 else WEISS_)


def kugel(bild, x, y):
    x, y = round(x), round(y)
    bild.rechteck(x - 2, y - 2, 4, 4, GOLD_)
    bild.rechteck(x - 1, y - 2, 2, 1, GOLD_H)
    bild.setze(x - 2, y - 1, GOLD_H)


def extra(bild, f, leer):
    h = hoehe(f)
    if f < AUF:
        if h:
            stange(bild, f, h)
        wackelt = (f // 2) % 2 if any(5 <= (f - BAER_DA - 6) - TAKT * k < 9 for k in range(SCHLECKE)) else 0
        kugel(bild, SX + (wackelt if f > BAER_DA else 0), 12 - h if h else 12)
    # die beiden Entdecker kommen von links und rechts an
    p = weich(f, 4, DA)
    weicht = weich(f, KOMMT, BAER_DA - 6)
    jubel = DA <= f < KOMMT + 8 or f >= AUF + 22
    staunt = KOMMT + 8 <= f < AUF + 22
    px = -6 + 25 * p - 5 * weicht
    mx = 70 - 25 * p + 13 * weicht
    hoch = huepft(f, 2, 8) if jubel else (f // 4) % 2 if 0 < p < 1 or 0 < weicht < 1 else 0
    pinguin(bild, px, 13 - hoch, f, froh=jubel, geht=0 < p < 1)
    maus(bild, mx, 13 - (huepft(f + 4, 2, 8) if jubel else hoch), f, True, (255, 90, 120))
    if DA <= f < KOMMT + 14 or f >= AUF + 22:           # sie schwenken ihre Fähnchen
        w = (f // 6) % 2
        for x, c in ((round(px) + 5, (90, 220, 120)), (round(mx) - 5, (255, 225, 70))):
            bild.rechteck(x, 5 - w, 1, 6, (220, 200, 160))
            bild.rechteck(x + 1 if x < SX else x - 3, 5 - w, 3, 2, c)
    # der Eisbär: kommt von rechts, schleckt, setzt sich die Kugel auf
    if f >= KOMMT:
        q = weich(f, KOMMT, BAER_DA)
        x = 72 - 28 * q
        y = 13 - ((f // 4) % 2 if q < 1 else 0)
        u = f - BAER_DA - 6
        schleckt = 0 <= u < TAKT * SCHLECKE and 2 <= u % TAKT < 11
        if f >= FERTIG:
            x = 44 - 12 * weich(f, AUF + 2, AUF + 18)
        froh = f >= AUF + 20 or schleckt and u % TAKT > 6
        hoch = huepft(f, 1, 9) if f >= AUF + 30 else 0
        baer(bild, x, y - hoch, f, EISBAER, froh=froh)
        if schleckt:                                    # die Zunge reicht bis zum oberen Ende
            oben = max(1, 13 - h)
            zy = min(9, max(7, oben + 1))
            bild.rechteck(SX + 2, zy, 6, 1, ZUNGE)
            if zy > oben + 2 or True:
                bild.rechteck(SX + 2, min(zy, oben + 1), 1, abs(zy - oben - 1) + 1, ZUNGE)
        if f >= AUF:
            r = min(1, (f - AUF) / 16)
            kx, ky = bogen(r, SX, 12, x, 1, 0 if r >= 1 else 1.5)
            kugel(bild, kx if r < 1 else x + 0.5, max(2, ky) if r < 1 else 2 - hoch + 0)


bilder = gerafft(szene("kammer", [], [eff("ausruf", KOMMT + 14, 14, 40, 0), eff("herz", AUF + 34, 18, 44, 3)], ende=ENDE, hinten=hinten, extra=extra), 253)

"""Opa bekommt eine Zuckerstange als Spazierstock und bewundert den Christbaum, doch der Hund schleckt heimlich daran, der Stock wird kürzer und kürzer, und Opa geht immer gebückter. Bis er ganz unten ist und dem Hund genau in die Augen schaut, da stützt er sich eben auf den Hund, und beide sind froh."""
import math

from szene import szene
from _beiwerk import ausruf, frage, herz
from _buehne import scheibe, weich
from _form import strich
from _raffen import gerafft
from _stell import zimmer, zu
from _truhe import baumlicht, hund

NAME = "schrumpfstock"
TITEL = "Der Stock wird immer kürzer"
MODELL = "Opus 5.6"

WAND = (24, 66, 120)
HAUT, HAAR, JACKE, JACKE_D, HOSE, SCHUH = (245, 200, 165), (250, 250, 255), (50, 176, 96), (30, 120, 70), (120, 104, 190), (206, 130, 80)
ROT, WEISS = (240, 40, 60), (255, 255, 255)
BAUM = 56
# (Bild, ab dem geschleckt wird, Länge des Stocks danach)
SCHLECKT = ((58, 7), (98, 4), (138, 1))
DAUER, AUGE, STUETZT, GEHT, ENDE = 18, 160, 182, 200, 254


def laenge(f):
    n = 10.0
    for t, z in SCHLECKT:
        n += (z - n) * weich(f, t + 2, t + DAUER)
    return n


def stock(b, x, n):
    """Zuckerstange mit Griff; n Zeilen hoch, unten auf dem Boden."""
    n = round(n)
    for k in range(n):
        b.rechteck(x, 13 - k, 2, 1, ROT if (k // 2) % 2 == 0 else WEISS)
    if n > 2:                                           # der Griff biegt sich zu ihm hin
        b.rechteck(x - 2, 13 - n, 4, 1, WEISS)
        b.setze(x - 1, 13 - n, ROT)
        b.setze(x - 2, 14 - n, ROT)


def opa(b, x, beuge, f, hand, geht=False, auge="auf", froh=False):
    """Opa von der Seite, schaut nach rechts; beuge = Winkel des Rückens (0 = aufrecht)."""
    x = round(x)
    s, c = math.sin(beuge), math.cos(beuge)
    g = (f // 5) % 2 if geht else 0
    b.rechteck(x - 1 - g, 10, 2, 4, HOSE)
    b.rechteck(x + 1 + g, 10, 2, 4, HOSE)
    b.rechteck(x - 1 - g, 13, 3, 1, SCHUH)
    b.rechteck(x + 1 + g, 13, 3, 1, SCHUH)
    sx, sy = x + 5 * s, 9 - 5 * c + 1.4 * s             # Schulter
    for q in range(6):                                  # der Rücken
        px, py = x + (sx - x) * q / 5, 9 + (sy - 9) * q / 5
        b.rechteck(round(px) - 1, round(py), 4, 2, JACKE)
    b.rechteck(x - 1, 9, 4, 1, JACKE_D)
    kx, ky = round(sx + 1 + 2.2 * s), round(sy - 2.6 * c - 0.4 + 0.6 * s)
    scheibe(b, kx, ky, 2, HAUT)
    b.rechteck(kx - 2, ky - 2, 2, 3, HAAR)              # Haarkranz und Schnauzbart
    b.rechteck(kx - 1, ky - 2, 2, 1, HAAR)
    b.rechteck(kx + 1, ky + 1, 2, 1, HAAR)
    if not (zu(f, 50, 25) or froh and (f // 9) % 2):
        b.setze(kx + 1, ky, (30, 24, 60))
        if auge == "weit":
            b.setze(kx + 1, ky - 1, (30, 24, 60))
    strich(b, [(round(sx) + 1, round(sy) + 1), hand], JACKE_D)
    b.rechteck(round(hand[0]), round(hand[1]), 2, 1, HAUT)
    return kx, ky


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    for b in (bild, leer):
        b.rechteck(BAUM - 1, 1, 3, 1, (255, 215, 60))
        b.rechteck(BAUM, 0, 1, 3, (255, 215, 60))


def extra(bild, f, leer):
    baumlicht(bild, BAUM, 3, 12, f, voll=f >= GEHT)
    n = laenge(f)
    x = -8 + 26 * weich(f, 2, 30) if f < 40 else 18
    geht = f < 28
    if f < STUETZT:
        hand = (round(x) + 7, round(13 - n))
        beuge = min(1.35, max(0.05, (10 - n) * 0.16))
        stock(bild, round(x) + 8, n)
        erschrickt = any(t + DAUER <= f < t + DAUER + 14 for t, _n in SCHLECKT)
        opa(bild, x, beuge, f, hand, geht=geht, auge="weit" if erschrickt else "auf")
        if any(t + DAUER <= f < t + DAUER + 14 for t, _n in SCHLECKT[:2]):
            frage(bild, 11, 0)
        if AUGE <= f < STUETZT - 2:
            ausruf(bild, 24, 1)
    # der Hund
    leckt = any(t <= f < t + DAUER for t, _n in SCHLECKT)
    if f < STUETZT:
        hx = 72 - 36 * weich(f, 34, 54)
        for t, _n in SCHLECKT:                          # nach dem Schlecken tut er ganz unschuldig
            hx += 4 * weich(f, t + DAUER, t + DAUER + 6) * (1 - weich(f, t + 32, t + 39)) if t < SCHLECKT[2][0] else 0
        unschuldig = any(t + DAUER + 4 <= f < t + 34 for t, _n in SCHLECKT[:2])
        if unschuldig:
            hund(bild, hx, 13, f, sitzt=True)
        else:
            hund(bild, hx - (1 if leckt and (f // 3) % 2 else 0), 13, f, links=True, geht=34 < f < 54, schnuppert=leckt and n < 8, froh=f >= AUGE + 8)
            if leckt:
                bild.rechteck(round(hx) - 7, 9 if n < 8 else 8, 2, 1, (255, 100, 130))
    else:                                               # der Hund ist der neue Stock
        auf = weich(f, STUETZT, GEHT)
        weg = 10 * weich(f, GEHT + 4, ENDE - 12)
        ox = 18 + weg * 0.8
        hx = 32 - 2 * auf + weg * 0.8
        g = GEHT + 4 <= f < ENDE - 14
        hund(bild, hx, 13, f, geht=g, froh=True)
        opa(bild, ox, 1.35 * (1 - auf) + 0.12, f, (round(hx) - 4, 13 - round(5 * auf) - 1), geht=g, froh=True)
        herz(bild, round(hx) + 1, 0 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 222)

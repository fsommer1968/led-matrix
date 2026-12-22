"""Zwei Mäuse ziehen an beiden Enden einer dicken geringelten Raupe, jede will sie für sich, da klingt es auf einmal. Verdutzt schieben sie sie zusammen, und es klingt wieder, und bald spielen sie auf ihr wie auf einer Ziehharmonika, und die Raupe lacht mit."""
import math

from szene import eff, szene
from _buehne import scheibe, weich
from _stell import stell, zimmer

NAME = "raupenakkordeon"
TITEL = "Die Raupenharmonika"
MODELL = "Opus 5.6"

WAND = (52, 26, 96)
HELL, DUNKEL, PUNKT = (190, 235, 70), (40, 175, 80), (255, 120, 60)
KOPF, KOPF_H = (255, 200, 50), (255, 240, 140)
LICHT = [(255, 70, 70), (255, 215, 60), (80, 220, 120), (90, 190, 255)]
KOMMT, FASST, KLINGT, SCHIEBT, WACH, SPIELT, ENDE = 6, 34, 60, 76, 90, 104, 204
TAKT = 16


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (165, 95, 45), (105, 55, 28))
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 1, (30, 130, 65))          # Tannengrün mit vier Lichtern
        for k in range(4):
            b.rechteck(7 + 16 * k, 1, 2, 1, LICHT[k])


def laenge(f):
    """Halbe Länge der Raupe."""
    if f < FASST:
        return 12 + 0.6 * math.sin(f * 0.2)
    if f < KLINGT:
        return 12 + 6 * weich(f, FASST, KLINGT - 4) + (0.7 if (f // 3) % 2 else 0)
    if f < SCHIEBT:
        return 18
    if f < WACH:
        return 18 - 7 * weich(f, SCHIEBT, SCHIEBT + 10)
    if f < SPIELT:
        return 11
    return 14.5 - 3.5 * math.cos((f - SPIELT) * math.pi / TAKT)


def mitte(f):
    if FASST <= f < KLINGT - 6:                         # hin und her gezerrt
        return 32 + 3.2 * math.sin((f - FASST) * 0.33)
    return 32


def raupe(bild, f):
    h, m = laenge(f), mitte(f)
    n = 5                                               # Ringel
    links, rechts = m - h, m + h
    tanzt = f >= SPIELT
    for x in range(round(links), round(rechts) - 5):
        p = (x - links) / (rechts - 5 - links)
        k = min(n - 1, int(p * n))
        q = p * n - k
        rund = 1 if q < 0.16 or q > 0.84 else 0
        klein = 1 if k == 0 else 0
        y0 = 7 + rund + klein + (round(0.8 * math.sin(f * 0.4 + k)) if tanzt else 0)
        bild.rechteck(x, y0, 1, 14 - y0, HELL if k % 2 else DUNKEL)
    kx, ky = round(rechts) - 2, 9 - (1 if tanzt and (f // 8) % 2 else 0)
    scheibe(bild, kx, ky, 4, KOPF)                      # der Kopf
    bild.rechteck(kx - 2, ky - 4, 3, 1, KOPF_H)
    for s in (-2, 2):
        bild.rechteck(kx + s, ky - 6, 1, 2, DUNKEL)
        bild.setze(kx + s + (s // 2), ky - 7, PUNKT)
    if f < WACH:                                        # schläft noch
        bild.rechteck(kx - 3, ky, 2, 1, (110, 60, 20))
        bild.rechteck(kx + 1, ky, 2, 1, (110, 60, 20))
        bild.rechteck(kx - 1, ky + 2, 2, 1, (200, 90, 50))
    elif f < SPIELT:                                    # huch!
        for s in (-3, 1):
            bild.rechteck(kx + s, ky - 1, 2, 2, (255, 255, 255))
            bild.setze(kx + s + 1, ky, (20, 10, 30))
        bild.rechteck(kx - 1, ky + 2, 2, 1, (170, 30, 50))
    else:                                               # sie lacht
        for s in (-3, 1):
            bild.rechteck(kx + s, ky - 1, 2, 1, (20, 10, 30))
        bild.rechteck(kx - 2, ky + 1, 5, 1, (170, 30, 50))
        bild.rechteck(kx - 1, ky + 2, 3, 1, (255, 110, 120))


def maeuse(bild, f):
    h, m = laenge(f), mitte(f)
    for s in (-1, 1):
        ziel = m + s * (h + 4) + (2 if s > 0 else 0)
        if f < FASST:
            p = weich(f, KOMMT, FASST - 4)
            x = (32 + s * 40) + (ziel - 32 - s * 40) * p
            geht = 0 < p < 1
        else:
            x, geht = ziel, f < KLINGT
        hoch = 1 if geht and (f // 3) % 2 else 0
        if f >= SPIELT:
            hoch = 1 if (f // 8 + (s > 0)) % 2 else 0
        stell(bild, "maeuschen", x, 13 - hoch, "geht" if geht else "steht", f // 4, links=s > 0)
        if f >= FASST - 4:                              # die Pfote am Ringel
            bild.rechteck(round(x) + (3 if s < 0 else -5), 11 - hoch, 2, 1, (190, 192, 210))


NOTEN = [eff("note", SPIELT + 2 + 16 * k, 15, (24, 34, 20, 30, 26)[k], 2) for k in range(5)]


def extra(bild, f, leer):
    raupe(bild, f)
    maeuse(bild, f)


bilder = szene("kammer", [], [eff("note", KLINGT, 18, 32, 3), eff("frage", KLINGT + 6, 12, 10, 3), eff("frage", KLINGT + 6, 12, 55, 3), eff("note", SCHIEBT + 6, 16, 26, 3), *NOTEN], ende=ENDE, hinten=hinten, extra=extra)

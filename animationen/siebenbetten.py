"""Sieben kleine Betten stehen in einer Reihe, da kommt der müde Bär aus dem Schnee herein und legt sich quer über alle sieben. Die Wichtel kommen heim und kratzen sich am Kopf, dann klettert einer nach dem anderen auf seinen weichen Bauch, sie ziehen eine lange Decke hoch, und alle schnarchen mit."""
import math

from szene import szene
from _beiwerk import frage
from _buehne import scheibe, weich
from _form import mal, oval
from _kabinett import BSF, baerseit
from _raffen import gerafft
from _stell import zimmer, zu
from _zutaten import zett

NAME = "siebenbetten"
TITEL = "Sieben kleine Betten"
MODELL = "Opus 5.6"

WAND = (40, 60, 134)
FARBEN = ((240, 70, 90), (255, 200, 60), (90, 200, 110), (90, 180, 255), (250, 130, 210), (255, 150, 60), (170, 120, 240))
HOLZ, HOLZ_D, KISSEN = (206, 130, 80), (150, 88, 60), (255, 255, 255)
WICHT = ["..r.", ".rr.", "rrrr", "hkhk", "wwww"]
LIEGT = ["..r.", ".rr.", "rrrr", "hhhh"]
WF = {"r": (235, 45, 60), "h": (245, 200, 165), "k": (20, 15, 40), "w": (255, 255, 255)}
B0 = 4                                                  # linke Kante des ersten Betts, je acht breit
KOMMT, SPRINGT, LIEGT_, WICHTEL, DECKE, SCHNARCHT, ENDE = 14, 44, 56, 76, 176, 192, 254
MX = 36                                                 # Mitte des Bauchs


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (120, 84, 110), (84, 56, 90))


def betten(b, voll):
    for k, c in enumerate(FARBEN):
        x = B0 + 8 * k
        b.rechteck(x, 10, 1, 4, HOLZ)
        b.rechteck(x + 1, 12, 7, 1, HOLZ)
        b.setze(x + 7, 13, HOLZ_D)
        if not voll:
            b.rechteck(x + 1, 10, 2, 1, KISSEN)
        b.rechteck(x + 1, 11, 7, 1, c)
        b.rechteck(x + 3, 10 if not voll else 11, 5, 1, c)


def bauch(x, hebt):
    """Oberste Zeile des liegenden Bären an der Spalte x."""
    p = max(0, 1 - ((x - MX) / 19.5) ** 2)
    return 11 - 4.6 * math.sqrt(p) - hebt


def baer_liegt(b, f, hebt):
    fell = BSF["b"]
    for x in range(MX - 19, MX + 20):
        o = round(bauch(x, hebt))
        b.rechteck(x, o, 1, 12 - o, fell)
    oval(b, MX, 10, 12, 1.4, BSF["o"])                  # heller Bauch
    for x in (MX + 17, MX + 21):                        # die Füße
        b.rechteck(x, 7, 3, 5, fell)
        b.setze(x + 1, 8, BSF["o"])
    # der Kopf links auf dem Kissen
    b.rechteck(4, 9, 3, 3, KISSEN)
    scheibe(b, 12, 8, 4, fell)
    b.rechteck(8, 3, 3, 2, fell)
    b.rechteck(14, 3, 3, 2, fell)
    b.rechteck(9, 7, 2, 1, BSF["k"])
    b.rechteck(14, 7, 2, 1, BSF["k"])
    b.rechteck(11, 9, 3, 2, BSF["n"])
    b.setze(12, 9, BSF["k"])
    if hebt:                                            # er schnarcht mit offenem Maul
        b.rechteck(12, 10, 1, 1, BSF["k"])


def extra(bild, f, leer):
    liegt = f >= LIEGT_
    hebt = 1 if liegt and (f // 14) % 2 else 0
    betten(bild, liegt)
    if f < SPRINGT:                                     # er tappt müde herein
        x = -8 + 16 * weich(f, KOMMT, SPRINGT - 8)
        if f >= KOMMT:
            baerseit(bild, x, 13, f, geht=f < SPRINGT - 8, zu_=(f // 9) % 2 == 0)
            for k in range(3):                          # Schnee auf dem Pelz
                bild.setze(round(x) - 3 + 3 * k, 5 - (k == 1) * 2, (255, 255, 255))
    elif not liegt:
        p = (f - SPRINGT) / (LIEGT_ - SPRINGT)
        baerseit(bild, 8 + 26 * p, 13 - 3 * p - 1.5 * math.sin(math.pi * p), f)
    else:
        baer_liegt(bild, f, hebt)
        if f < LIEGT_ + 6:
            for s in (2, 62):
                bild.rechteck(s - 1, 12 - (f - LIEGT_) // 2, 2, 1, (255, 255, 255))
    # die Wichtel kommen über seine Füße und legen sich der Reihe nach hin
    for n in range(7):
        ziel = 21 + 5 * n
        t = WICHTEL + 13 * n
        dauer = 44 - 4 * n
        if f < t:
            continue
        if n == 0 and f < t + 26:                       # der erste bleibt stehen und wundert sich
            x = 70 - 10 * weich(f, t, t + 10)
            schritt = 0 if f > t + 10 else (f // 4) % 2
        elif n == 0:
            p = weich(f, t + 26, t + 26 + dauer)
            x = 60 + (ziel - 60) * p
            schritt = (f // 4) % 2 if p < 1 else 0
        else:
            p = weich(f, t + 14, t + 14 + dauer)
            x = 70 + (ziel - 70) * p
            schritt = (f // 4) % 2 if p < 1 else 0
        y = min(8, bauch(x, hebt) - 1) - schritt
        da = abs(x - ziel) < 0.5
        if da and f >= DECKE:
            mal(bild, x, y - 1, LIEGT, WF, True)
        else:
            z = list(WICHT)
            if zu(f, 44, 6 + 3 * n):
                z[3] = "hhhh"
            mal(bild, x, y, z, WF, links=not da)
    if WICHTEL + 10 <= f < WICHTEL + 26:
        frage(bild, 52, 1)
    if f >= DECKE:                                      # eine lange Decke für alle
        p = weich(f, DECKE, DECKE + 14)
        for x in range(round(57 - 40 * p), 58):
            o = round(bauch(x, hebt)) - 1
            c = FARBEN[((x - 18) // 5) % 7]
            bild.rechteck(x, o, 1, 3, c)
    if f >= SCHNARCHT:
        zett(bild, f, 2, 3)
        zett(bild, f + 22, 58, 3, takt=44)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

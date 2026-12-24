"""Die große runde Uhr hat statt der Zahlen zwölf kleine bunte Raketen, und bei jedem Schlag saust eine davon in den Himmel, ringsherum, bis bei Mitternacht keine mehr da ist. Nun ist die Uhr ganz leer und weiß und schaut verdutzt, da merkt sie, dass sie genauso rund ist wie der Mond, und die beiden lachen sich an."""
import math

from szene import szene
from _buehne import scheibe, weich
from _form import strich
from _raffen import gerafft
from _schwenk import flaeche
from _setzkasten import NACHT, feuerblume, herzchen
from _stell import zu

NAME = "raketenuhr"
TITEL = "Zwölf Schläge, zwölf Raketen"
MODELL = "Opus 5.6"

UX, UY, R = 15, 7, 7.0
MX = 47                                                 # hier kommt der Mond an
WEISS, RAND, K = (250, 250, 255), (255, 190, 60), (34, 26, 90)
MOND, KRATER = (255, 238, 176), (226, 196, 120)
BUNT = ((255, 60, 80), (255, 170, 30), (240, 90, 220), (50, 130, 255), (30, 180, 90), (150, 80, 240))
STERNE = ((33, 12), (60, 13), (28, 1), (62, 1))
SCHLAG, TAKT = 22, 10
LEER = SCHLAG + 12 * TAKT + 6
MOND_AB, DA, LACHT, ENDE = LEER + 26, LEER + 56, LEER + 70, LEER + 122
ZIELE = ((31, 4), (44, 3), (56, 5), (37, 9), (50, 10), (60, 9), (33, 3), (46, 5), (58, 3), (39, 8), (52, 9), (45, 4))


def hinten(bild, f, leer):
    flaeche(leer, NACHT)
    flaeche(bild, NACHT)
    for b in (bild, leer):
        for x, y in STERNE:
            b.setze(x, y, (190, 200, 250))


def platz(n):
    w = 2 * math.pi * n / 12 - math.pi / 2
    return round(UX - 0.5 + 5 * math.cos(w)), round(UY - 0.5 + 5 * math.sin(w))


def flug(u, px, py, zx, zy):
    """Rechts startet sie im Bogen; links steigt sie erst über den oberen Rand hinaus und kommt drüben wieder herunter."""
    if px >= UX - 1:
        return px + (zx - px) * u, py + (zy - py) * u - 4 * math.sin(math.pi * u)
    if u < 0.5:
        return px - 2 * u, py - (py + 5) * u * 2
    return zx - 12 * (1 - u), -5 + (zy + 5) * (2 * u - 1)


def gesicht(b, x, blick, art, f, versatz=0):
    lid = zu(f, 50, versatz) or art == "lacht" and (f // 10 + versatz) % 3 == 0
    for s in (-1, 1):
        ex = x + s * 3 + blick - (s > 0)
        if lid:
            b.rechteck(ex - (s < 0), UY - 1, 3, 1, K)
        else:
            b.rechteck(ex, UY - 3, 2, 3, K)
    m = x + blick
    if art == "o":
        b.rechteck(m - 1, UY + 2, 2, 2, (170, 40, 80))
    elif art == "lacht":
        b.rechteck(m - 3, UY + 2, 6, 1, (170, 30, 70))
        b.rechteck(m - 2, UY + 3, 4, 1, (255, 110, 140))
    else:
        b.rechteck(m - 2, UY + 3, 4, 1, K)
        b.setze(m - 3, UY + 2, K)
        b.setze(m + 2, UY + 2, K)


def extra(bild, f, leer):
    n = max(0, min(12, (f - SCHLAG) // TAKT + 1)) if f >= SCHLAG else 0
    scheibe(bild, UX, UY, R, RAND)
    scheibe(bild, UX, UY, R - 1, WEISS)
    # die Raketen als Ziffern; nacheinander sausen sie los
    for k in range(12):
        t = SCHLAG + TAKT * k
        px, py = platz((k + 1) % 12)
        c = BUNT[k % 6]
        zx, zy = ZIELE[k]
        if f < t:
            bild.rechteck(px, py, 2, 2, c)
        elif f < t + 14:                                # erst nach außen, dann im Bogen in den Himmel
            u = (f - t) / 14
            x, y = flug(u, px, py, zx, zy)
            x1, y1 = flug(max(0, u - 0.16), px, py, zx, zy)
            bild.rechteck(round(x1), round(y1), 1, 1, (255, 150, 50))
            bild.rechteck(round((x + x1) / 2), round((y + y1) / 2), 1, 1, (255, 226, 110))
            bild.rechteck(round(x), round(y), 2, 2, c)
        else:
            feuerblume(bild, f - t - 14, zx, zy, c, 3, 22)
    if f < LEER:                                        # der große Zeiger springt weiter
        w = 2 * math.pi * min(12, n) / 12 - math.pi / 2
        strich(bild, [(UX, UY), (round(UX + 3.4 * math.cos(w)), round(UY + 3.4 * math.sin(w)))], K)
        bild.setze(UX, UY, (240, 60, 80))
    # der Mond kommt von rechts
    if f >= MOND_AB:
        mx = round(MX + 26 * (1 - weich(f, MOND_AB, DA)))
        hop = 1 if f >= LACHT and (f // 6) % 2 else 0
        scheibe(bild, mx, UY, R, MOND)
        for dx, dy in ((5, -2), (-4, 4), (3, 5), (-3, -5)):
            bild.setze(mx + dx, UY + dy, KRATER)
        gesicht(bild, mx, -1, "lacht" if f >= LACHT else "froh", f, 20)
    if f >= LEER:
        art = "o" if f < LACHT else "lacht"
        blick = 0 if f < MOND_AB + 14 else 1
        gesicht(bild, UX, blick, art, f, 5)
    if f >= LACHT + 6:
        herzchen(bild, 31, 4 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

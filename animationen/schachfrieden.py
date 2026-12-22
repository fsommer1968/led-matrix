"""Auf dem Schachbrett stehen sich Weiß und Violett grimmig gegenüber, das weiße Pferd springt mitten hinüber, und alle zittern. Da legt es dem anderen Pferd eine Möhre hin, und nun hüpfen die Figuren durcheinander und tanzen bunt gemischt."""
import math

from szene import szene
from _beiwerk import ausruf, herz, note
from _buehne import huepft, weich
from _figurinen import bogen
from _form import mal
from _raffen import gerafft
from _stell import zu

NAME = "schachfrieden"
TITEL = "Frieden auf dem Schachbrett"
MODELL = "Opus 5.6"

WAND, FELD_H, FELD_D = (22, 66, 84), (236, 206, 150), (150, 84, 48)
KOENIG = ["...g...", "..ggg..", "...g...", ".wwwww.", "wwwwwww", ".wkwkw.", ".wwwww.", "..www..", "..www..", ".wwwww.", "wwwwwww"]
PFERD = [".w..w...", ".wwwww..", "wwwwkww.", "wwwwwwww", "wwwwwwww", "www.www.", "wwww....", ".wwww...", "wwwwww..", "wwwwwww."]
BAUER = ["..www..", ".wwwww.", ".wkwkw.", ".wwwww.", "..www..", ".wwwww.", "wwwwwww"]
WEISS = {"w": (245, 245, 255), "k": (24, 14, 40), "g": (255, 215, 70)}
LILA = {"w": (170, 90, 245), "k": (20, 8, 40), "g": (255, 215, 70)}
# Name, Farbe, Platz am Anfang, Platz beim Tanz
FIGUREN = ((KOENIG, WEISS, 4, 14), (BAUER, WEISS, 13, 50), (PFERD, WEISS, 22, 26), (PFERD, LILA, 43, 39), (BAUER, LILA, 52, 5), (KOENIG, LILA, 60, 60))
SPRINGT, DA, LEGT, FRISST, TANZ, ENDE = 48, 66, 92, 116, 146, 254
ZIEL = 28


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, WAND)
        for x in range(0, 64, 8):
            b.rechteck(x, 13, 8, 2, FELD_H if (x // 8) % 2 else FELD_D)
        b.rechteck(0, 15, 64, 1, (96, 50, 30))


def extra(bild, f, leer):
    tanzt = f >= TANZ + 14
    for n, (z, farben, start, ziel) in enumerate(FIGUREN):
        x, y, links = start, 13, n > 2
        z = list(z)
        if f < SPRINGT and 10 < f:                      # sie drohen einander: mal rückt die eine Seite vor, mal die andere
            vor = (f - 10) % 26
            if (vor < 6) == (n < 3) and (vor < 6 or 13 <= vor < 19):
                x += 1 if n < 3 else -1
                y = 12
        if zu(f, 60, 14 + 7 * n):
            z = [r.replace("kwk", "www") for r in z]
        if n == 2 and f >= SPRINGT:                     # das weiße Pferd springt hinüber
            x, y = bogen((f - SPRINGT) / (DA - SPRINGT), start, 13, ZIEL, 13, 2.6)
        zittern = n > 2 and DA - 6 <= f < LEGT + 6
        if zittern:
            x += (f // 2 + n) % 2
        if f >= TANZ:                                   # alle hüpfen durcheinander
            von = ZIEL if n == 2 else start
            p = weich(f, TANZ + 3 * n, TANZ + 3 * n + 22)
            x = von + (ziel - von) * p
            y = 13 - 2.5 * abs(math.sin(math.pi * p * 2)) * (p < 1)
            if p >= 1:
                y = 13 - huepft(f + 5 * n, 2, 10)
                x += round(math.sin(f * 0.16 + (0 if n % 2 else math.pi)))
            links = n > 2 if (f // 20) % 2 == 0 or not tanzt else n <= 2
        if zittern:                                     # aufgerissene Augen
            z = [r.replace("kwk", "KwK") for r in z]
        mal(bild, x, round(y), [r.replace("K", "k") for r in z], farben, links)
    # die Möhre
    if LEGT <= f < TANZ:
        p = min(1, (f - LEGT) / 10)
        gefressen = 0 if f < FRISST else min(4, (f - FRISST) // 6)
        mx, my = 34, round(9 + 3 * p)
        bild.rechteck(mx - 1, my - 1, 2, 2, (60, 200, 80))
        if gefressen < 4:
            bild.rechteck(mx + 1, my, 4 - gefressen, 1, (255, 140, 30))
            bild.rechteck(mx + 1, my - 1, max(0, 3 - gefressen), 1, (255, 140, 30))
    if DA - 2 <= f < DA + 14:
        ausruf(bild, 49, 0)
    if FRISST + 14 <= f < TANZ + 14:
        herz(bild, 35, 2 - min(2, (f - FRISST - 14) // 7), gross=False)
    if tanzt:
        note(bild, f, 32, 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 213)

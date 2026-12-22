"""Der Kater stupst das dicke Stehaufmännchen an, es kippt um und steht gleich wieder da, er schubst es kräftiger, und wieder steht es da und lächelt. Da wirft er sich mit aller Kraft darauf, es schwingt zurück, und der Kater fliegt in hohem Bogen quer durch die Stube mitten in die Geschenke."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _figurinen import bogen, paket
from _raffen import gerafft
from _requisiten import katerkopf
from _stell import stell, zimmer
from _truhe import kater
from _zutaten import ORANGE

NAME = "stehaufmann"
TITEL = "Das Stehaufmännchen"
MODELL = "Opus 5.6"

WAND = (30, 72, 96)
ROT, ROT_D, HAUT, WEISS, GOLD = (232, 40, 58), (160, 22, 48), (245, 200, 165), (255, 255, 255), (255, 205, 60)
MX, R = 48, 4.6                                         # wo es steht, Halbmesser der Kugel
STUPS1, STUPS2, HOLT, SPRINGT, LIEGT, WIRFT, LANDET, SCHAUT, ENDE = 28, 74, 116, 136, 146, 156, 176, 192, 252


def neigung(f):
    """Winkel des Männchens, positiv = nach rechts (weg vom Kater)."""
    if f < STUPS1:
        return 0
    if f < STUPS2:
        u = f - STUPS1
        return 0.65 * math.exp(-u / 16) * math.sin(u * 0.42)
    if f < SPRINGT:
        u = f - STUPS2
        return 1.15 * math.exp(-u / 17) * math.sin(u * 0.36)
    if f < WIRFT:
        return 1.1 * weich(f, SPRINGT + 6, LIEGT)
    u = f - WIRFT
    return 1.1 * math.exp(-u / 26) * math.cos(u * 0.36)


def maennchen(b, a, f, froh):
    """Kugelbauch, Kopf und Mütze, um den Winkel a geneigt."""
    s, c = math.sin(a), math.cos(a)
    cx, cy = MX + R * a, 13.4 - R + 0.4
    for y in range(-2, 15):
        for x in range(int(MX - 18), 64):
            dx, dy = x - cx, y - cy
            quer, hoch = dx * c + dy * s, dx * s - dy * c     # im Männchen: nach rechts, nach oben
            farbe = None
            if quer * quer + hoch * hoch <= R * R + 1:
                farbe = ROT if hoch > -2.2 else ROT_D
                if -0.6 <= hoch < 0.7:
                    farbe = GOLD
                elif abs(quer) < 0.6 and hoch > 0.7:
                    farbe = WEISS
            k = hoch - 6.2
            if quer * quer + k * k <= 8.2:
                farbe = HAUT if k > -0.8 else WEISS
            if 1.4 <= k < 2.6 and abs(quer) < 3.4:
                farbe = WEISS
            elif 2.6 <= k < 5 and abs(quer) < 3.2 - (k - 2.6) * 1.2:
                farbe = ROT
            if farbe:
                b.setze(x, y, farbe)
    for q in (-1.2, 1.2):                               # die Augen
        k = 6.7
        if not froh or (f // 9) % 2 == 0:
            b.setze(cx + q * c + k * s, cy + q * s - k * c, (24, 16, 44))
    b.setze(cx + 5.4 * s, cy - 5.4 * c, (240, 80, 90))


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    for b in (bild, leer):
        for x, y in ((4, 2), (16, 4), (28, 2), (60, 4)):
            b.rechteck(x, y, 2, 2, (44, 96, 122))


def geschenke(b, f):
    h = 0
    if LANDET <= f < LANDET + 14:
        h = round(3 * math.sin((f - LANDET) / 14 * math.pi))
    paket(b, 4, 13 - h, 8, 6, (80, 150, 255), (255, 235, 120))
    paket(b, 20, 13 - round(h * 0.7), 7, 5, (120, 220, 110), (255, 80, 110))
    return h


def extra(bild, f, leer):
    maennchen(bild, neigung(f), f, froh=f >= SCHAUT)
    if f < SPRINGT:
        x, augen = 34, "auf"
        if f < 22:
            x = 32 + 2 * weich(f, 8, 22)
        for t, w in ((STUPS1, 2), (STUPS2, 4)):
            if t - 6 <= f < t:
                x = 34 - w * (1 - (t - f) / 6)
            elif t <= f < t + 8:
                x = 34 + 1
        if STUPS1 + 10 <= f < STUPS1 + 34 or STUPS2 + 10 <= f < STUPS2 + 34:
            augen = "weit"
        if HOLT <= f:
            x = 34 - 4 * weich(f, HOLT, SPRINGT - 6)
        stoesst = any(t <= f < t + 6 for t in (STUPS1, STUPS2))
        kater(bild, x, 13, f, geht=f < 22 or HOLT <= f < SPRINGT - 6, augen=augen)
        if stoesst:
            bild.rechteck(x + 4, 9, 3, 2, (255, 140, 40))
        if STUPS2 + 14 <= f < STUPS2 + 34:
            ausruf(bild, 27, 1)
    elif f < WIRFT:                                     # er wirft sich darauf
        p = min(1, (f - SPRINGT) / (LIEGT - SPRINGT))
        x, y = bogen(p, 30, 11, 49, 8, 5)
        stell(bild, "kater", x, y, "springt", 0, farben=ORANGE)
    elif f < LANDET:                                    # und wird quer durch die Stube geschleudert
        p = (f - WIRFT) / (LANDET - WIRFT)
        x, y = bogen(p, 45, 8, 11, 10, 3)
        z = "springt" if (f // 3) % 2 else "rennt"
        stell(bild, "kater", x, y, z, 0, links=True, farben=ORANGE)
        for k in range(3):
            bild.rechteck(round(x) + 9 + 4 * k, round(y) - 3 + (k % 2), 2, 1, (200, 230, 240))
    geschenke(bild, f)
    if f >= LANDET:
        hoch = round(3 * weich(f, SCHAUT - 8, SCHAUT))
        x = 12
        if f >= SCHAUT - 8:                             # er schaut mit einer Schleife auf dem Kopf heraus
            katerkopf(bild, x, 11 - hoch + 1, 1, zu_=(f // 24) % 3 == 1)
            y = 11 - hoch + 1 - 7
            bild.rechteck(x - 2, y, 2, 2, (255, 80, 160))
            bild.rechteck(x + 1, y, 2, 2, (255, 80, 160))
            bild.setze(x, y + 1, (255, 200, 230))
        bild.rechteck(8, 9, 9, 5, (255, 120, 60))
        bild.rechteck(7, 9, 11, 1, (255, 190, 110))
        bild.rechteck(12, 9, 1, 5, (255, 240, 200))
    else:
        bild.rechteck(8, 9, 9, 5, (255, 120, 60))
        bild.rechteck(7, 9, 11, 1, (255, 190, 110))
        bild.rechteck(12, 9, 1, 5, (255, 240, 200))
        bild.rechteck(11, 8, 1, 1, (255, 240, 200))
        bild.rechteck(13, 8, 1, 1, (255, 240, 200))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 212)

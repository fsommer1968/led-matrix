"""Die Maus spielt Memory und deckt erst zwei Sterne und dann zwei Bäume auf, auf der nächsten Karte grinst ein Katergesicht, und auf der letzten auch. Doch dieses hier blinzelt, die Karte klappt weg, und dahinter schaut der echte Kater heraus, die Maus macht einen Satz, und dann lachen beide."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import huepft, weich
from _form import glanz, mal
from _gestalten import maus
from _raffen import gerafft
from _requisiten import katerkopf
from _stell import stell, zimmer

NAME = "memoryspiel"
TITEL = "Das Memoryspiel"
MODELL = "Opus 5.6"

WAND = (30, 40, 116)
WEISS, RUECKEN, PUNKT = (250, 250, 255), (214, 44, 84), (255, 150, 170)
STERN = ["...y...", "...y...", "yyyyyyy", ".yyyyy.", "..yyy..", ".yy.yy.", ".y...y."]
BAUM = ["...y...", "...g...", "..ggg..", "..ggg..", ".ggggg.", "ggggggg", "...b..."]
MF = {"y": (255, 200, 30), "g": (0, 150, 60), "b": (150, 84, 40)}
GRUND = ((60, 90, 210), (255, 225, 190), (120, 70, 190))        # Stern, Baum, Kater
BILD = (0, 1, 2, 0, 2, 1)                               # was auf den sechs Karten ist
# (Karte, Bild, in dem die Maus von unten dagegenhüpft)
ZUEGE = ((0, 20), (3, 42), (1, 64), (5, 90), (2, 116), (4, 138))
BLINZELT, LECKT, KLAPPT, SATZ, HERAUS, LACHT, ENDE = 156, 168, 184, 190, 206, 224, 254


def kx(n):
    return 2 + 10 * n                                   # linke Spalte der Karte


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    for n in range(6):
        karte(leer, n, -1)


def karte(bild, n, f):
    x, t = kx(n), next(t for k, t in ZUEGE if k == n)
    u = f - t
    halb = 4 if u < 0 or u >= 8 else round(4 * abs(math.cos(math.pi * u / 8)))
    offen = u >= 4
    b = 2 * halb + 1
    bild.rechteck(x + 4 - halb, 0, b, 9, WEISS)
    if halb:
        bild.rechteck(x + 5 - halb, 1, b - 2, 7, GRUND[BILD[n]] if offen else RUECKEN)
    if halb == 4 and not offen:                         # Rückseite mit Raute
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            bild.setze(x + 4 + dx, 4 + dy, PUNKT)
    if halb == 4 and offen:
        if BILD[n] < 2:
            mal(bild, x + 4.5, 7, (STERN, BAUM)[BILD[n]], MF)
        elif n == 2:
            katerkopf(bild, x + 4.5, 7, 1)


def extra(bild, f, leer):
    for n in range(6):
        if n == 4 and f >= KLAPPT:                      # das Loch in der Wand, davor die Karte wie eine Tür
            x = kx(4)
            bild.rechteck(x, 0, 9, 9, WEISS)
            bild.rechteck(x + 1, 1, 7, 7, (16, 10, 40))
            halb = round(8 * (1 - weich(f, KLAPPT, KLAPPT + 8)))
            if f < HERAUS:
                p = weich(f, KLAPPT + 4, KLAPPT + 12)
                katerkopf(bild, x + 4.5, 7 + round(2 * p), -1, zunge=p == 1 and (f // 5) % 2 == 0)
                if p == 1:                              # die Pfoten auf dem Rand
                    bild.rechteck(x, 8, 2, 2, (255, 140, 40))
                    bild.rechteck(x + 7, 8, 2, 2, (255, 140, 40))
            if halb:
                bild.rechteck(x, 0, halb, 9, WEISS)
                bild.rechteck(x, 1, max(0, halb - 1), 7, GRUND[2])
            continue
        karte(bild, n, f)
        if n == 4 and f >= ZUEGE[5][1] + 8:
            blinzelt = BLINZELT <= f < BLINZELT + 4 or BLINZELT + 8 <= f < BLINZELT + 12
            katerkopf(bild, kx(4) + 4.5, 7, 1 if f < BLINZELT + 4 else -1, zu_=blinzelt, zunge=f >= LECKT and (f // 4) % 2 == 0)
    for a, b, t in ((0, 3, 50), (1, 5, 98)):            # ein Paar gefunden: es glitzert
        if t <= f < t + 16:
            for n in (a, b):
                glanz(bild, f, kx(n) + 1 + (f // 6 % 2) * 6, 1 + (f // 4 % 3) * 3)
    # die Maus läuft von Karte zu Karte und hüpft mit dem Kopf dagegen
    x, y, links = -6, 13, False
    vor, t0 = -6, 0
    for n, t in ZUEGE:
        ziel = kx(n) + 4.5
        if f < t - 4:
            p = weich(f, t0, t - 6)
            x, links = vor + (ziel - vor) * p, ziel < vor
            y = 13 - ((f // 3) % 2 if 0 < p < 1 else 0)
            break
        if f < t + 6:
            x, y = ziel, 13 - round(3 * math.sin(math.pi * (f - t + 4) / 10))
            break
        vor, t0, x = ziel, t + 8, ziel
    if f >= SATZ:                                       # huch! ein Satz nach hinten
        p = min(1, (f - SATZ) / 12)
        x, y, links = vor - 24 * p, 13 - round(4 * math.sin(math.pi * p)), False
        if f >= LACHT:
            y = 13 - huepft(f, 2, 8)
    elif f >= SATZ - 14:
        links = False
    if f >= HERAUS:                                     # der Kater springt aus der Karte
        p = min(1, (f - HERAUS) / 10)
        stell(bild, "kater", 46.5 + 2 * p, 9 + 4 * p - 2 * math.sin(math.pi * p), "steht" if p == 1 else "springt", 0, links=True, farben={"a": (255, 140, 40)})
        if f >= LACHT and (f // 6) % 2:                 # er lacht mit
            bild.rechteck(43, 11, 2, 1, (240, 60, 90))
    maus(bild, x, y, f, links=links, zu_=f >= LACHT and (f // 8) % 2 == 1)
    if SATZ <= f < LACHT - 6:
        ausruf(bild, round(x) + 6, 9)
    if f >= LACHT + 4:
        herz(bild, 33, 10 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 232)

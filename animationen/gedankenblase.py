"""Die Maus hat keine Rakete und stellt sich eine vor, da greift sie einfach in ihre Gedankenblase, holt die Rakete heraus, und sie platzt als bunte Blume. Der Kater denkt an einen Fisch und zieht ihn heraus, und der Hund denkt an ein Herz und schenkt es beiden."""
import math

from szene import szene
from _beiwerk import herz
from _buehne import draussen, huepft, weich
from _figurinen import bogen
from _form import mal, strich
from _gestalten import maus
from _raffen import gerafft
from _stell import stell
from _strahlen import strahlen

NAME = "gedankenblase"
TITEL = "Aus der Gedankenblase"
MODELL = "Opus 5.6"

NACHT, BLASE, RAND = (20, 24, 92), (236, 242, 255), (160, 180, 235)
RAKETE = ["..r..", ".rrr.", ".www.", ".bwb.", ".www.", "r.g.r"]
RF = {"r": (240, 45, 70), "w": (120, 170, 240), "b": (40, 80, 200), "g": (255, 160, 30)}
FISCH = ["..bbb..b", ".bkbbbbb", "bbbbbbb.", "..bbb..b"]
FF = {"b": (40, 140, 235), "k": (16, 20, 50)}
MX, KX, HX = 8, 31, 54                                  # Maus, Kater, Hund
DENKT1, GREIFT1, FLIEGT1, DENKT2, GREIFT2, DENKT3, GREIFT3, FERTIG, ENDE = 16, 46, 62, 90, 116, 150, 176, 194, 254


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)


def blase(bild, kopf, x, p, zeigt):
    """Gedankenblase mit der Mitte bei x, p = 0 bis 1 aufgegangen; zwei Bläschen führen zum Kopf in Spalte kopf."""
    if p <= 0:
        return
    if p > 0.1:
        bild.setze(kopf, 8 if abs(kopf - x) < 7 else 6, BLASE)
    if p > 0.45:
        b = round(8 * min(1, (p - 0.45) / 0.55))
        for y, k in ((0, 1), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 1)):
            h = b - k
            bild.rechteck(x - h, y, 2 * h + 1, 1, BLASE)
        bild.setze(x - b, 6, RAND)
        bild.setze(x + b, 6, RAND)
        if abs(kopf - x) < 7:
            bild.rechteck(kopf - 1, 7, 3, 1, BLASE)
        if p >= 1 and zeigt:
            zeigt(x)


def rakete(bild, x, y):
    mal(bild, x + 0.5, y, RAKETE, RF)


def extra(bild, f, leer):
    lacht = f >= FERTIG
    # Feuerwerk der Maus
    for t, x, y, r, c in ((FLIEGT1 + 16, 43, 5, 5, 0), (FERTIG + 14, 18, 4, 4, 1), (FERTIG + 30, 31, 3, 3, 2)):
        strahlen(bild, f, t, x, y, (((255, 215, 70), (255, 80, 120)), ((120, 235, 255), (255, 215, 70)), ((140, 240, 140), (255, 240, 200)))[c], r, NACHT, 30)
    # die drei Blasen
    if DENKT1 <= f < FLIEGT1:
        p = weich(f, DENKT1, DENKT1 + 12) * (1 - weich(f, GREIFT1 + 6, FLIEGT1))
        blase(bild, MX + 1, MX + 6, p, (lambda x: rakete(bild, x, 6)) if f < GREIFT1 else None)
    if DENKT2 <= f < GREIFT2 + 16:
        p = weich(f, DENKT2, DENKT2 + 12) * (1 - weich(f, GREIFT2 + 6, GREIFT2 + 16))
        blase(bild, KX + 3, KX + 13, p, (lambda x: mal(bild, x, 5, FISCH, FF)) if f < GREIFT2 else None)
    if DENKT3 <= f < GREIFT3 + 16:
        p = weich(f, DENKT3, DENKT3 + 12) * (1 - weich(f, GREIFT3 + 6, GREIFT3 + 16))
        blase(bild, HX - 4, HX - 13, p, (lambda x: herz(bild, x, 1, (255, 50, 100), gross=True)) if f < GREIFT3 else None)
    # die Maus: erst traurig, dann greift sie zu
    hopp = 0
    if GREIFT1 - 4 <= f < GREIFT1 + 4:
        hopp = 2 * math.sin(math.pi * (f - GREIFT1 + 4) / 8)
    elif FLIEGT1 + 16 <= f < DENKT2 or lacht:
        hopp = huepft(f, 2, 9)
    links = False
    maus(bild, MX, 13 - round(hopp), f, links=links, schal=(255, 80, 110), zu_=lacht and (f // 9) % 2 == 1)
    if f < DENKT1 and f > 4 and (f // 4) % 3:
        bild.setze(MX + 3, 11 + (f // 4) % 3, (150, 220, 255))
    if GREIFT1 - 4 <= f < GREIFT1 + 2:
        strich(bild, [(MX + 2, 10), (MX + 4, 7)], (185, 188, 210))
    if GREIFT1 <= f < FLIEGT1:                          # hat sie herausgezogen und stellt sie neben sich
        p = weich(f, GREIFT1, GREIFT1 + 10)
        rakete(bild, MX + 6 + 4 * p, 6 + 7 * p)
        if f > FLIEGT1 - 6 and (f // 2) % 2:
            bild.setze(MX + 10, 13, (255, 240, 120))
    elif FLIEGT1 <= f < FLIEGT1 + 16:                   # und los
        p = (f - FLIEGT1) / 16
        x, y = MX + 10 + (43 - MX - 10) * p, 13 - 7 * math.sin(math.pi / 2 * min(1, p * 1.25))
        for k in range(1, 5):
            q = max(0, p - 0.05 * k)
            bild.setze(MX + 10 + (43 - MX - 10) * q, 13 - 7 * math.sin(math.pi / 2 * min(1, q * 1.25)), (255, 200 - 30 * k, 60))
        rakete(bild, x, max(5, y))
    # der Kater
    frisst = GREIFT2 + 10 <= f < DENKT3 - 6
    if GREIFT2 - 4 <= f < GREIFT2 + 4:
        stell(bild, "kater", KX, 13, "aufgerichtet", (f // 4) % 2)
    else:
        stell(bild, "kater", KX, 13 - (huepft(f + 3, 1, 9) if lacht else 0), "sitzt", (f // 12) % 2)
    if GREIFT2 <= f < GREIFT2 + 10:
        x, y = bogen((f - GREIFT2) / 10, KX + 13, 5, KX + 9, 12, 0)
        mal(bild, x, y, FISCH, FF)
    elif frisst:                                        # Happen für Happen
        n = min(8, (f - GREIFT2 - 10) // 3)
        if n < 8:
            mal(bild, KX + 9 + n / 2, 12, [z[n:] for z in FISCH], FF)
        else:
            bild.rechteck(KX + 3, 10, 1, 1, (255, 110, 150))
    # der Hund
    stell(bild, "hund", HX, 13 - (huepft(f + 6, 1, 9) if lacht else 0), "sitzt", links=True)
    if (f // 5) % 2 and (lacht or DENKT3 <= f < GREIFT3):
        bild.setze(HX + 5, 12, (240, 230, 206))
    if f >= GREIFT3:                                    # das Herz schwebt zwischen die drei und wird groß
        p = weich(f, GREIFT3, FERTIG)
        x, y = HX - 13 + 2 * p, 1 + 7 * p
        if p >= 1:
            y += (f // 10) % 2
        herz(bild, x, round(y), (255, 50, 100), gross=True)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 236)

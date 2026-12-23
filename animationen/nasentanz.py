"""Der große Eisbär schläft tief und fest, und die Mäuse tanzen ihm auf der Nase herum ins neue Jahr. Da geht ein Auge auf und schielt zu ihnen hin, und alle erstarren, er holt tief Luft und niest, und die Mäuse fliegen in hohem Bogen auf seinen Kopf, da lächelt er, und sie tanzen einfach dort weiter."""
import math

from szene import szene
from _beiwerk import zzz
from _buehne import NACHT, draussen, huepft, weich
from _figurinen import bogen
from _form import oval
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _stell import bluete

NAME = "nasentanz"
TITEL = "Auf der Nase herumtanzen"
MODELL = "Opus 5.6"

FELL, FELL_D, DUNKEL = (236, 242, 255), (166, 186, 232), (30, 30, 70)
AUGE, HOLT, NIEST, LANDET, LACHT, ENDE = 92, 124, 146, 164, 176, 254
HUETE = ((255, 80, 110), (255, 220, 60))


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for t, x, y, c in ((16, 57, 5, (255, 90, 90)), (56, 58, 4, (90, 220, 120)), (178, 56, 5, (255, 220, 70)), (200, 46, 4, (90, 200, 255)), (222, 57, 5, (255, 110, 220))):
        bluete(bild, f, t, x, y, c, NACHT, 5)


def mitmaus(b, x, y, f, k, links=False, zu_=False, huetchen=True):
    x, y = round(x), round(y)
    maus(b, x, y, f, links=links, versatz=7 * k, zu_=zu_)
    if not huetchen:
        return
    hx = x + (0 if links else -1)                       # das Partyhütchen
    b.rechteck(hx, y - 5, 2, 1, HUETE[k])
    b.setze(hx + (0 if links else 1), y - 6, HUETE[k])


def extra(bild, f, leer):
    atmet = 1 if (f // 16) % 2 and f < AUGE else 0
    luft = weich(f, HOLT, NIEST - 3) - weich(f, NIEST - 2, NIEST + 1)
    ruck = 2 if NIEST <= f < NIEST + 8 else 0
    # Rücken, Kopf und Schnauze des Eisbären
    oval(bild, 2, 13, 13, 8.5 + atmet, FELL_D)
    hub = round(luft)
    oval(bild, 20, 12, 12, 6 + 0.6 * hub, FELL)
    oval(bild, 12, 6 - hub, 2, 2, FELL)                 # das runde Ohr
    oval(bild, 12, 6.4 - hub, 0.9, 0.9, (255, 150, 180))
    bild.rechteck(30, 10 - hub, 15 + ruck, 4 + hub, FELL)
    bild.rechteck(30, 9 - hub, 2, 1, FELL)
    bild.rechteck(45 + ruck, 11 - hub, 1, 3 + hub, FELL)
    bild.rechteck(44 + ruck, 9 - hub, 4, 3, DUNKEL)     # die Nase
    bild.setze(45 + ruck, 9 - hub, (130, 140, 200))
    bild.rechteck(9, 13, 12, 1, FELL_D)                 # die Backe wirft Schatten
    bild.rechteck(0, 14, 64, 1, (225, 232, 250))
    bild.rechteck(0, 15, 64, 1, (120, 136, 192))
    # Maul
    if NIEST <= f < NIEST + 8:
        bild.rechteck(37, 12, 10, 2, (200, 50, 90))
    elif f >= LACHT:
        bild.rechteck(33, 12, 12, 1, DUNKEL)
        bild.setze(32, 11, DUNKEL)
        bild.setze(31, 10, DUNKEL)
    else:
        bild.rechteck(33, 12, 12, 1, (110, 130, 190))
    # Auge
    if AUGE <= f < NIEST - 6:                           # es schielt zu den Mäusen hinauf
        bild.rechteck(23, 7, 4, 3, (150, 210, 255))
        bild.rechteck(25, 7, 2, 2, DUNKEL)
        bild.rechteck(22, 6, 6, 1, DUNKEL)
    elif f >= LACHT:
        for dx, dy in ((0, 1), (1, 0), (2, 0), (3, 0), (4, 1)):
            bild.setze(22 + dx, 8 + dy, DUNKEL)
        bild.rechteck(26, 11, 3, 1, (255, 150, 170))
    else:
        bild.rechteck(22, 8, 1, 1, DUNKEL)
        bild.rechteck(23, 9, 4, 1, DUNKEL)
        bild.rechteck(27, 8, 1, 1, DUNKEL)
    if f < AUGE - 6:
        zzz(bild, f, 21, 2)
    # die Mäuse
    for k in range(2):
        x0 = 34 + 7 * k
        if f < AUGE:
            x = x0 + 0.9 * math.sin(f * 0.14)
            y = 9 - huepft(f + 5 * k, 2, 8)
            links = (f // 16 + k) % 2 == 1
        elif f < NIEST:
            x, y, links = x0 + (0 if f < HOLT else (f // 2) % 2), 9 - round(luft), True
        elif f < LANDET:
            u = (f - NIEST) / (LANDET - NIEST)
            x, y = bogen(u, x0, 9, 18 + 7 * k, 5, 2.5)
            links = True
        else:
            x = 18 + 7 * k + (0.8 * math.sin(f * 0.14) if f > LACHT - 4 else 0)
            y = 5 - (huepft(f + 5 * k, 1, 8) if f > LACHT - 4 else 0)
            links = (f // 16 + k) % 2 == 1
        mitmaus(bild, x, y, f, k, links, zu_=f > LACHT and (f // 9 + k) % 2 == 0, huetchen=f < NIEST)
        if NIEST <= f < NIEST + 24:                     # die Hütchen wehen davon
            u = f - NIEST
            bild.rechteck(round(x0 + 2 * u), round(2 + 0.03 * u * u + 2 * k), 2, 1, HUETE[k])
            bild.setze(round(x0 + 2 * u) + 1, round(1 + 0.03 * u * u + 2 * k), HUETE[k])
    # hatschi
    u = f - NIEST
    if 0 <= u < 16:
        for k in range(9):
            w = (k - 4) * 0.16
            r = 3 + u * 1.3 * (0.8 + 0.05 * k)
            bild.setze(47 + r * math.cos(w), 10 + r * math.sin(w), (190, 226, 255))
            bild.setze(48 + r * math.cos(w), 10 + r * math.sin(w), (190, 226, 255))
    if f >= LACHT + 6:
        herzen(bild, f, LACHT + 6, ((37, 5),), farbe=(255, 80, 140))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)

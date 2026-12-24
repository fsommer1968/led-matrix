"""Auf der großen Uhr steht die 12, da schlägt es Mitternacht, und die 1 und die 2 springen herunter. Er lüftet den Zylinder, sie hat eine Schleife, und sie tanzen Walzer unter dem Feuerwerk, und als sie wieder hinaufspringen, stehen sie verkehrt herum, und die Uhr zeigt 21."""
import math

from szene import szene
from _beiwerk import frage, note
from _buehne import weich
from _figurinen import bogen, zittern
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _setzkasten import feuerblume, nacht, zylinder
from _stell import zu

NAME = "ziffernwalzer"
TITEL = "Die Eins tanzt mit der Zwei"
MODELL = "Opus 5.6"

EINS = ["..cc", ".ccc", "cccc", "..cc", "..cc", "..cc", "..cc", "..cc"]
ZWEI = [".cccc.", "cccccc", "cc..cc", "...ccc", "..ccc.", ".ccc..", "cccccc", "cccccc"]
SCHLEIFE = ["rr..rr", "rrwwrr", "rr..rr"]
GOLD, ROSA = (255, 214, 60), (255, 130, 190)
TAFEL, RAND = (92, 44, 120), (255, 190, 80)
UX = 12                                                 # Mitte der Uhrtafel
MITTE = 43                                              # Mitte der Tanzfläche
RUCK, AB2, AB1, GRUSS, TANZ, SCHLUSS, HOCH2, HOCH1, OBEN, ENDE = 18, 32, 44, 60, 76, 180, 184, 198, 212, 254


def hinten(bild, f, leer):
    nacht(bild, leer, ((26, 3), (35, 7), (48, 2), (60, 6)))


def tafel(b):
    """Die Uhr am Turm: eine Tafel für zwei Ziffern."""
    b.rechteck(1, 1, 23, 13, (150, 70, 90))
    b.rechteck(2, 2, 21, 11, RAND)
    b.rechteck(3, 3, 19, 9, TAFEL)
    b.rechteck(0, 0, 25, 1, (240, 244, 255))


def eins(b, x, y, f, lebt, hut=0.0, links=False, froh=False):
    x, y = round(x), round(y)
    mal(b, x, y - (1 if lebt else 0), EINS, {"c": GOLD}, links)
    if lebt:
        b.setze(x + (0 if not links else -2), y, (255, 150, 60))
        b.setze(x + (1 if not links else -1), y, (255, 150, 60))
        if not (zu(f, 50, 10) or froh and (f // 9) % 2):
            b.setze(x + (0 if not links else -1), y - 7, (30, 16, 50))
        zylinder(b, x + (1 if not links else -1), y - 9 - round(hut))


def zwei(b, x, y, f, lebt, links=False, froh=False):
    x, y = round(x), round(y)
    mal(b, x, y - (1 if lebt else 0), ZWEI, {"c": ROSA}, links)
    if lebt:
        b.setze(x - 2, y, (240, 50, 80))
        b.setze(x + 1, y, (240, 50, 80))
        if not (zu(f, 50, 30) or froh and (f // 9) % 2):
            for dx in (-2, 1):
                b.setze(x + dx, y - 7, (30, 16, 50))
        mal(b, x, y - 9, SCHLEIFE, {"r": (240, 50, 80), "w": (255, 200, 210)})


def extra(bild, f, leer):
    tafel(bild)
    r = zittern(f) if RUCK <= f < AB1 else 0
    # die Maus schaut am Rand zu
    maus(bild, 59, 13, f, links=True, zu_=TANZ < f < SCHLUSS and (f // 12) % 4 == 0)
    for n, (t, x, c) in enumerate(((TANZ, 28, (255, 100, 130)), (TANZ + 32, 28, (90, 200, 255)), (TANZ + 64, 28, (120, 240, 130)), (OBEN, 42, (255, 150, 60)))):
        feuerblume(bild, f - t, x, 5, c, 3, 28)
    e1, e2 = (UX - 4, 11), (UX + 5, 11)                 # Plätze auf der Tafel: erst 12, dann 21
    tanzt = GRUSS <= f < SCHLUSS
    # die Tanzenden kreisen umeinander: mal ist der eine vorn, mal der andere
    t = max(0, min(f, SCHLUSS) - TANZ)
    w = math.pi * (t // 30 + weich(t % 30, 19, 30))     # eine Weile nebeneinander wiegen, dann schnell die Plätze tauschen
    auf = 1 if tanzt and f >= TANZ and (f // 6) % 2 else 0
    cx = MITTE
    p1 = (cx - 5.5 * math.cos(w), 13 - auf)
    p2 = (cx + 5.5 * math.cos(w), 13 - (1 - auf if f >= TANZ else 0))

    def malt_eins():
        if f < AB1:
            eins(bild, e1[0] + r, e1[1], f, False)
        elif f < AB1 + 14:
            x, y = bogen((f - AB1) / 14, e1[0], 11, MITTE - 5, 13, 1)
            eins(bild, x, y, f, False)
        elif f < HOCH1:
            hut = 1.0 * math.sin(min(1, max(0, (f - GRUSS) / 16)) * math.pi)
            eins(bild, *p1, f, True, hut, links=math.cos(w) < 0, froh=f >= TANZ)
        elif f < HOCH1 + 14:
            x, y = bogen((f - HOCH1) / 14, p1[0], 13, e2[0], 11, 1)
            eins(bild, x, y, f, False)
        else:
            eins(bild, *e2, f, False)

    def malt_zwei():
        if f < AB2:
            zwei(bild, e2[0] - r, e2[1], f, False)
        elif f < AB2 + 14:
            x, y = bogen((f - AB2) / 14, e2[0], 11, MITTE + 5, 13, 1)
            zwei(bild, x, y, f, False)
        elif f < HOCH2:
            zwei(bild, *p2, f, True, froh=f >= TANZ)
        elif f < HOCH2 + 14:
            x, y = bogen((f - HOCH2) / 14, p2[0], 13, e1[0], 11, 1)
            zwei(bild, x, y, f, False)
        else:
            zwei(bild, *e1, f, False)

    if math.sin(w) >= 0:
        malt_zwei()
        malt_eins()
    else:
        malt_eins()
        malt_zwei()
    if f >= HOCH1:                                      # Hut und Schleife bleiben im Schnee liegen
        zylinder(bild, p1[0] + 1, 13)
    if f >= HOCH2:
        mal(bild, p2[0], 13, SCHLEIFE, {"r": (240, 50, 80), "w": (255, 200, 210)})
    if TANZ <= f < SCHLUSS:
        note(bild, f, 55, 2, (255, 235, 120))
        note(bild, f + 10, 60, 3, (140, 240, 255))
    if f >= OBEN + 6:
        frage(bild, 58, 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 195)

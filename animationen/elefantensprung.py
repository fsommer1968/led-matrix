"""Um Mitternacht springen alle ins neue Jahr, die Maus, der Hase und der kleine Bär, und der Elefant springt auch. Als er landet, bebt die Erde, und die drei fliegen hoch hinauf mitten zwischen die Raketen. Das war so schön, dass sie es gleich noch einmal machen, und beim zweiten Mal bringt sich die Maus einen Stern mit."""
import math

from szene import szene
from _buehne import NACHT, SCHATTEN, SCHNEE, draussen, weich
from _figurinen import hase, stern
from _fundus import elefant
from _gestalten import huepft, maus
from _raffen import gerafft
from _sammelsurium import baerchen
from _schwenk import Blick
from _strahlen import strahlen

NAME = "elefantensprung"
TITEL = "Der Elefant springt mit"
MODELL = "Opus 5.6"

EX = 50
ORTE = (7, 17, 28)                                      # Maus, Hase, Bär
MAXI = (24, 20, 22)                                     # so hoch fliegen sie
HOPS, SPRUNG1, KNALL1, UNTEN1, SPRUNG2, KNALL2, UNTEN2, ENDE = 20, 40, 54, 112, 132, 146, 208, 254
STERN = (12, -13)                                       # hängt weit oben am Himmel
STERNE = ((23, 1), (58, 2), (3, -5), (36, -4), (60, -8), (24, -15), (46, -17))


def hinten(bild, f, leer):
    draussen(bild, leer)
    for b in (bild, leer):
        for x, y in STERNE[:2]:
            b.setze(x, y, (130, 140, 190))


def extra(bild, f, leer):
    # wie hoch sind die drei gerade?
    hoch, fliegt = [0.0, 0.0, 0.0], False
    for knall, unten in ((KNALL1, UNTEN1), (KNALL2, UNTEN2)):
        if knall <= f < unten:
            fliegt = True
            for k in range(3):
                p = min(1, max(0, (f - knall - 0.3 * k) / (unten - knall - 4)))
                hoch[k] = MAXI[k] * min(1, 1.2 * math.sin(math.pi * p) ** 0.8)
    if not fliegt and (HOPS <= f < KNALL1 or UNTEN1 + 6 <= f < KNALL2 or f >= UNTEN2 + 6):
        hoch = [huepft(f, 2, 8, 3 * k) for k in range(3)]
    # die Kamera schaut ihnen nach
    cam = round(max(0, hoch[1] - 4)) if fliegt else 0
    b = Blick(bild, 0, -cam)
    if cam:
        bild.rechteck(0, 0, 64, 16, NACHT)
        for x, y in STERNE:
            b.setze(x, y, (130, 140, 190))
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
    # Raketen zwischen den Fliegenden
    for t, x, y, c in ((KNALL1 + 12, 42, -11, ((255, 235, 240), (255, 70, 110))), (KNALL1 + 20, 56, -11, ((225, 250, 255), (80, 190, 255))),
                       (KNALL2 + 12, 56, -11, ((255, 250, 200), (255, 190, 40))), (KNALL2 + 20, 42, -11, ((235, 255, 225), (100, 230, 110)))):
        strahlen(b, f, t, x, y, c, r=6, grund=NACHT, dauer=32)
    froh = fliegt or f >= UNTEN2 + 6
    # der Stern, den die Maus mitbringt
    my = 13 - round(hoch[0])
    greift = KNALL2 + 28
    if f < greift:
        stern(b, *STERN, gross=False)
    else:
        p = weich(f, UNTEN2 - 4, UNTEN2 + 8)            # unten hält sie ihn stolz über den Kopf
        stern(b, ORTE[0] + 4 - 3 * p, my - 2 - 4 * p, gross=False)
    # die drei
    maus(b, ORTE[0], my, f, zu_=froh and (f // 9) % 3 == 0)
    hase(b, ORTE[1], 13 - round(hoch[1]), f, froh=froh)
    baerchen(b, ORTE[2], 13 - round(hoch[2]), f, froh=froh and (f // 18) % 2, staunt=fliegt and (f // 18) % 2 == 0)
    # der Elefant
    ey = 13
    for sprung, knall in ((SPRUNG1, KNALL1), (SPRUNG2, KNALL2)):
        if sprung <= f < knall:
            p = (f - sprung) / (knall - sprung)
            ey = 13 - round(3 * math.sin(math.pi * min(1, max(0, (p - 0.1) / 0.9))))
    ruessel = [(0, 0), (3, -1), (5, -3)] if fliegt or f >= UNTEN2 or ey < 13 else [(0, 0), (0, 2), (0, 5)]
    elefant(b, EX, ey, f, ruessel, links=True, froh=f >= UNTEN2 + 6)
    # die Erde bebt
    for knall in (KNALL1, KNALL2):
        u = f - knall
        if 0 <= u < 10:
            for k in range(3):
                for x in (EX - 10 - u * 1.2 - 2 * k, EX + 9 + u * 1.4 + 2 * k):
                    if x > 33:
                        b.setze(x, 13 - (k + u // 3) % 4, (236, 242, 255))
        if 0 <= u < 6 and (u // 2) % 2 == 0:            # der Boden wackelt mit
            bild.px = [list(z) for z in bild.px[1:]] + [list(bild.px[15])]


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)

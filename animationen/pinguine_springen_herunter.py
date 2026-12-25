"""Drei Pinguine stehen auf der Eiskante, und am Himmel leuchtet eine 3. Der erste springt ins Wasser, da steht dort eine 2, und der nächste springt, da steht dort eine 1. Der letzte traut sich nicht und tippt nur mit dem Fuß hinein, und alle warten, da hüpfen die beiden anderen im Wasser und rufen ihn. Er springt, und mit dem Platsch platzt das Feuerwerk."""
import math

from szene import szene
from _beiwerk import tropfen
from _brotdose import himmelsfeuer, ziffer
from _gestalten import huepft
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import pingu
from _wunderkiste import spritzer

NAME = "pinguine_springen_herunter"
TITEL = "Drei, zwei, eins, Platsch"
MODELL = "Opus 5.6"

HIMMEL, EIS, EIS_D, WASSER, WASSER_D, GLANZ = (14, 22, 84), (240, 246, 255), (150, 190, 240), (24, 84, 190), (16, 56, 140), (120, 180, 246)
KANTE = 27                                              # hier hört das Eis auf
SPRUNG = (44, 86, 190)
FLUG = 16
ZIEL = (53, 43, 33)
TIPPT, WINKT, ANLAUF, ENDE = 118, 146, 178, 278
FARBE = {"3": (255, 90, 110), "2": (255, 214, 60), "1": (110, 220, 255)}
FEUER = ((206, 14, 5, 5, (255, 90, 120)), (212, 43, 3, 3, (255, 214, 60)), (226, 25, 4, 4, (110, 220, 255)), (232, 59, 3, 3, (255, 130, 220)), (246, 10, 5, 5, (130, 240, 130)), (250, 40, 3, 3, (255, 150, 60)))


def extra(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 12, HIMMEL)
        for x, y in ((3, 2), (31, 1), (47, 2)):
            b.setze(x, y, (190, 200, 250))
        b.rechteck(0, 12, 64, 2, WASSER)
        b.rechteck(0, 14, 64, 2, WASSER_D)
    himmelsfeuer(bild, f, FEUER, HIMMEL)
    for b in (bild, leer):
        b.rechteck(0, 10, KANTE, 1, EIS)
        b.rechteck(0, 11, KANTE + 1, 1, EIS)
        b.rechteck(0, 12, KANTE - 1, 4, EIS_D)
    # die Zahl am Himmel
    zahl = "3" if f < SPRUNG[0] + FLUG else "2" if f < SPRUNG[1] + FLUG else "1" if f < SPRUNG[2] + FLUG else None
    if zahl:
        ziffer(bild, zahl, 60, 6, FARBE[zahl])
    fertig = f >= SPRUNG[2] + FLUG + 8
    platz = [22, 13, 4]
    for k in range(3):
        t = SPRUNG[k]
        if f < t:
            x, y = platz[k], 9                          # wer noch da ist, rückt auf
            for j in range(k):
                x = x + 9 * wegpunkt(f, ((SPRUNG[j] + 10, 0), (SPRUNG[j] + 22, 1)))
            geht = any(SPRUNG[j] + 10 <= f < SPRUNG[j] + 22 for j in range(k))
            h = (f // 3) % 2 if geht else huepft(f - t + 10, 1, 5) if t - 10 <= f and k < 2 else 0
            if k == 2 and TIPPT <= f < ANLAUF:          # er beugt sich vor, tippt ins Wasser und zuckt zurück
                u = (f - TIPPT) % 20
                x += 2 if u < 8 else (f // 2) % 2
                if u < 6:
                    for tx, ty in ((26, 9), (27, 10), (28, 11)):      # das ausgestreckte Bein
                        bild.setze(tx, ty, (255, 150, 30))
                if WINKT <= f or u >= 8:
                    tropfen(bild, f, round(x) + 3, 2, (170, 226, 255))
            if k == 2 and f >= ANLAUF:                  # Anlauf nehmen
                x = wegpunkt(f, ((ANLAUF, 22), (ANLAUF + 7, 16), (t, 24)))
                h = (f // 2) % 2
            pingu(bild, x, y - h, f, versatz=9 * k, staunt=k == 2 and f > TIPPT)
        elif f < t + FLUG:                              # im hohen Bogen hinein
            p = (f - t) / FLUG
            x0 = 24 if k == 2 else 22
            pingu(bild, x0 + (ZIEL[k] - x0) * p, max(7, round(9 + 8 * p - 5.5 * math.sin(math.pi * p) * (1 - 0.3 * p))), f, staunt=True)
        else:                                           # er schwimmt, nur der Kopf und die Schultern schauen heraus
            u = f - t - FLUG
            if u > 6:
                y = 15 - huepft(f + 4 * k, 1, 9) if fertig else 14 - huepft(f + 5 * k, 2, 8) if WINKT <= f < SPRUNG[2] else 15 + (f // 8 + k) % 2
                pingu(bild, ZIEL[k], y, f, links=k < 2 and not fertig, froh=fertig, versatz=9 * k)
    bild.rechteck(KANTE + 1, 12, 64, 2, WASSER)         # das Wasser liegt vor ihnen, es spritzt beim Platschen
    bild.rechteck(KANTE + 1, 14, 64, 2, WASSER_D)
    for k in range(4):
        x = KANTE + 3 + (k * 11 + f // 6) % (62 - KANTE)
        bild.rechteck(x, 13 + k % 2 * 2, 3, 1, GLANZ)
    for k in range(3):
        spritzer(bild, ZIEL[k], 11, f - SPRUNG[k] - FLUG, (220, 240, 255), 9 if k == 2 else 6, 2.4 if k == 2 else 1.8, 16)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 208)

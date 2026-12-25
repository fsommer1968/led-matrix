"""Das kleine Haus holt tief Luft, und aus seinem Schornstein steigt Rauch, der wird am Himmel zu einer großen 3. Es holt noch einmal Luft, und es wird eine 2 und dann eine 1. Zuletzt pustet es einen dicken runden Ring, das ist die Null, und mitten darin platzt das Feuerwerk, und das Haus lacht."""
import math

from szene import szene
from _brotdose import himmelsfeuer
from _buehne import scheibe
from _form import anteil
from _fundstuecke import DREI, ZWEI
from _gestalten import huepft, maus
from _kramkiste import winternacht
from _raffen import gerafft
from _raritaeten import ring
from _stell import zu
from _stoeberkiste import EINS

NAME = "schornstein_pustet_zahlen"
TITEL = "Das Haus pustet Zahlen"
MODELL = "Opus 5.6"

NACHT = (14, 22, 84)
WAND, WAND_H, DACH, DACH_D, ZIEGEL = (220, 104, 96), (240, 134, 116), (246, 249, 255), (176, 196, 244), (170, 84, 110)
RAUCH, RAUCH_H = (206, 216, 248), (250, 252, 255)
HX, KX = 13, 21                                         # Mitte vom Haus, Schornstein
ZX = 47                                                 # Mitte der Zahlen
ATEM = (10, 72, 134, 196)                               # wann es jeweils Luft holt
HOLT, PUSTET, BLEIBT = 14, 32, 50
FEUER, ENDE = 246, 318


def haus(b, f, voll, pustet, froh):
    """Verschneites Häuschen mit Gesicht: zwei Fenster sind die Augen, die Tür ist der Mund; voll 0 bis 1 = so dick sind die Backen."""
    d = 1 if voll > 0.5 else 0
    x0, x1 = HX - 9 - d, HX + 9 + d
    b.rechteck(x0, 6, x1 - x0 + 1, 8, WAND)
    b.rechteck(x0, 7, x1 - x0 + 1, 1, WAND_H)
    hoch = 1 if voll > 0.8 else 0                       # das Dach hebt sich beim Luftholen
    b.rechteck(KX - 1, 1 - hoch, 4, 6, ZIEGEL)
    b.rechteck(KX - 2, 1 - hoch, 6, 1, DACH)
    for k in range(4):
        h = 11 + d - 3 * k
        b.rechteck(HX - h, 6 - k - hoch, 2 * h + 1, 1, DACH_D if k == 0 else DACH)
    for s in (-1, 1):                                   # Augen
        ex = HX + s * 5 - 1
        b.rechteck(ex, 8, 3, 3, (255, 232, 130))
        if voll > 0.3 and not pustet or froh and (f // 10) % 2 or zu(f, 56, 12):
            b.rechteck(ex, 8, 3, 2, WAND)
            b.rechteck(ex, 10, 3, 1, (90, 30, 60))
        else:
            b.rechteck(ex + 1, 8, 1, 2, (60, 30, 80))
        if voll > 0.4:                                  # rote Backen
            b.rechteck(HX + s * 8 - (s < 0), 11, 2, 2, (255, 170, 160))
    if pustet:
        b.rechteck(HX - 1, 11, 3, 2, (90, 24, 60))
    elif froh:
        b.rechteck(HX - 2, 11, 5, 1, (90, 24, 60))
        b.rechteck(HX - 1, 12, 3, 1, (255, 130, 150))
    elif voll > 0.4:
        b.rechteck(HX - 1, 12, 3, 1, (90, 24, 60))
    else:
        b.rechteck(HX - 2, 12, 5, 1, (90, 24, 60))


def rauchzug(b, u, ziel):
    """Wölkchen ziehen vom Schornstein im Bogen zum Ort der Zahl; u = Bilder seit dem Pusten."""
    for k in range(7):
        p = (u - 1.6 * k) / 14
        if 0 <= p < 1:
            x = KX + 1 + (ziel - KX - 1) * p ** 1.2
            y = 1.2 + 5.6 * p ** 1.6 + 0.6 * math.sin(p * 6 + k)
            scheibe(b, x, max(0, y), 1.3 + 0.9 * p, RAUCH if k % 2 else RAUCH_H)


def zahl(b, muster, p, weg, x, y0=2):
    """Die Zahl entsteht Punkt für Punkt aus Rauch (p von 0 bis 1) und verweht wieder (weg von 0 bis 1)."""
    for r, z in enumerate(muster):
        for c, q in enumerate(z):
            if q == "y":
                h = ((r * 7 + c * 5) % 17) / 17
                if h < p and h >= weg:
                    d = round(weg * 5)
                    kante = c == 0 or z[c - 1] != "y" or r == 0 or muster[r - 1][c] != "y"
                    b.setze(x - 3 + c + d, y0 + r - round(weg * 3), RAUCH_H if kante else RAUCH)


def extra(bild, f, leer):
    winternacht(bild, leer, ((38, 4), (3, 1), (62, 12)))
    himmelsfeuer(bild, f, ((FEUER, ZX, 7, 3, (255, 90, 120)), (FEUER + 16, 59, 4, 4, (110, 220, 255)),
                           (FEUER + 32, ZX, 7, 3, (130, 240, 130)), (FEUER + 46, 59, 5, 4, (255, 130, 220))), NACHT)
    voll, pustet = 0, False
    for k, t in enumerate(ATEM):
        u = f - t
        if 0 <= u < HOLT:
            voll = u / HOLT
        elif HOLT <= u < HOLT + 14:
            voll, pustet = 0.5, True
        if u >= HOLT:
            rauchzug(bild, u - HOLT, ZX)
            p = anteil(u, PUSTET, PUSTET + 7)
            weg = anteil(u, BLEIBT + 4, BLEIBT + 14) if k < 3 else 0
            if k < 3:
                if u < BLEIBT + 14:
                    zahl(bild, (DREI, ZWEI, EINS)[k], p, weg, ZX)
            elif p > 0:                                 # der dicke runde Ring ist die Null
                r = 2.5 + 3.2 * p
                ring(bild, ZX, 7, r, r, RAUCH_H, 1.7)
    froh = f >= FEUER
    haus(bild, f, voll, pustet, froh)
    maus(bild, 32, 13 - (huepft(f, 2, 9) if froh else 0), f, schal=(255, 214, 60))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 212)

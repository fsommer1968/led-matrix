"""Der große Bär ist an Silvester eingeschlafen. Da springt ein Schaf über den Zaun, und darüber steht eine 3, und das nächste springt mit einer 2 und das letzte mit einer 1, und mit jedem gehen ihm die Augen ein Stück weiter auf. Denn wer Schafe rückwärts zählt, wird wach, und bei null platzt das Feuerwerk."""
import math

from szene import szene
from _brotdose import himmelsfeuer, ziffer
from _fundgrube import schaf
from _kramkiste import winternacht
from _raffen import gerafft
from _stoeberkiste import BRAUN, DUNKEL, baergesicht
from _zettelkasten import schlafz

NAME = "schafe_zaehlen_rueckwaerts"
TITEL = "Schafe rückwärts zählen"
MODELL = "Opus 5.6"

NACHT, GOLD, HOLZ, HOLZ_D = (14, 22, 84), (255, 214, 60), (206, 130, 80), (150, 84, 60)
BX, ZX = 49, 25                                         # der Bär, der Zaun
SPRUNG = ((24, "3"), (74, "2"), (124, "1"))
DAUER, WACH, FEUER, ENDE = 46, 176, 182, 292


def zaun(b):
    for y in (10, 12):
        b.rechteck(ZX - 5, y, 11, 1, HOLZ_D)
    for x in (ZX - 4, ZX - 1, ZX + 2):
        b.rechteck(x, 9, 2, 5, HOLZ)


def bahn(u):
    """Weg eines Schafs: Anlauf, Sprung über den Zaun, dann läuft es hinter dem Bären davon; u = Bilder seit dem Anfang."""
    if u < 16:
        return -6 + 22 * u / 16, 13 - (u // 3) % 2, True
    if u < 32:
        p = (u - 16) / 16
        return 16 + 18 * p, 13 - 6 * 4 * p * (1 - p), False
    return 34 + (u - 32) * 1.2, 13 - (u // 3) % 2, True


def augen(b, offen, blick):
    """Augen des Bären, offen = 0 (zu) bis 4 (weit) Zeilen."""
    for s in (-1, 1):
        ex = BX + 6 * s
        if offen <= 0:
            b.rechteck(ex - 2, 7, 5, 1, DUNKEL)
            continue
        for y in range(8 - offen, 8):
            w = 5 if 4 <= y <= 6 else 3
            b.rechteck(ex - w // 2, y, w, 1, (255, 255, 255))
        b.rechteck(ex - 1 + blick, 8 - min(3, offen), 2, min(3, offen), DUNKEL)
        if offen < 4:                                   # das schwere Lid
            b.rechteck(ex - 2, 7 - offen, 5, 1, (128, 68, 40))


def extra(bild, f, leer):
    winternacht(bild, leer, ((17, 1),))
    zaun(bild)
    offen = 0
    for k, (t, z) in enumerate(SPRUNG):
        u = f - t
        if 0 <= u < DAUER + 20:
            x, y, geht = bahn(u)
            if x < 62:
                schaf(bild, x, round(y), f, links=False, geht=geht)
        if 16 <= u < (SPRUNG[k + 1][0] - t if k < 2 else WACH - t):
            ziffer(bild, z, 7, 7, GOLD)
        if u >= 26:
            offen = k + 1
    wach = f >= WACH
    if wach:
        offen = 4
    # der Bär
    hebt = round(0.7 + 0.7 * math.sin(f / 9)) if offen == 0 else 0
    feiert = f >= FEUER + 10
    y0 = 8 + (hebt if offen == 0 else 0)
    baergesicht(bild, BX, y0, augen="froh" if feiert and (f // 12) % 3 == 0 else "ohne", mund="lacht" if feiert else "o" if wach else "froh", nase=DUNKEL)
    if not (feiert and (f // 12) % 3 == 0):
        for s in (-1, 1):                               # die Augen von baergesicht verdecken
            bild.rechteck(BX + 6 * s - 1, y0 - 3, 3, 3, BRAUN)
        if offen == 0:
            for s in (-1, 1):
                bild.rechteck(BX + 6 * s - 2, y0 - 1, 5, 1, DUNKEL)
        else:
            augen(bild, offen, -1 if not feiert else 0)
    bild.rechteck(0, 14, 64, 1, (238, 242, 255))
    bild.rechteck(0, 15, 64, 1, (150, 168, 226))
    if f < SPRUNG[0][0] + 24:
        schlafz(bild, f, 28, 2)
    himmelsfeuer(bild, f, ((FEUER, 9, 5, 5, (255, 90, 120)), (FEUER + 10, 26, 5, 4, (90, 220, 255)), (FEUER + 30, 7, 6, 4, GOLD),
                           (FEUER + 40, 22, 4, 4, (255, 130, 220)), (FEUER + 62, 10, 5, 5, (130, 240, 130)), (FEUER + 72, 26, 5, 4, (255, 150, 60))), NACHT)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 208)

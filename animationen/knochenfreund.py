"""Der Hund buddelt im Schnee einen Knochen aus, dann noch einen und noch einen, und wirft alle hinter sich, dort setzen sie sich heimlich zusammen. Als er sich umdreht, steht ein riesiges Gerippe mit langem Hals da, es senkt den Kopf, wedelt mit dem Schwanz und will Stöckchen holen spielen."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import draussen, huepft, weich
from _figurinen import bogen
from _raffen import gerafft
from _truhe import hund

NAME = "knochenfreund"
TITEL = "Der größte Knochen"
MODELL = "Opus 5.6"

NACHT, BEIN, BEIN_D = (24, 34, 104), (255, 250, 232), (170, 170, 206)
WIRFT0, TAKT, TEILE = 16, 17, 7
FERTIG, DREHT, SENKT, STOCK, FLIEGT, HOLT, BRINGT, ENDE = 138, 146, 160, 182, 194, 206, 226, 254
HX = 13                                                 # hier buddelt der Hund


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for b in (bild, leer):
        for x, y in ((2, 3), (24, 1), (60, 2)):
            b.setze(x, y, (180, 190, 240))
        for k, h in enumerate((7, 6, 4)):               # der Schneehaufen links
            b.rechteck(0, 13 - k, h, 1, (225, 232, 250))


def knochen(b, x, y, quer=True):
    x, y = round(x), round(y)
    if quer:
        b.rechteck(x - 2, y, 5, 1, BEIN)
        for s in (-3, 3):
            b.setze(x + s, y - 1, BEIN)
            b.setze(x + s, y + 1, BEIN)
    else:
        b.rechteck(x, y - 2, 1, 5, BEIN)
        for s in (-3, 3):
            b.setze(x - 1, y + s, BEIN)
            b.setze(x + 1, y + s, BEIN)


def gerippe(b, n, f, kx, ky, wedelt, froh, dx=0):
    """Gerippe mit langem Hals, Kopf bei (kx, ky); n = wie viele Teile schon da sind."""
    if n > 0:                                           # Rückgrat
        for x in range(36, 54):
            b.setze(x + dx, 6 + (1 if x in (36, 37, 52, 53) else 0), BEIN)
    if n > 1:                                           # Rippen
        for k in range(5):
            x = 39 + 3 * k
            b.rechteck(x + dx, 7, 1, 3 if k in (0, 4) else 4, BEIN)
            if k < 4:
                b.setze(x + 1 + dx, 10 if k in (0, 3) else 11, BEIN_D)
    if n > 2:                                           # Vorderbein
        b.rechteck(38 + dx, 8, 1, 5, BEIN)
        b.rechteck(36 + dx, 13, 3, 1, BEIN)
        b.setze(37 + dx, 10, BEIN)
    if n > 3:                                           # Hinterbein
        b.rechteck(52 + dx, 8, 1, 5, BEIN)
        b.rechteck(50 + dx, 13, 3, 1, BEIN)
        b.setze(53 + dx, 10, BEIN)
    if n > 4:                                           # Schwanz
        for k in range(9):
            w = 1.6 * math.sin(f * 0.5) * k / 8 if wedelt else 0
            b.setze(54 + k + dx, 7 + k * 0.55 - (k * 0.9 if wedelt else 0) + w, BEIN if k % 3 < 2 else BEIN_D)
    if n > 5:                                           # Hals
        for k in range(12):
            p = k / 11
            x = 36 + dx + (kx + 3 - 36 - dx) * p
            y = 7 + (ky + 1 - 7) * p + 1.6 * math.sin(p * math.pi)
            b.setze(x, y, BEIN if k % 3 < 2 else BEIN_D)
            if k % 3 == 0:
                b.setze(x, y - 1, BEIN)
    if n > 6:                                           # Kopf
        kx, ky = round(kx), round(ky)
        b.rechteck(kx - 2, ky - 1, 6, 2, BEIN)
        b.rechteck(kx - 3, ky, 6, 1, BEIN)
        auf = 1 if froh and (f // 6) % 2 else 0
        b.rechteck(kx - 3, ky + 1 + auf, 5, 1, BEIN_D)
        b.setze(kx + 1, ky, (40, 220, 255))
        b.setze(kx + 1, ky - 1, (24, 30, 80))


def extra(bild, f, leer):
    n = sum(f >= WIRFT0 + TAKT * k + 14 for k in range(TEILE))
    froh = f >= SENKT + 8
    p = weich(f, SENKT, SENKT + 14)
    kx, ky = 27, 2 + 6 * p
    if f >= FLIEGT:
        ky = 8 - 5 * weich(f, FLIEGT, FLIEGT + 8)
    if f >= BRINGT - 4:
        ky = 3 + 5 * weich(f, BRINGT - 4, BRINGT + 6)
    wackelt = 1 if n and any(0 <= f - WIRFT0 - TAKT * k - 14 < 4 for k in range(TEILE)) else 0
    gerippe(bild, n, f, kx, ky, froh, froh, wackelt)
    # die Knochen fliegen über ihn hinweg nach hinten
    ziele = ((45, 6), (45, 9), (38, 10), (52, 10), (58, 8), (32, 6), (27, 3))
    for k, (zx, zy) in enumerate(ziele):
        u = f - WIRFT0 - TAKT * k
        if 0 <= u < 14:
            x, y = bogen(u / 14, 7, 9, zx, zy, 5)
            knochen(bild, x, max(1, y), (u // 3) % 2 == 0)
    # der Hund
    graebt = f < FERTIG
    if graebt:
        hund(bild, HX, 13, f, links=True, schnuppert=True, geht=True)
        for k in range(4):                              # Schnee spritzt
            u = (f + 3 * k) % 12
            bild.setze(7 - k + u * 0.7, 11 - u * 0.9 + u * u * 0.09, (235, 240, 255))
    elif f < DREHT:
        hund(bild, HX, 13, f, links=True)
    else:
        x, y = HX - 4 * weich(f, DREHT + 2, DREHT + 8) + 2 * weich(f, SENKT + 10, SENKT + 20), 13
        if DREHT + 2 <= f < DREHT + 8:
            y -= 2
        if froh:
            y -= huepft(f, 1, 7)
        hund(bild, x, y, f, froh=froh)
    if DREHT <= f < SENKT + 6:
        ausruf(bild, 17, 1)
    # Stöckchen: ein Knochen liegt da, fliegt nach rechts, und das Gerippe hat ihn wieder
    if STOCK <= f < FLIEGT:
        knochen(bild, 21, 12)
    elif FLIEGT <= f < HOLT:
        x, y = bogen((f - FLIEGT) / (HOLT - FLIEGT), 21, 11, 25, 4, 3)
        knochen(bild, x, max(1, y), (f // 3) % 2 == 0)
    elif HOLT <= f:
        knochen(bild, kx - 3, ky + 1, True)
    if f >= STOCK:
        herz(bild, 44, 0 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 220)

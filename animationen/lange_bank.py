"""Vor dem neuen Jahr liegt noch so viel herum, doch der Bär schiebt ein Päckchen nach dem anderen auf die lange Bank, sie rutschen bis ans andere Ende und stapeln sich dort, und er lehnt sich zufrieden zurück. Da kippt die Bank wie eine Wippe, und er fliegt in hohem Bogen mitten auf den Haufen."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import draussen, huepft, weich
from _figurinen import paket
from _raffen import gerafft
from _sammelsurium import BAERCHEN, BCF, baerchen
from _stell import bluete
from _werkbank import gedreht

NAME = "lange_bank"
TITEL = "Auf die lange Bank geschoben"
MODELL = "Opus 5.6"

HIMMEL = (30, 36, 110)
HOLZ, HOLZ_D = (226, 146, 84), (150, 90, 62)
ACHSE = 24                                              # um dieses Bein kippt die Bank
# Farbe, Band, Platz am anderen Ende
PAKETE = (((255, 70, 90), (255, 235, 130), 46, 8), ((80, 190, 255), (255, 255, 255), 40, 8), ((120, 220, 100), (255, 70, 90), 46, 4), ((255, 200, 60), (230, 60, 160), 40, 4))
TAKT, KNARRT, KIPPT, LANDET, ENDE = 28, 134, 152, 176, 254
T0 = 10


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for t, x, y, c in ((198, 10, 5, (255, 90, 100)), (210, 24, 4, (100, 220, 255)), (224, 12, 6, (255, 220, 70))):
        bluete(bild, f, t, x, y, c, HIMMEL, 5)


def neigung(f):
    if f < KIPPT:
        return 0.02 if KNARRT <= f and (f // 4) % 2 else 0
    k = 0.17 * weich(f, KIPPT, KIPPT + 6)
    return k * (1 - weich(f, LANDET - 8, LANDET + 4))


def extra(bild, f, leer):
    n = neigung(f)

    def tief(x):
        return round((x - ACHSE) * n)
    # die Beine
    bild.rechteck(ACHSE - 1, 10, 3, 4, HOLZ_D)
    b1 = tief(6)
    bild.rechteck(5, 10 + b1, 3, 4, HOLZ_D)
    # Päckchen auf der Bank
    for k, (c, d, zx, zy) in enumerate(PAKETE):
        t = T0 + TAKT * k
        u = f - t
        if u < 0:
            continue
        if f < KIPPT + 5:
            if u < 8:                                   # plumps, da ist schon wieder eins
                x, y = 17, -2 + 10 * (u / 8) ** 2
            elif u < 14:
                x, y = 17, 8
            else:
                p = weich(u, 14, 26)
                x, y = 17 + (zx - 17) * p, 8
                if zy < 8:                              # hüpft auf die anderen hinauf
                    y = 8 - 4 * weich(u, 17, 21)
            paket(bild, x, y + tief(x), 5, 4, c, d)
        else:                                           # alles rutscht hinunter
            p = weich(f, KIPPT + 5, KIPPT + 16)
            ex, ey = ((49, 13), (55, 13), (61, 13), (52, 9))[k]
            sx, sy = zx, zy + tief(zx)
            paket(bild, sx + (ex - sx) * p, sy + (ey - sy) * p * p, 5, 4, c, d)
    # die lange Bank
    for x in range(3, 50):
        bild.rechteck(x, 9 + tief(x), 1, 1, HOLZ)
    # der Bär
    if f < KIPPT:
        schiebt = any(14 <= f - (T0 + TAKT * k) < 20 for k in range(4))
        ruht = T0 + TAKT * 3 + 22 <= f < KNARRT + 4
        baerchen(bild, 8, 8, f, zu_=ruht, froh=False, staunt=f >= KNARRT + 4)
        if schiebt:
            bild.rechteck(11, 5, 5, 2, (190, 114, 54))
        elif ruht:                                      # die Pfoten hinter dem Kopf
            bild.rechteck(3, 4, 2, 2, (190, 114, 54))
            bild.rechteck(12, 4, 2, 2, (190, 114, 54))
        if f >= KNARRT + 4:
            ausruf(bild, 17, 1, (255, 90, 90))
    elif f < LANDET:
        u = (f - KIPPT) / (LANDET - KIPPT)
        if u < 0.2:
            baerchen(bild, 8, max(6, 8 + tief(8)), f, staunt=True)
        else:
            p = (u - 0.2) / 0.8
            x, y = 8 + 47 * p, 3 + 3 * p * p
            z = list(BAERCHEN)
            z[4] = ".bkkkb."
            gedreht(bild, x, y, z, BCF, 2 * math.pi * p)
    else:
        dumm = f < LANDET + 24
        yb = 9 if dumm else 9 - huepft(f, 1, 8)
        baerchen(bild, 57, yb, f, staunt=dumm and f < LANDET + 10, froh=not dumm)
    # Staub beim Aufprall
    if LANDET <= f < LANDET + 8:
        for k in range(6):
            w = math.pi * k / 5
            r = 5 + (f - LANDET)
            bild.setze(55 + r * math.cos(w), 12 - 0.6 * r * math.sin(w), (220, 230, 255))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

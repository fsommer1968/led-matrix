"""Das Feuerwerk ist viel zu schnell vorbei, da schiebt die Maus den Zeiger der großen Uhr einfach zurück. Die Funken fliegen wieder zusammen, die Raketen sinken rückwärts in den Schnee, und alles geht noch einmal los, diesmal doppelt so groß."""
import math

from szene import eff, gestalt, szene
from _buehne import draussen, rakete, scheibe, weich

NAME = "feuerwerk_rueckwaerts"
TITEL = "Feuerwerk rückwärts"
MODELL = "Opus 5.6"

HIMMEL = (14, 20, 78)
RAND, BLATT, STRICH, ZEIGER, ROT, STAB = (200, 60, 70), (255, 250, 230), (150, 140, 170), (24, 20, 56), (235, 40, 60), (170, 120, 70)
UX, UY = 8, 7
RAKETEN = [(6, 34, 5, (255, 80, 90)), (20, 45, 4, (255, 215, 60)), (34, 57, 5, (90, 215, 255))]   # Start, x, y, Farbe
LANG = 78                                               # so lange dauert das ganze Feuerwerk
VORBEI, SPRINGT, GREIFT, ZURUECK, NOCHMAL, ENDE = 82, 98, 108, 152, 164, 250


def spielzeit(f):
    """Zeit im Feuerwerk: vorwärts, dann rückwärts, dann noch einmal vorwärts."""
    if f < VORBEI:
        return max(0, f - 4)
    if f < GREIFT:
        return LANG
    if f < ZURUECK:
        return LANG * (1 - (f - GREIFT) / (ZURUECK - GREIFT))
    if f < NOCHMAL:
        return 0
    return min(LANG, f - NOCHMAL)


def winkel(f):
    return 90 * spielzeit(f) / LANG                     # von zwölf Uhr bis Viertel nach


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)


def uhr(bild, f):
    scheibe(bild, UX, UY, 7.1, RAND)
    scheibe(bild, UX, UY, 6, BLATT)
    for dx, dy in ((0, -5), (5, 0), (0, 5), (-5, 0)):
        bild.setze(UX + dx, UY + dy, STRICH)
    w = math.radians(winkel(f))
    for k in range(1, 11):
        x, y = UX + k / 2 * math.sin(w), UY - k / 2 * math.cos(w)
        bild.setze(x, y, ZEIGER)
        if k < 9:
            bild.setze(x + (0 if w > 0.8 else 1), y + (1 if w > 0.8 else 0), ZEIGER)
    bild.rechteck(UX, UY, 1, 1, ROT)
    bild.rechteck(UX - 4, 14, 2, 1, RAND)
    bild.rechteck(UX + 3, 14, 2, 1, RAND)


def spitze(f):
    w = math.radians(winkel(f))
    return UX + 5.5 * math.sin(w), UY - 5.5 * math.cos(w)


def maus(bild, f):
    sx, sy = spitze(f)
    links = True
    if f < SPRINGT:
        x, y = 22, 13
        hop = 1 if 20 < f < VORBEI - 8 and (f // 6) % 2 else 0
        links = f >= VORBEI
        y -= hop
    elif f < GREIFT:
        p = (f - SPRINGT) / (GREIFT - SPRINGT)
        x, y = 22 + (sx + 5 - 22) * p, 13 + (sy + 4 - 13) * p - 5 * p * (1 - p)
    elif f < ZURUECK:                                   # sie stemmt den Zeiger vor sich her nach oben
        x, y = sx + 5 + (1 if (f // 3) % 2 else 0), max(5, sy + 4)
    elif f < NOCHMAL:
        p = (f - ZURUECK) / (NOCHMAL - ZURUECK)
        x, y = UX + 6 + 9 * p, 5 + 8 * p * p
    else:
        x, y, links = 23, 13 - (1 if (f // 5) % 2 else 0), False
    z, c = gestalt("maeuschen", "steht")
    bild.figur(round(x) - 4, max(0, round(y) - len(z) + 1), z, c, spiegeln=links)


def extra(bild, f, leer):
    t = spielzeit(f)
    gross = f >= NOCHMAL
    for start, x, y, c in RAKETEN:                      # wartende Raketen im Schnee
        if t <= start:
            bild.rechteck(x, 9, 2, 1, (255, 255, 255))
            bild.rechteck(x, 10, 2, 2, c)
            bild.rechteck(x, 12, 1, 2, STAB)
        elif t < start + 14:                            # unterwegs, vorwärts wie rückwärts
            p = (t - start) / 14
            yy = round(9 - (9 - y) * p)
            bild.rechteck(x, yy, 2, 1, (255, 255, 255))
            bild.rechteck(x, yy + 1, 2, 2, c)
            if yy + 3 < 14:
                bild.rechteck(x, yy + 3, 1, 2 if yy + 4 < 14 else 1, (255, 200, 60))
        else:
            u = t - start - 14
            r = 6 if gross else 4
            if u < 28:
                weit = min(r, 1 + u * 0.5)
                hell = 1 if u < 16 else 0.55 if u < 22 else 0.3
                for k in range(12 if gross else 8):
                    w = k * math.pi / (6 if gross else 4) + x
                    for q in ((1, 0.55) if gross else (1,)):
                        farbe = c if q == 1 else (255, 250, 210)
                        bild.setze(x + 0.5 + weit * q * math.cos(w), y + weit * q * math.sin(w), tuple(round(a * hell + b * (1 - hell)) for a, b in zip(farbe, HIMMEL)))
    uhr(bild, f)
    maus(bild, f)


bilder = szene("kammer", [], [eff("frage", VORBEI, 14, 27, 3), eff("ausruf", ZURUECK + 2, 14, 28, 2), eff("herz", NOCHMAL + 56, 22, 27, 4)], ende=ENDE, hinten=hinten, extra=extra)

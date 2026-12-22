"""Das Kind pustet eine riesige Seifenblase, sie stülpt sich über den kleinen Hund und trägt ihn hinauf bis mitten ins Feuerwerk. Da setzt sich ein neugieriger Vogel darauf, plopp, und der Hund landet weich auf dem Schneemann und trägt nun selbst den Zylinder."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import huepft, scheibe, weich
from _figurinen import KIND, KINDF
from _form import mal
from _raffen import gerafft
from _schwenk import Blick
from _stell import zu
from _strahlen import strahlen

NAME = "blasenhund"
TITEL = "Der Hund in der Seifenblase"
MODELL = "Opus 5.6"

NACHT, SCHNEE, SCHATTEN = (20, 26, 96), (228, 236, 252), (128, 146, 206)
HUND = ["oo...oo", "oofffoo", "ofkfkfo", ".ffnff.", ".fffff.", ".fffff.", ".ff.ff."]
FROH = HUND[:3] + [".ffnff.", ".ffrff.", ".fffff.", ".ff.ff."]
HF = {"o": (196, 112, 58), "f": (250, 226, 180), "k": (24, 14, 34), "n": (40, 20, 40), "r": (255, 90, 120)}
VOGEL = (["r....", ".rrr.", ".rrkr", "rrwwo", ".www."], ["..rr.", ".rrkr", "rrwwo", ".www."])
VF = {"r": (240, 70, 60), "k": (20, 14, 40), "w": (255, 236, 220), "o": (255, 190, 50)}
BLASE, GLANZ_, INNEN = (150, 225, 255), (255, 255, 255), (34, 54, 134)
HOCH = 34                                               # so viele Zeilen steigt die Blase
KX, HX, SX = 7, 22, 47                                  # Kind, Hund, Schneemann
PUSTET, UEBER, STEIGT, OBEN, VOGEL_K, PLOPP, UNTEN, HUT, ENDE = 14, 52, 66, 112, 136, 164, 184, 194, 254


def blase_ort(f):
    """(x, Höhe, Halbmesser)"""
    r = 1.5 + 4.9 * weich(f, PUSTET, UEBER - 10)
    if f < UEBER:
        p = weich(f, UEBER - 12, UEBER)
        return KX + 6 + r + (HX - KX - 6 - r) * p, 8.5 + 1.2 * p, r
    x = HX + (SX - HX) * weich(f, STEIGT, OBEN + 6)
    y = 9.7 - (HOCH + 2) * weich(f, STEIGT, OBEN)
    return x + 0.8 * math.sin(f * 0.12), y + 0.6 * math.sin(f * 0.17), 6.4


def blick_y(f):
    if f < PLOPP:
        return -HOCH * weich(f, STEIGT, OBEN)
    return -HOCH * (1 - weich(f, PLOPP + 4, UNTEN))


def hund(b, x, y, f, froh=False):
    z = list(FROH if froh else HUND)
    if zu(f, 40, 12) or froh and (f // 9) % 2:
        z[2] = "offfffo"
    mal(b, x + 0.5, y, z, HF)


def schneemann(b, x, y, ganz):
    """Schneemann, 9 breit; ganz = mit Kopf und Zylinder, sonst sitzt da der Hund."""
    scheibe(b, x, y - 3, 3.4, (250, 252, 255))
    b.rechteck(x - 4, y, 9, 1, (206, 218, 246))
    b.setze(x, y - 4, (60, 60, 110))
    b.setze(x, y - 2, (60, 60, 110))
    if ganz:
        scheibe(b, x, y - 7, 2.3, (250, 252, 255))
        b.setze(x - 1, y - 8, (30, 20, 50))
        b.setze(x + 1, y - 8, (30, 20, 50))
        b.rechteck(x - 1, y - 7, 2, 1, (255, 140, 40))
        zylinder(b, x, y - 10)


def zylinder(b, x, y):
    x, y = round(x), round(y)
    b.rechteck(x - 3, y, 7, 1, (112, 84, 190))
    b.rechteck(x - 2, y - 3, 5, 3, (112, 84, 190))
    b.rechteck(x - 2, y - 1, 5, 1, (240, 60, 90))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, NACHT)
    leer.rechteck(0, 14, 64, 1, SCHNEE)
    leer.rechteck(0, 15, 64, 1, SCHATTEN)
    b = Blick(bild, 0, blick_y(f))
    b.rechteck(0, 14, 64, 1, SCHNEE)
    b.rechteck(0, 15, 64, 1, SCHATTEN)
    for x, y in ((14, -4), (36, -9), (57, -6), (24, -18), (60, -20), (6, -14), (30, 2)):
        b.setze(x, y, (180, 190, 240))
    for t, x, y, c in ((92, 14, -20, 0), (102, 30, -28, 1), (114, 12, -29, 2), (126, 27, -23, 3), (140, 10, -27, 1), (150, 28, -28, 0), (206, 28, 4, 2), (220, 18, 4, 0)):
        strahlen(b, f, t, x, y, (((255, 240, 150), (255, 80, 110)), ((200, 250, 255), (90, 170, 255)), ((230, 255, 170), (90, 230, 130)), ((255, 220, 255), (220, 110, 255)))[c], 5, NACHT, 28)
    # Schneemann
    sitzt = f >= UNTEN
    if f < STEIGT + 40 or f >= PLOPP + 4:
        schneemann(b, SX, 13, ganz=not sitzt)
    # das Kind mit dem Pustering
    z = list(KIND)
    if PUSTET <= f < UEBER - 10:
        z[3] = ".hhhh."
        z[5] = "bbbbbh"
        b.rechteck(KX + 3, 8, 2, 1, (240, 90, 200))
    elif f >= STEIGT:
        if (f // 6) % 2:
            z[5], z[6] = "hbbbbh", ".bbbb."
    if zu(f, 44, 6) or f >= HUT and (f // 9) % 2:
        z[3] = ".hhhh."
    if f < STEIGT + 40 or f >= PLOPP + 6:
        mal(b, KX, 13 - (huepft(f, 2, 8) if STEIGT <= f < STEIGT + 40 or f >= HUT else 0), z, KINDF)
    # der Hund am Boden
    x, y, r = blase_ort(f)
    if f < UEBER - 4:
        hund(b, HX, 13 - (huepft(f, 1, 9) if f > PUSTET + 10 else 0), f, froh=f > PUSTET + 10)
    # die Blase
    if PUSTET <= f < PLOPP:
        if r > 3:
            scheibe(b, x, y, r - 0.9, INNEN)
        n = 40
        for k in range(n):
            w = 2 * math.pi * k / n
            c = BLASE if (k + f // 4) % 13 > 3 else (255, 170, 230)
            b.setze(x + r * math.cos(w), y + r * math.sin(w), c)
        if f >= UEBER - 4:
            hund(b, x, y + 3, f, froh=f >= STEIGT + 10)
        b.setze(x - r * 0.55, y - r * 0.6, GLANZ_)
        b.setze(x - r * 0.7, y - r * 0.4, GLANZ_)
    # der Vogel setzt sich darauf – plopp
    if VOGEL_K <= f < PLOPP + 14:
        if f < PLOPP - 6:
            p = weich(f, VOGEL_K, PLOPP - 8)
            vx, vy = 70 + (x + 4 - 70) * p, y - 8 - 2 * math.sin(p * 9) * (1 - p) + 2 * p
            flug = p < 1
        elif f < PLOPP:
            vx, vy, flug = x + 4, y - 6, False
        else:
            u = f - PLOPP
            vx, vy, flug = SX + 4 + u, -HOCH + 3 - u * 0.5, True
        mal(b, vx, max(blick_y(f) + 4, vy), VOGEL[(f // 3) % 2 if flug else 1], VF, links=f < PLOPP)
    if PLOPP <= f < PLOPP + 8:
        u = f - PLOPP
        for k in range(10):
            w = k * math.pi / 5
            b.setze(x + (6 + u * 0.6) * math.cos(w), y + (6 + u * 0.6) * math.sin(w), BLASE)
        ausruf(bild, 38, 3)
    # er fällt genau auf den Schneemann
    if PLOPP <= f:
        if f < UNTEN:
            p = (f - PLOPP) / (UNTEN - PLOPP)
            hy = -HOCH + 13 + (4 + HOCH - 13) * p * p
            hund(b, SX, hy, f)
        else:
            u = f - UNTEN
            hy = 8 + (1 if u < 5 else 0)
            hund(b, SX, hy, f, froh=f >= HUT)
            hz = hy - 6 - (6 * math.sin(math.pi * u / (HUT - UNTEN)) if f < HUT else 0)
            hz = round(hz)                              # der Zylinder hüpft hoch und sinkt auf seinen Kopf
            b.rechteck(SX - 3, hz, 7, 1, (112, 84, 190))
            b.rechteck(SX - 2, hz - 1, 5, 1, (240, 60, 90))
            b.rechteck(SX - 2, hz - 3, 5, 2, (112, 84, 190))
            if u < 8:                                   # Schnee stiebt
                for s in (-1, 1):
                    for k in (1, 2):
                        b.setze(SX + s * (4 + k + u * 0.5), 8 - k * u * 0.4 + u * u * 0.07, SCHNEE)
    if f >= HUT + 6:
        herz(bild, SX - 9, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten), 226)

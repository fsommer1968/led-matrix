"""Der runde Mond ruht sich im leeren Nest auf dem Baum aus, da hält ihn ein kleiner Vogel für sein Ei und setzt sich brütend darauf. Um Mitternacht knackt es, die Schale springt, und lauter kleine Sterne schlüpfen heraus, leuchten als Feuerwerk und fliegen dann brav in einer Reihe hinter ihm her."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import huepft, scheibe, weich
from _figurinen import bogen
from _form import mal
from _pfad import pfad
from _raffen import gerafft
from _stell import platzer, zu
from _strahlen import strahlen
from _zutaten import zett

NAME = "mondei"
TITEL = "Das Ei vom Himmel"
MODELL = "Opus 5.6"

NACHT = (18, 26, 98)
MOND, MOND_D, KRATER, GESICHT = (255, 236, 150), (236, 200, 100), (240, 206, 110), (140, 90, 50)
NEST, NEST_H, STAMM, LAUB = (190, 120, 70), (244, 190, 110), (150, 92, 60), (50, 150, 80)
VOGEL = [".rr..", "rrkro", "rrrr.", ".www."]
FLUG = (["w.rr..", "wwrkro", ".rrrr.", "..ww.."], ["..rr..", ".rrkro", "wwrrr.", "w.ww.."])
VF = {"r": (255, 90, 90), "k": (24, 14, 40), "o": (255, 200, 40), "w": (255, 235, 225)}
SICHEL = ["m......m", "mm....mm", ".mmmmmm.", "..mmmm.."]
NX = 32
SINKT, LIEGT, KOMMT, BRUETET, KNACK, PLATZT, SAMMELT, REIHE, ENDE = 10, 46, 52, 78, 124, 146, 186, 200, 254
STERNE = tuple((NX + 27 * math.cos(math.pi * (1 + (k + 0.5) / 7)), 9 + 7 * math.sin(math.pi * (1 + (k + 0.5) / 7))) for k in range(7))
BUNT = ((255, 215, 70), (255, 110, 150), (120, 215, 255), (160, 240, 130), (255, 215, 70), (240, 140, 255), (255, 160, 60))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, NACHT)


def nest(b):
    b.rechteck(NX - 1, 14, 3, 2, STAMM)
    b.linie(NX - 1, 15, NX - 9, 13, STAMM)
    b.linie(NX + 1, 15, NX + 9, 13, STAMM)
    for x, y in ((NX - 12, 13), (NX + 12, 13), (NX - 15, 15), (NX + 15, 15)):
        scheibe(b, x, y, 1.5, LAUB)
    b.rechteck(NX - 6, 11, 13, 2, NEST)
    b.rechteck(NX - 5, 13, 11, 1, NEST)
    for k in range(-6, 7, 3):
        b.setze(NX + k, 11, NEST_H)
        b.setze(NX + k + 1, 12, NEST_H)


def mond(b, x, y, f, schlaeft=False, risse=0):
    x, y = round(x), round(y)
    scheibe(b, x, y, 4, MOND)
    b.rechteck(x + 2, y - 2, 1, 1, KRATER)
    b.setze(x - 3, y + 1, KRATER)
    if schlaeft or zu(f, 40, 10):
        b.rechteck(x - 2, y, 2, 1, GESICHT)
        b.rechteck(x + 1, y, 2, 1, GESICHT)
    else:
        b.rechteck(x - 2, y - 1, 1, 2, GESICHT)
        b.rechteck(x + 1, y - 1, 1, 2, GESICHT)
    b.rechteck(x - 1, y + 2, 2, 1, GESICHT)
    zick = ((0, -4), (0, -3), (1, -2), (0, -1), (-1, 0), (0, 1), (1, 2), (-2, -2), (-3, -1), (2, -1), (3, 0))
    for dx, dy in zick[:risse]:
        b.setze(x + dx, y + dy, (70, 40, 70))


def vogel(b, x, y, f, fliegt=False, links=False, froh=False):
    z = list(FLUG[(f // 4) % 2] if fliegt else VOGEL)
    if zu(f, 44, 8) or froh and (f // 9) % 2:
        z = [r.replace("k", "r") for r in z]
    mal(b, x, y, z, VF, links)


def sternlein(b, x, y, f, farbe, k):
    """Kleiner Stern mit zwei schlagenden Flügelchen."""
    x, y = round(x), round(y)
    for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
        b.setze(x + dx, y + dy, farbe)
    b.setze(x, y, (255, 255, 235))
    h = (f // 4 + k) % 2
    b.setze(x - 2, y - h, (255, 255, 255))
    b.setze(x + 2, y - h, (255, 255, 255))


def extra(bild, f, leer):
    if f < PLATZT:
        x, y = pfad(f, [(0, 9, 5), (SINKT, 9, 5), (LIEGT, NX, 8)])
        if SINKT < f < LIEGT:
            y -= 3 * math.sin(math.pi * (f - SINKT) / (LIEGT - SINKT))
        wackelt = ((f // 2) % 2) if f >= KNACK else 0
        mond(bild, x + wackelt, y, f, schlaeft=f > LIEGT - 4 and f < KNACK, risse=0 if f < KNACK else (f - KNACK) // 2)
        nest(bild)
        if LIEGT + 4 <= f < BRUETET + 20:
            zett(bild, f, 40, 4)
        # der kleine Vogel
        if KOMMT <= f < BRUETET:
            bx, by = pfad(f, [(KOMMT, 70, 5), (BRUETET - 10, 39, 3), (BRUETET, NX, 3)])
            vogel(bild, bx, by, f, fliegt=True, links=True)
        elif BRUETET <= f < KNACK:
            vogel(bild, NX, 3, f, links=(f // 26) % 2 == 0, froh=True)
            if f > BRUETET + 6:
                herz(bild, 25, 1 + (f // 9) % 2)
        elif f >= KNACK:
            vogel(bild, NX, 3, f, fliegt=(f // 3) % 2 == 1)
            ausruf(bild, 42, 1)
        return
    # die Schale: unten bleibt eine Sichel, sie steigt als neuer Mond auf
    p = weich(f, SAMMELT - 6, REIHE + 14)
    sx, sy = NX + (54 - NX) * p, 12 + (3 - 12) * p
    mal(bild, sx, sy, SICHEL, {"m": MOND})
    if p > 0.95 and not zu(f, 40, 6):
        bild.setze(sx - 1, sy, GESICHT)
        bild.setze(sx, sy, GESICHT)
    platzer(bild, f, PLATZT, NX, 7, MOND, 9, 14)
    nest(bild)
    # die Sternlein schlüpfen, leuchten auf und reihen sich ein
    fuehrt = -8 + 88 * max(0, f - REIHE) / (ENDE - REIHE) * 0.72
    for k, (zx, zy) in enumerate(STERNE):
        t = PLATZT + 2 * k
        if f < t:
            continue
        if f < t + 14:
            x, y = bogen((f - t) / 14, NX, 8, zx, zy, 1)
        elif f < SAMMELT:
            x, y = zx, zy
        else:
            q = weich(f, SAMMELT, REIHE + 2)
            ex, ey = fuehrt - 7 * (k + 1), 7 + 1.2 * math.sin(f * 0.25 - k)
            x, y = zx + (ex - zx) * q, zy + (ey - zy) * q
        if t + 14 <= f < t + 34:
            strahlen(bild, f, t + 14, round(zx), round(zy), ((255, 250, 220), BUNT[k]), 4, NACHT, 22)
        sternlein(bild, x, y, f, BUNT[k], k)
    # der Vogel staunt vom Nestrand und fliegt dann voraus
    if f < SAMMELT:
        vogel(bild, NX + 9 * weich(f, PLATZT, PLATZT + 10), 10 - huepft(f, 2, 8) - round(5 * math.sin(math.pi * weich(f, PLATZT, PLATZT + 10))), f, links=True, froh=f > PLATZT + 20)
    else:
        if f < REIHE:
            q = weich(f, SAMMELT, REIHE)
            vogel(bild, 41 + (-10 - 41) * q, 10 - 5 * q, f, fliegt=True, links=True)
        else:
            vogel(bild, fuehrt, 9 + 1.2 * math.sin(f * 0.25 + 1), f, fliegt=True)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

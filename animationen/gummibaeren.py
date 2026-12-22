"""Der große Bär findet im Schnee eine Tüte und will naschen, da purzeln fünf bunte Gummibärchen heraus, stellen sich auf und strecken ihm die Ärmchen entgegen. Er bringt es nicht übers Herz, und nun watscheln sie hinter ihm her wie Küken hinter der Ente."""
import math

from szene import szene
from _beiwerk import ausruf, herz, tropfen
from _buehne import huepft, weich
from _figurinen import bogen
from _form import mal
from _gestalten import BAER, BF
from _raffen import gerafft
from _stell import zu

NAME = "gummibaeren"
TITEL = "Die Gummibärchen"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHNEE_D = (62, 120, 206), (238, 244, 255), (176, 194, 238)
KLEIN = ["g...g", "ggggg", "gkgkg", ".ggg.", "ggggg", ".ggg.", ".g.g."]
HOCH = ["g.g.g.g", "g.ggg.g", "ggkgkgg", ".ggggg.", "..ggg..", "..ggg..", "..g.g.."]
FARBEN = ((255, 50, 70), (255, 210, 40), (60, 210, 90), (255, 140, 30), (215, 90, 255))
BX, TX = 11, 55                                         # Bär und Tüte
FINDET, SCHNAPPT, PURZELT, LECKT, ARM, HERZ, KEHRT, ENDE = 14, 40, 58, 104, 122, 144, 170, 254
PLATZ = (24, 32, 40, 48, 56)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHNEE_D)


def baerchen(b, x, y, n, f, hoch=False, geht=False):
    c = FARBEN[n]
    z = list(HOCH if hoch else KLEIN)
    if zu(f, 38, 5 + 6 * n):
        z[2] = z[2].replace("k", "g")
    if geht and (f // 4 + n) % 2:
        z[-1] = "g..g." if len(z[-1]) == 5 else z[-1]
    mal(b, x + 0.5, y, z, {"g": c, "k": (60, 20, 50)})
    b.setze(round(x), round(y) - 2, tuple(min(255, v + 110) for v in c))     # Glanz auf dem Bauch


def tuete(b, x, y, kippt=0):
    """Rosa-weiß gestreifte Tüte; kippt = 1: sie liegt auf der Seite, die Öffnung nach links."""
    x, y = round(x), round(y)
    if not kippt:
        for k in range(8):
            b.rechteck(x - 4 + (k > 6), y - k, 9 - 2 * (k > 6), 1, (255, 255, 255))
        for dx in (-4, 0, 4):
            b.rechteck(x + dx, y - 6, 1, 7, (255, 110, 170))
        for k, dx in enumerate((-2, 0, 2)):
            b.setze(x + dx, y - 8 + k % 2, FARBEN[k])
    else:
        for k in range(8):
            b.rechteck(x - 3 + k, y - 6, 1, 7, (255, 110, 170) if k % 4 == 3 else (255, 255, 255))
        b.rechteck(x - 3, y - 5, 1, 5, (90, 40, 80))


def extra(bild, f, leer):
    # die Tüte rechts im Schnee
    kippt = f >= PURZELT - 6
    wackelt = (f // 2) % 2 if SCHNAPPT + 4 <= f < PURZELT - 6 else 0
    tuete(bild, 60 if kippt else TX + wackelt, 13, kippt)
    # der große Bär
    froh = LECKT <= f < ARM
    if f < SCHNAPPT:
        x = -8 + 19 * weich(f, 0, FINDET + 4)
    elif f < KEHRT:
        x = BX
    else:
        x = BX - 26 * weich(f, KEHRT, KEHRT + 50)
    z = list(BAER)
    if zu(f, 50, 26) or HERZ <= f < KEHRT and (f // 10) % 2:
        z[3] = z[3].replace("k", "o")
    if FINDET + 4 <= f < SCHNAPPT + 10 or froh:         # er leckt sich das Maul
        z[6] = "..bbbkkkbbb.." if (f // 5) % 2 else "..bbbrrrbbb.."
    if ARM + 6 <= f < HERZ:                             # ganz große Augen
        z[2], z[3] = ".bwwbbbbbwwb.", ".bkwbbbbbkwb."
    geht = f < FINDET + 4 or f >= KEHRT
    if geht and (f // 5) % 2:
        z[-1] = "..bbb.bbbb..." if (f // 10) % 2 else ".bbbb.bbb...."
    y = 13 - ((f // 5) % 2 if geht else 0)
    mal(bild, x + 0.5, y, z, {**BF, "b": (184, 110, 52), "r": (255, 90, 120), "w": (255, 255, 255)})
    if FINDET + 2 <= f < FINDET + 16:
        ausruf(bild, 21, 2)
    if froh:
        tropfen(bild, f, x + 6, 9)
    # die Bärchen
    if f >= PURZELT:
        for n in range(5):
            t = PURZELT + 7 * n
            if f < t:
                continue
            u = f - t
            ziel = PLATZ[n]
            if u < 14:                                  # purzelt heraus
                px, py = bogen(u / 14, 57, 11, ziel, 13, 5)
                zz = KLEIN if (u // 4) % 2 == 0 else KLEIN[::-1]
                mal(bild, px + 0.5, py, zz, {"g": FARBEN[n], "k": (60, 20, 50)})
            elif f < KEHRT + 8 + 5 * n:
                hoch = ARM <= f < HERZ + 14
                baerchen(bild, ziel, 13 - (huepft(f + 3 * n, 1, 7) if hoch or f >= HERZ else 0), n, f, hoch=hoch)
            else:                                       # hinter ihm her
                v = f - KEHRT - 8 - 5 * n
                px = ziel - 0.95 * v
                baerchen(bild, px, 13 - round(1.6 * abs(math.sin(v * math.pi / 7))), n, f, geht=True)
    if HERZ <= f < KEHRT + 6:
        herz(bild, 21, 0 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 226)

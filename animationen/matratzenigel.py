"""Der Bär wälzt sich auf seinem hohen Stapel bunter Matratzen, denn irgendetwas pikst, er wirft eine nach der anderen hinaus und sinkt immer tiefer. Unter der letzten liegt ein kleiner Igel und schläft, da deckt er ihn zu und legt sich daneben."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import weich
from _form import mal
from _raffen import gerafft
from _stell import zimmer, zu
from _zutaten import zett

NAME = "matratzenigel"
TITEL = "Was pikst denn da?"
MODELL = "Opus 5.6"

WAND = (36, 66, 124)
FARBEN = (((240, 60, 80), (255, 140, 150)), ((255, 205, 60), (255, 236, 150)), ((70, 200, 120), (160, 240, 180)), ((190, 100, 250), (222, 170, 255)))
BAER = ["..b..b..........", ".bbbbbb.bbbbbb..", "bbkbbkbbbbbbbbbb", "bbbnnbbbbbbbbbbb", ".bbbbbbbbbbbb.bb"]
SITZT = ["bb.....bb", "bbbbbbbbb", ".bkbbbkb.", ".bbnnnbb.", ".bbnknbb.", "..bbbbb..", ".bbbbbbb.", "bbbooobbb", "bbbooobbb", ".bbooobb.", "bbb...bbb"]
BF = {"b": (190, 114, 54), "n": (245, 208, 155), "k": (24, 14, 34), "o": (235, 180, 115)}
IGEL = [".s.s.s.s...", "SsSsSsSs...", "sssssssshh.", "Sssssssshkh", "ssssssshhhn", ".hh...hh..."]
IF = {"s": (150, 110, 170), "S": (230, 214, 255), "h": (240, 200, 160), "k": (24, 14, 34), "n": (30, 16, 40)}
CX, HALB = 32, 17
WUERFE = (40, 72, 104, 136)                             # wann welche Matratze fliegt
SIEHT, DECKT, LEGT, SCHLAEFT, ENDE = 146, 178, 190, 206, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)


def matratze(b, x, y, n, beule=False, schraeg=0):
    c, h = FARBEN[n]
    x = round(x)
    for dx in range(-HALB, HALB + 1):
        hoch = 1 if beule and abs(dx) < 4 else 0
        k = round(schraeg * dx / HALB)
        e = 1 if abs(dx) == HALB else 0
        if not e:
            b.setze(x + dx, y - 1 - hoch + k, h if dx % 6 else c)
        b.rechteck(x + dx, y - hoch + k, 1, 1 + hoch, c)


def extra(bild, f, leer):
    weg = sum(f >= t for t in WUERFE)
    # was noch liegt, von unten nach oben
    if f < WUERFE[3]:
        for n in range(3, weg - 1, -1):
            matratze(bild, CX, 13 - 2 * (3 - n), n, beule=True)
    for n, t in enumerate(WUERFE):                      # eine fliegt in hohem Bogen hinaus
        u = f - t
        if 0 <= u < 18:
            s = 1 if n % 2 == 0 else -1
            matratze(bild, CX + s * 3.4 * u, round(5 + 2 * n - 5 * math.sin(min(1, u / 14) * math.pi) + u * 0.35), n, schraeg=s * min(4, u * 0.4))
    # der Igel
    if f >= WUERFE[3]:
        z = list(IGEL)
        wach = SIEHT + 6 <= f < DECKT + 6
        if not wach:
            z[3] = "Sssssssshhh"
        atmet = (f // 14) % 2
        mal(bild, CX + 7.5, 13, z if not atmet or wach else ["s.s.s.s...."] + z[1:], IF)
        if f >= DECKT:                                  # eine Decke für ihn
            p = weich(f, DECKT, DECKT + 10)
            y = round(3 + 8 * p)
            bild.rechteck(CX - 1, y, 11, 3 if p == 1 else 2, FARBEN[0][0])
            bild.rechteck(CX - 1, y, 11, 1, FARBEN[0][1])
    # der Bär
    hoch = 5 + 2 * weg if weg < 4 else 13
    t = next((w for w in WUERFE if f < w), None)
    if weg < 4:
        u = f - (WUERFE[weg - 1] if weg else 0)         # Bilder seit dem letzten Wurf
        fall = max(0, 2 - u // 3) if weg else 0
        y = hoch - fall - 1                             # er liegt auf der Beule
        bis = t - f
        if u < 12 or 12 <= u < 20 and bis > 12:         # schläft ein, da pikst es
            z = [r.replace("k", "b") for r in BAER]
            mal(bild, CX, y, z, BF)
        elif bis > 7:                                   # wälzt sich hin und her
            links = (u // 6) % 2 == 0
            mal(bild, CX + (1 if links else -1), y - (1 if weg and (u // 3) % 2 else 0), BAER, BF, links=links)
            for dx, dy in ((-4, 0), (3, -1), (0, 1)):
                if (f // 3 + dx) % 2:
                    bild.setze(CX + 11 * (1 if links else -1) + dx, max(0, y - 4 + dy), (255, 230, 90))
        else:                                           # er packt die Matratze und zieht
            mal(bild, CX, y - (0 if not weg else 2 if bis < 4 else 1), BAER, BF, links=weg % 2 == 1)
    elif f < LEGT:
        z = list(SITZT)
        if zu(f, 34, 4) or DECKT + 2 <= f:
            z[2] = ".bbbbbbb."
        x = CX - 9.5 - 0.5
        y = 13 - (round(3 * math.sin(math.pi * (f - WUERFE[3]) / 10)) if f < WUERFE[3] + 10 else 0)
        mal(bild, x + 0.5, y, z, BF)
        if DECKT - 4 <= f < DECKT + 8:                  # mit der Tatze
            bild.rechteck(CX - 6, 9, 5, 2, BF["b"])
    else:
        z = [r.replace("k", "b") for r in BAER]
        atmet = (f // 16) % 2
        mal(bild, CX - 11, 13, z if not atmet else [z[0], z[1].replace(".bbbbbb.", ".bbbbbbb"), *z[2:]], BF, links=True)
    if SIEHT <= f < SIEHT + 18:
        ausruf(bild, CX - 1, 2)
    if f < 12 and f > 4:
        zett(bild, f + 12, 22, 0)
    if f >= SCHLAEFT:
        zett(bild, f, 11, 5)
        herz(bild, CX + 1, 5 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 226)

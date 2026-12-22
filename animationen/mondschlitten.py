"""Mitten in der Nacht bricht dem Weihnachtsmann der Schlitten entzwei, da legt sich die Mondsichel auf den Rücken und gleitet unter ihn. Er sitzt darin wie in einem Boot, und die Rentiere ziehen den leuchtenden Mond über die Dächer."""
import math

from szene import eff, gestalt, szene
from _buehne import weich
from _form import strich
from _stell import platzer

NAME = "mondschlitten"
TITEL = "Der Mondschlitten"
MODELL = "Opus 5.6"

NACHT, MOND, DACH, WAND = (12, 18, 78), (255, 225, 110), (205, 215, 245), (70, 40, 80)
S = {"r": (215, 20, 35), "g": (255, 190, 40), "k": (110, 110, 150), "b": (40, 110, 220), "p": (225, 60, 170), "s": (30, 150, 70)}
SCHLITTEN = ["ppp..........", "pppbbb.......", "pppbbbss....r", "rrrrrrrr...rr", "rggggggrrrrr.", ".rrrrrrrrrr..", "..k.....k...k", ".kkkkkkkkkkk."]
RENTIER = {"a": (150, 95, 40), "b": (120, 66, 30), "c": (255, 255, 255), "d": (255, 30, 40), "e": (255, 255, 255), "f": (255, 0, 0), "g": (255, 190, 0)}
LEINE = (200, 60, 70)
KNACKT, KOMMT, DRUNTER, SITZT, FAEHRT, ENDE = 46, 64, 96, 103, 114, 200
SX = 8                                                  # linke Kante des Schlittens


def hinten(bild, f, leer):
    for b, g in ((bild, f), (leer, 0)):
        b.rechteck(0, 0, 64, 16, NACHT)
        w = round(g * 0.6) % 40                         # die Dächer ziehen unten vorbei
        for x in range(-w, 80, 40):
            b.rechteck(x + 5, 14, 12, 1, DACH)
            b.rechteck(x + 2, 15, 16, 1, DACH)
            b.rechteck(x + 20, 15, 9, 1, WAND)


def sichel(bild, cx, cy, r, winkel):
    """Mondsichel; winkel = wohin sie offen ist (0 = nach oben, wie ein Boot)."""
    ox, oy = cx + 0.62 * r * math.sin(winkel), cy - 0.62 * r * math.cos(winkel)
    for y in range(int(cy - r - 1), int(cy + r + 2)):
        for x in range(int(cx - r - 1), int(cx + r + 2)):
            if math.hypot(x - cx, y - cy) <= r + 0.2 and math.hypot(x - ox, y - oy) > r * 0.86:
                bild.setze(x, y, MOND)


def mond(bild, f):
    if f < KOMMT:
        sichel(bild, 55, 4, 4, math.pi / 2)
        return
    p = weich(f, KOMMT, DRUNTER)
    wiegt = math.sin((f - DRUNTER) * 0.16) if f > DRUNTER else 0
    cx, cy = 55 - 40 * p, 4 + 8 * math.sin(math.pi * p) * (1 - p) + p
    r = 4 + 4 * p
    sichel(bild, cx, cy, r, math.pi / 2 * (1 - p) + 0.12 * wiegt)
    if p >= 1:                                          # er lächelt
        bild.setze(cx - 2, cy + 5, (120, 70, 20))
        bild.setze(cx + 2, cy + 5, (120, 70, 20))
        bild.rechteck(round(cx) - 1, round(cy) + 7, 3, 1, (240, 120, 60))


def tiere(bild, f, x):
    for k in range(2):
        z, _ = gestalt("rentier", "geht", (f // 5 + k) % 2)
        hub = (f // 10 + k) % 2
        bild.figur(x + 13 * k, 3 - hub, z, RENTIER)
    bild.rechteck(x + 11, 8, 3, 1, LEINE)


def chef(bild, f, x):
    if f < KNACKT:
        z, c = gestalt("weihnachtsmann", "jubelt" if (f // 8) % 2 else "steht")
        bild.figur(x + 4, 0, z[:8], c)
        bild.figur(x, 5, SCHLITTEN, S)
        bild.rechteck(x + 13, 8, 5, 1, LEINE)
        return
    z, c = gestalt("weihnachtsmann", "jubelt", f // 4 % 2)
    if f < DRUNTER:                                     # er hängt an der Leine und zappelt
        p = weich(f, KNACKT, KNACKT + 10)
        y = round(2 * p)
        dx = round(1.4 * math.sin(f * 0.35))
        strich(bild, [(x + 24, 8), (x + 13 + dx, y + 1)], LEINE)
        bild.figur(x + 5 + dx, y, z, c)
        return
    y = round(2 - 3 * weich(f, DRUNTER, SITZT))
    froh = f >= FAEHRT
    z, c = gestalt("weihnachtsmann", "jubelt", f // 6 % 2) if froh and (f // 24) % 2 else gestalt("weihnachtsmann")
    bild.figur(11, max(0, y), z[:9], c)


def truemmer(bild, f, x):
    """Der Schlitten in zwei Hälften, und die Päckchen fallen sanft auf die Dächer."""
    u = f - KNACKT
    if 0 <= u < 40:
        fall = 0.012 * u * u + 0.08 * u
        links = [z[:6] for z in SCHLITTEN[3:]]
        rechts = [z[6:] for z in SCHLITTEN[3:]]
        for zz, vx in ((links, -0.16), (rechts, 0.16)):
            zz = [z.ljust(7, ".") for z in zz]
            bild.figur(round(x + (0 if vx < 0 else 6) + vx * u), round(8 + fall), zz, S)
        for n, c in enumerate(("p", "b", "s")):
            bild.rechteck(round(x - 1 + 3 * n - 0.1 * u * (2 - n)), round(5 + fall * (0.9 + 0.15 * n)), 3, 3, S[c])


def extra(bild, f, leer):
    x = SX - round(52 * (1 - weich(f, 0, 36)))
    mond_vorn = f >= DRUNTER
    if not mond_vorn:
        mond(bild, f)
    truemmer(bild, f, x)
    chef(bild, f, x)
    if mond_vorn:
        mond(bild, f)
        strich(bild, [(23, 4), (31, 8)], LEINE)
    if f >= FAEHRT:                                     # Sternenstaub hinter dem Mond
        for k in range(3):
            u = (f + 5 * k) % 15
            bild.setze(6 - u // 3, 6 + 3 * k - u // 7, (255, 240, 170))
    tiere(bild, f, x + 23 if f < KNACKT else 31)
    platzer(bild, f, KNACKT, x + 6, 9, (255, 220, 120), 7, 9)


bilder = szene("kammer", [], [eff("ausruf", KNACKT + 4, 20, 27, 0), eff("herz", FAEHRT + 10, 30, 28, 3)], ende=ENDE, hinten=hinten, extra=extra)

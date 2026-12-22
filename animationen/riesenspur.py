"""Der Wanderer entdeckt riesige Fußspuren im Schnee und folgt ihnen mit schlotternden Knien um den Felsen herum. Dahinter stapft eine winzige Maus in zwei viel zu großen Schneeschuhen."""
import math

from szene import eff, szene
from _buehne import weich

NAME = "riesenspur"
TITEL = "Die Riesenspur"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN, SPUR = (45, 105, 200), (240, 245, 255), (170, 190, 235), (95, 125, 205)
FELS, FELS_D, KAPPE = (120, 120, 150), (90, 90, 125), (250, 252, 255)
W = {"r": (235, 25, 45), "w": (255, 255, 255), "h": (255, 205, 165), "k": (12, 14, 30), "g": (255, 200, 0), "b": (120, 70, 35), "s": (40, 40, 90)}
# der Wanderer mit Rucksack, Blick nach rechts
WAND = ["....ww...", "..rrrrr..", "..rrrrrr.", "..hhhhhh.", "..hhhhhh.", "..hhhhhhh", "..hhhhhh.", "bbggggg..", "bbgggggg.", "bbggggg..", "..sssss..", "..s...s.."]
M = {"g": (185, 185, 210), "r": (255, 140, 165), "k": (12, 14, 30), "o": (255, 120, 0)}
MAUS = ["gg...gg", "grg.grg", "ggggggg", ".gkgkg.", ".ggrgg.", "..ooo..", "..ooo.."]
SCHUH = [".bbbbb.", "bybybyb", ".bbbbb."]
SF = {"b": (190, 60, 30), "y": (255, 225, 130)}
BODEN = 12
STUTZ, FOLGT, SCHWENK, DORT, SIEHT, STOLZ, ENDE = 30, 54, 82, 112, 124, 156, 228


def kamera(f):
    """Das Bild wandert mit, vom Tal bis hinter den Felsen."""
    return round(56 * weich(f, SCHWENK, DORT + 6))


def hinten(bild, f, leer):
    k = kamera(f)
    for b in (bild, leer):
        b.rechteck(0, 0, 64, BODEN, HIMMEL)
        b.rechteck(0, BODEN, 64, 4, SCHNEE)
    for n in range(6):                                  # die riesigen Spuren
        x = 18 + 11 * n - k
        y = BODEN + (0 if n % 2 else 2)
        bild.rechteck(x + 1, y, 6, 1, SPUR)
        bild.rechteck(x, y + 1, 8, 1, SPUR)


def felsen(bild, f):
    fx = 56 - kamera(f)
    for dy in range(BODEN + 1):
        h = (6, 6, 9, 9, 9, 9, 12, 12, 12, 12, 14, 14, 14)[dy]
        bild.rechteck(fx + 7 - h // 2, dy, h, 1, KAPPE if dy < 2 else FELS)
        if dy >= 2:
            bild.rechteck(fx + 5 + h - h // 2, dy, 2, 1, FELS_D)


def maus(bild, f):
    x = 91 - kamera(f)                                  # linke Kante des linken Schuhs
    if x > 64:
        return
    stapft = f < SIEHT or f >= STOLZ
    takt = (f // 9) % 2 if stapft else -1
    y = 3
    bild.figur(x + 4, y, [r[::-1] for r in MAUS], M)
    for s in (0, 1):                                    # zwei gewaltige Schneeschuhe
        sy = 11 - (2 if takt == s else 0)
        sx = x + 8 * s
        bild.figur(sx, sy, SCHUH, SF)
        bx = x + 6 + 2 * s                              # Beinchen vom Bauch zum Schuh
        bild.rechteck(bx + (-1 if s == 0 else 1), y + 7, 1, max(1, sy - y - 6), M["g"])


def wanderer(bild, f):
    # Weltkoordinaten: erst am Rand, dann hinter dem Felsen herum
    x = -10 + 14 * weich(f, 0, 24) + 28 * weich(f, FOLGT, SCHWENK + 4) + 41 * weich(f, SCHWENK + 4, DORT + 8)
    laeuft = f < 24 or FOLGT <= f < DORT + 8
    bibbert = STUTZ <= f < SIEHT
    lacht = f >= STOLZ
    x = round(x) - kamera(f)
    y = 2
    z = list(WAND)
    if laeuft and (f // 5) % 2 or bibbert and (f // 3) % 2:
        z[-1] = "...s.s..."
    if lacht and (f // 8) % 2:
        y -= 1
    bild.figur(x, y, z, W)
    if STUTZ <= f < STOLZ:                              # große Augen
        for ax in (x + 3, x + 6):
            bild.rechteck(ax, y + 3, 2, 2, W["w"])
            bild.setze(ax + 1, y + 4, W["k"])
        bild.rechteck(x + 4, y + 6, 3, 1, (130, 30, 50))
    else:
        for ax in (x + 4, x + 7):
            bild.rechteck(ax, y + 3, 1, 2, W["k"])
        if lacht:
            bild.rechteck(x + 4, y + 6, 4, 1, (225, 20, 50))


def extra(bild, f, leer):
    if f >= SCHWENK:
        maus(bild, f)
    wanderer(bild, f)
    felsen(bild, f)


bilder = szene("kammer", [], [eff("ausruf", STUTZ, 22, 17, 0), eff("ausruf", SIEHT + 2, 24, 29, 0), eff("herz", STOLZ + 10, 26, 29, 5), eff("herz", STOLZ + 40, 22, 56, 5)], ende=ENDE, hinten=hinten, extra=extra)

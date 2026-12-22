"""Das Rentier putzt sich vor der großen Nacht so gründlich die Zähne, dass ihm der Schaum als langer weißer Bart herunterhängt. Als der Weihnachtsmann dazukommt, stehen sich zwei mit dem gleichen Bart gegenüber, und er setzt dem Rentier lachend seine Mütze auf."""
import math

from szene import eff, szene
from _buehne import weich

NAME = "schaumbart"
TITEL = "Der Schaumbart"
MODELL = "Opus 5.6"

FLIESE, BODEN = (20, 92, 120), (60, 140, 170)
F = {"g": (240, 205, 140), "b": (176, 96, 36), "d": (112, 54, 16), "h": (226, 176, 124), "k": (12, 8, 12), "w": (255, 255, 255), "n": (255, 20, 40), "r": (225, 15, 30), "s": (240, 194, 160), "p": (255, 130, 110), "m": (150, 20, 40)}
# beide von vorn; das Rentier links, der Weihnachtsmann rechts
RENTIER = ["g..g.....g..g", ".gg.g...g.gg.", "..ggg...ggg..", "....gbbbg....", ".dd.bbbbb.dd.", ".dddbbbbbddd.", "....bbbbb....", "...bbbbbbb...", "...bbnnnbb...", "...hhnnnhh...", "...hhhhhhh...", "....hhhhh....", "...bbbbbbb...", "..bbbbbbbbb..", "..bbbbbbbbb..", "..bbbbbbbbb.."]
SANTA = ["....rrrr.....", "...rrrrrrw...", "..rrrrrrr....", "..wwwwwwww...", "..ssssssss...", "..ssssssss...", "..ssspssss...", ".wwwwwwwwww..", ".wwwwwwwwww..", ".wwwwwwwwww..", "..wwwwwwww...", ".rrwwwwwwrr..", "rrrrwwwwrrrr.", "rrrrrwwrrrrr.", "rrrrrrrrrrrr.", "rrrrrrrrrrrr."]
RX, WX = 13, 40                                         # linke Kanten
PUTZT, VOLL, KOMMT, DA, STAUNT, LACHT, GIBT, SITZT, ENDE = 12, 96, 104, 130, 136, 164, 184, 200, 244


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, FLIESE)
        b.rechteck(0, 5, 64, 1, BODEN)                  # Badezimmerfliesen
        b.rechteck(0, 11, 64, 1, BODEN)


def rentier(bild, f):
    wackelt = 1 if f >= LACHT and (f // 4) % 2 else 0
    y = wackelt
    bild.figur(RX, y, RENTIER[:16 - y], F)
    staunt = STAUNT <= f < LACHT
    lacht = f >= LACHT
    for ax in (RX + 4, RX + 7):                         # die Augen
        if lacht or f % 61 < 3:
            bild.rechteck(ax, 6 + y, 2, 1, F["k"])
        else:
            bild.rechteck(ax, 5 + y, 2, 2, F["w"])
            bild.setze(ax + (1 if f >= KOMMT else 0 if (f // 20) % 2 else 1), 6 + y, F["k"])
    # die Bürste schrubbt hin und her, der Schaum quillt
    p = weich(f, PUTZT + 8, VOLL)
    if f >= PUTZT + 8:
        n = 1 + round(5 * p)
        for k in range(n):
            h = (4, 4, 4, 3, 2, 1)[k] if p > 0.35 else 2
            bild.rechteck(RX + 6 - h, 10 + k + y, 2 * h + 1, 1, F["w"])
        if f < VOLL + 8:
            for k in range(3):                          # Seifenblasen steigen auf
                u = (f + 9 * k) % 26
                bild.setze(RX + 1 + 5 * k + math.sin(u * 0.4), 10 - u * 0.35, (170, 225, 255))
    if f < VOLL:
        sx = RX + 6 + round(3 * math.sin(f * 0.8)) if f >= PUTZT else RX + 11
        bild.rechteck(sx - 1, 10, 3, 1, (120, 220, 255))
        bild.rechteck(sx + 2, 10, 7, 1, (255, 60, 150))
        bild.rechteck(sx + 8, 10, 2, 3, F["b"])
    if lacht:
        bild.rechteck(RX + 5, 11 + y, 3, 1, F["m"])
    return y


def santa(bild, f):
    if f < KOMMT:
        return
    x = round(WX + 24 * (1 - weich(f, KOMMT, DA)))
    lacht = f >= LACHT
    y = 1 if lacht and (f // 4 + 1) % 2 else 0
    zeilen = SANTA
    if f >= GIBT:                                       # ohne Mütze ist er kahl
        zeilen = ["............."] * 2 + ["...ssssss....", "..ssssssss..."] + SANTA[4:]
    bild.figur(x, y, zeilen[:16 - y], F)
    for ax in (x + 3, x + 7):
        if lacht or f % 53 < 3:
            bild.rechteck(ax, 5 + y, 2, 1, F["k"])
        else:
            bild.rechteck(ax, 4 + y, 2, 2, F["w"])
            bild.setze(ax, 5 + y, F["k"])
    if lacht or STAUNT <= f:
        bild.rechteck(x + 5, 8 + y, 3 if lacht else 2, 1, F["m"])


def muetze(bild, f, y):
    if f < GIBT:
        return
    p = weich(f, GIBT, SITZT)
    x = WX + 2 + (RX + 3 - WX - 2) * p
    yy = 0 + y * (p >= 1) - 4 * p * (1 - p)
    z = ["..rrrr..", ".rrrrrrw", "rrrrrrr.", "wwwwwwww"]
    bild.figur(round(x), round(yy), z, F)


def extra(bild, f, leer):
    y = rentier(bild, f)
    santa(bild, f)
    muetze(bild, f, y)


bilder = szene("kammer", [], [eff("ausruf", STAUNT, 14, 31, 1), eff("frage", STAUNT + 14, 14, 36, 1), eff("herz", SITZT + 4, 26, 33, 4)], ende=ENDE, hinten=hinten, extra=extra)

"""Links auf der Wippe sitzt der dicke Eisbär, rechts springt eine Maus nach der anderen dazu, und nichts rührt sich. Erst als ein winziges Rotkehlchen landet, kippt die Wippe, und der Bär geht verdutzt in die Höhe."""
import math

from szene import eff, szene
from _pfad import pfad

NAME = "eiswippe"
TITEL = "Die Eiswippe"
MODELL = "Opus 5.6"

HIMMEL, EIS, EIS_D, BRETT, BOCK = (5, 9, 44), (228, 238, 255), (110, 160, 225), (255, 120, 0), (200, 20, 60)
F = {"w": (252, 248, 236), "s": (205, 196, 176), "k": (10, 8, 18), "g": (150, 152, 178), "o": (255, 120, 150), "b": (225, 225, 238), "n": (150, 88, 40), "r": (255, 60, 0), "y": (255, 215, 0), "m": (170, 20, 40)}
BAER = [".www.....www.", ".wowwwwwwwow.", "..wwwwwwwww..", "..wwwwwwwww..", "..wwwkkkwww..", ".wwwssssswww.", "wwwwwwwwwwwww", "ssswwwwwwwsss"]
MAUS = ["..oo..", ".ggo..", "gkgg..", "oggggo", ".bbgg.", "..o.o."]        # Blick nach links zum Bären
VOGEL = ["..nn..", "yrknn.", ".rrnnn", ".rrnn.", "..y.y."]
MITTE, BX = 33, 11
PLAETZE = ((38, 24), (45, 58), (51, 92))            # wohin welche Maus geht und wann sie kommt
HOPPT, FLIEGT, LANDET, ENDE = 126, 144, 164, 228


def neigung(f):
    """-3 = links unten beim Bären, +3 = rechts unten."""
    if f < LANDET + 2:
        return -3
    u = f - LANDET - 2
    if u < 7:
        return -3 + 6 * (u / 7) ** 1.6
    return 3 - (1.4 * math.sin((u - 7) * math.pi / 6) if u < 13 else 0)      # setzt auf und federt einmal nach


def brett(x, n):
    return round(10 + n * (x - MITTE) / 28)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, EIS)
        b.rechteck(0, 15, 64, 1, EIS_D)
        for k in range(3):                              # der Bock
            b.rechteck(MITTE - 1 - k, 11 + k, 3 + 2 * k, 1, BOCK)


def baer(bild, f, n):
    x, y = BX - 6, brett(BX, n) - 8
    bild.figur(x, y, BAER, F)
    if LANDET + 6 <= f < 204:                           # oben: große Augen, offener Mund
        for ax in (x + 3, x + 8):
            bild.rechteck(ax, y + 2, 2, 2, F["k"])
        bild.rechteck(x + 5, y + 5, 3, 2, F["m"])
    elif f >= 204:                                      # und dann lacht er
        for ax in (x + 3, x + 8):
            bild.rechteck(ax, y + 3, 2, 1, F["k"])
        bild.rechteck(x + 4, y + 5, 5, 1, F["m"])
        bild.rechteck(x + 5, y + 6, 3, 1, F["m"])
    elif 4 < f % 50 < 9:
        for ax in (x + 3, x + 8):
            bild.rechteck(ax, y + 3, 2, 1, F["k"])
    else:
        for ax in (x + 4, x + 9):
            bild.rechteck(ax, y + 2, 1, 2, F["k"])


def maeuse(bild, f, n):
    for k, (platz, t) in enumerate(PLAETZE):
        if f < t:
            continue
        an = t + 20
        if f < an:                                      # läuft herbei und springt aufs Brett
            x, y = pfad(f, [(t, 68, 13), (t + 8, 62, 13), (t + 15, 58, brett(58, n) - 1), (an, platz, brett(platz, n) - 1)])
            if t + 8 <= f < t + 15:
                p = (f - t - 8) / 7
                y -= 2 * 4 * p * (1 - p)
            y -= (f // 2) % 2 if f < t + 8 or f >= t + 15 else 0
        else:
            x, y = platz, min(brett(platz - 2, n), brett(platz + 1, n)) - 1
            if f < an + 8:
                y -= (1, 2, 2, 1, 0, 0, 0, 0)[f - an]
            if HOPPT <= f < FLIEGT:                     # alle zusammen: hopp, hopp
                y -= round(2 * abs(math.sin((f - HOPPT) * math.pi / 7.4)))
            if f >= LANDET + 20:                        # Jubel
                y -= round(1.6 * abs(math.sin((f + k * 3) * 0.33)))
        bild.figur(round(x) - 3, round(y) - 5, MAUS, F)


def vogel(bild, f, n):
    if f < FLIEGT:
        return
    if f < LANDET:
        x, y = pfad(f, [(FLIEGT, 72, 1), (LANDET - 6, 62, 3), (LANDET, 59, brett(59, n) - 1)])
    else:
        x, y = 59, brett(59, n) - 1
    x0, y0 = round(x) - 3, max(0, round(y) - 4)
    bild.figur(x0, y0, VOGEL, F)
    if f < LANDET:                                      # flattert
        bild.rechteck(x0 + 3, y0 + (0 if (f // 2) % 2 else 3), 3, 1, F["n"])


def extra(bild, f, leer):
    n = neigung(f)
    for x in range(4, 63):
        bild.setze(x, brett(x, n), BRETT)
    baer(bild, f, n)
    maeuse(bild, f, n)
    vogel(bild, f, n)


bilder = szene("kammer", [], [eff("frage", 130, 18, 24, 6), eff("ausruf", LANDET + 12, 20, 21, 1), eff("note", 190, 34, 59, 3)], ende=ENDE, hinten=hinten, extra=extra)

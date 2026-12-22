"""Nach dem Feuerwerk hängt der ganze Himmel voll Rauch, und der Mond muss husten. Da steigt der Wichtel mit dem großen Fensterwischer auf die Leiter und wischt Bahn für Bahn den Himmel blank, bis alle Sterne funkeln und der Mond frisch geputzt strahlt."""
import math

from basis import Bild, mischen
from szene import eff, szene
from _buehne import weich
from _form import glanz, strich
from _stell import stell, zu

NAME = "himmelswischer"
TITEL = "Der Himmelswischer"
MODELL = "Opus 5.6"

RAUCH, RAUCH_H, HIMMEL = (92, 84, 104), (122, 112, 130), (6, 12, 84)
SCHNEE, SCHATTEN = (225, 232, 250), (120, 136, 192)
MOND, MOND_H, MOND_T = (255, 225, 110), (255, 245, 190), (150, 135, 110)
HOLZ, HOLZ_D, GUMMI, STIEL = (225, 165, 90), (160, 105, 45), (60, 220, 230), (240, 240, 250)
MX, MY = 53, 5
BAHN = 9                                                # so breit wischt er
HUSTET, KOMMT, WISCHT, TAKT, FERTIG, FREUT, ENDE = 8, 26, 50, 19, 183, 190, 250
STERNE = [(4, 3), (12, 7), (20, 2), (27, 6), (35, 3), (41, 8), (60, 11)]


def sauber(x, y, f):
    """Ist diese Stelle schon gewischt?"""
    n = x // BAHN
    t = WISCHT + TAKT * n
    return f >= t and y <= -1 + 15 * min(1, (f - t) / (TAKT - 5))


def himmel(b, g):
    for y in range(14):
        b.rechteck(0, y, 64, 1, RAUCH_H if y in (3, 4, 9, 10) else RAUCH)
    for x in range(64):
        for y in range(14):
            if sauber(x, y, g):
                b.setze(x, y, HIMMEL)
    b.rechteck(0, 14, 64, 1, SCHNEE)
    b.rechteck(0, 15, 64, 1, SCHATTEN)
    mond(b, g)
    for sx, sy in STERNE:
        if sauber(sx, sy, g):
            b.setze(sx, sy, (255, 250, 210))


def hinten(bild, f, leer):
    himmel(bild, f)
    if f > ENDE - 16:                                   # der nächste Rauch zieht auf, so schließt die Runde
        q = round(min(1, (f - ENDE + 16) / 14) * 6) / 6
        rauch = Bild()
        himmel(rauch, 0)
        bild.px = [[mischen(a, c, q) for a, c in zip(za, zb)] for za, zb in zip(bild.px, rauch.px)]
    leer.px = [list(z) for z in bild.px]


def mond(b, f):
    hustet = f < KOMMT + 20 and (f // 5) % 4 in (1, 2) and HUSTET <= f
    x = MX + (1 if hustet and (f // 2) % 2 else 0)
    for y in range(MY - 5, MY + 6):
        for xx in range(x - 5, x + 6):
            if math.hypot(xx - x, y - MY) <= 4.7:
                b.setze(xx, y, MOND if sauber(xx, y, f) else MOND_T)
    blank = sauber(x + 4, MY + 4, f)
    c = (120, 70, 20) if blank else (60, 50, 60)
    if hustet or zu(f, 50):
        b.rechteck(x - 3, MY - 1, 2, 1, c)
        b.rechteck(x + 1, MY - 1, 2, 1, c)
    else:
        b.rechteck(x - 2, MY - 2, 1, 2, c)
        b.rechteck(x + 2, MY - 2, 1, 2, c)
    if hustet:
        b.rechteck(x - 1, MY + 1, 2, 2, c)
        for k in range(3):                              # hust, hust
            b.setze(x - 6 - k - (f % 5), MY + 1 + k % 2, RAUCH_H)
    elif blank:
        b.setze(x - 2, MY + 1, c)
        b.rechteck(x - 1, MY + 2, 3, 1, c)
        b.setze(x + 2, MY + 1, c)
    else:
        b.rechteck(x - 1, MY + 2, 3, 1, c)


def extra(bild, f, leer):
    if f < KOMMT:
        return
    n = max(0, min(6, (f - WISCHT) // TAKT))
    u = (f - WISCHT - TAKT * n) if f >= WISCHT else -1
    ziel = [BAHN * k + 4 for k in range(8)]
    if f < WISCHT:
        lx = -10 + (ziel[0] + 1 + 10) * weich(f, KOMMT, WISCHT - 6)
    elif f < FERTIG:
        lx = ziel[n] + 1
        if u >= TAKT - 5 and n < 6:                     # zur nächsten Bahn rücken
            lx += BAHN * (u - TAKT + 5) / 5
    else:
        lx = ziel[6] + 1 - 18 * weich(f, FERTIG, FERTIG + 14)
    x = round(lx)
    # Leiter
    bild.rechteck(x - 3, 9, 1, 5, HOLZ)
    bild.rechteck(x + 3, 9, 1, 5, HOLZ)
    for y in (9, 11, 13):
        bild.rechteck(x - 2, y, 5, 1, HOLZ_D)
    froh = f >= FREUT
    y = 8 - (1 if froh and (f // 7) % 2 else 0)
    stell(bild, "wichtel", x, y, "jubelt" if froh or 0 <= u < TAKT - 5 else "steht", f // 6)
    # der große Wischer
    if WISCHT <= f < FERTIG:
        wy = -1 + 14 * min(1, max(0, u) / (TAKT - 5)) if u < TAKT - 5 else 13 - 13 * (u - TAKT + 5) / 5
        wx = BAHN * n if u < TAKT - 5 else BAHN * n + BAHN * (u - TAKT + 5) / 5
        strich(bild, [(x, 5), (round(wx) + 4, round(wy))], STIEL)
        bild.rechteck(round(wx), round(wy), BAHN, 1, GUMMI)
        bild.rechteck(round(wx), round(wy) + 1, BAHN, 1, STIEL)
    else:                                               # geschultert
        bild.rechteck(x + 4, y - 8, 1, 8, STIEL)
        bild.rechteck(x + 2, max(0, y - 8), 5, 1, GUMMI)
    if froh:
        for sx, sy in ((12, 7), (27, 6), (57, 2), (50, 9)):
            glanz(bild, f, sx, sy, MOND_H)


bilder = szene("kammer", [], [eff("herz", FREUT + 8, 32, 40, 5)], ende=ENDE, hinten=hinten, extra=extra)

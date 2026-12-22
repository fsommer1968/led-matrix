"""Die Maus baut geduldig ein Kartenhaus, da knallt draußen eine Rakete, und es fällt zusammen, sie baut es noch einmal, und es fällt wieder. Da kommt der allergrößte Knall, alle Karten fliegen hoch und landen von selbst als prächtiges Schloss, und die Maus hält den Atem an."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _form import mal, strich
from _raffen import gerafft
from _stell import zu
from _strahlen import strahlen

NAME = "kartenhaus"
TITEL = "Das Kartenhaus"
MODELL = "Opus 5.6"

WAND, TISCH, TISCH_D, HOLZ, SCHEIBE = (30, 66, 96), (214, 142, 84), (140, 86, 54), (214, 142, 84), (12, 16, 64)
WEISS, ROT = (250, 250, 255), (240, 50, 80)
MAUS = [".aa...", ".bbbb.", ".bbkba", ".bbbb.", "abbb.."]
BACKEN = [".aa....", ".bbbb..", "bbbkbb.", "brrbbba", "bbbbbb.", "abbb..."]
MF = {"a": (255, 120, 160), "b": (200, 203, 226), "k": (10, 10, 20), "r": (255, 110, 110), "s": (255, 80, 110)}
CX = 40                                                 # Mitte des Hauses
# jede Karte von der Kante: zwei lehnen als Λ aneinander, darüber liegt eine flach; Reihenfolge = Baureihenfolge
def paar(m, fuss):
    return [((m - 2, fuss), (m, fuss - 2)), ((m + 2, fuss), (m, fuss - 2))]


def flach(a, b, y):
    return [((a, y), (b, y))]


KLEIN = (paar(-5, 13) + paar(0, 13) + flach(-5, -1, 10) + paar(5, 13) + flach(1, 5, 10) + paar(-3, 9) + paar(3, 9)
         + flach(-3, 3, 6) + paar(0, 5))
# das prächtige Schloss: lange Mauer, drei Türme
SCHLOSS = [k for m in (-15, -10, -5, 0, 5, 10, 15) for k in paar(m, 13)] + [k for a in range(-17, 18, 5) for k in flach(a, a + 4, 10)]
SCHLOSS = [((a[0], a[1]), (min(17, b[0]), b[1])) for a, b in SCHLOSS]
SCHLOSS += [k for m in (-15, -10, -3, 3, 10, 15) for k in paar(m, 9)] + flach(-16, -13, 6) + flach(-12, -9, 6) + flach(-4, 0, 6) + flach(0, 4, 6) + flach(9, 12, 6) + flach(13, 16, 6)
SCHLOSS += [k for m in (-12, 0, 13) for k in paar(m, 5)]
BAU1, KNALL1, BAU2, KNALL2, TRAURIG, KNALL3, STEHT, HAELT, ENDE = 14, 58, 74, 120, 132, 152, 190, 200, 254
TEIL1 = 8                                               # so weit kommt sie beim ersten Mal


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, TISCH)
        b.rechteck(0, 15, 64, 1, TISCH_D)
        b.rechteck(1, 0, 16, 8, HOLZ)                   # Fenster
        b.rechteck(2, 0, 14, 7, SCHEIBE)
    alt = [z[:] for z in bild.px]
    for t, r, c in ((KNALL1 - 2, 4, 0), (KNALL2 - 2, 4, 1), (KNALL3 - 2, 7, 2), (KNALL3 + 26, 4, 0), (STEHT + 24, 4, 1)):
        strahlen(bild, f, t, 8.5, 3, (((255, 230, 90), (255, 80, 110)), ((160, 240, 255), (90, 160, 255)), ((255, 250, 210), (255, 200, 60)))[c], r, SCHEIBE, 26)
    for y in range(16):
        for x in range(64):
            if not (2 <= x < 16 and y < 7):
                bild.px[y][x] = alt[y][x]
    if KNALL3 <= f < KNALL3 + 4:                        # das ganze Zimmer blitzt auf
        bild.rechteck(17, 0, 47, 14, (120, 160, 190))


def karte(bild, a, b, n):
    """Eine Karte von der Kante gesehen: eine Seite weiß, die andere rot."""
    strich(bild, [a, b], WEISS if n % 2 == 0 else (255, 150, 170))


def spielkarte(bild, x, y, breit, n):
    """Eine Karte von vorn: weiß mit rotem Herz oder blauem Karo; breit = so weit ist sie gerade gedreht."""
    x, y = round(x), max(0, round(y))
    b = max(1, breit)
    bild.rechteck(x - b // 2, y, b, 5, WEISS)
    if b > 2:
        c = ROT if n % 2 else (50, 90, 220)
        bild.rechteck(x - b // 2 + 1, y + 1, b - 2, 2, c)
        bild.setze(x, y + 3, c)


def gefallen(n, menge):
    """Ort der Karte n, wenn alles eingestürzt ist: flach auf einem Haufen."""
    x = CX - 11 + (n * 7) % 20
    y = 13 - (n * 5 % menge) // 6
    return (x, y), (x + 4, y - (1 if n % 3 == 0 else 0))


def misch(a, b, p):
    return tuple(tuple(u + (v - u) * p for u, v in zip(q, r)) for q, r in zip(a, b))


def extra(bild, f, leer):
    menge = len(KLEIN)
    klein = [((CX + a[0], a[1]), (CX + b[0], b[1])) for a, b in KLEIN]
    gebaut = 0
    if f < KNALL1:                                      # sie baut
        gebaut = min(TEIL1, max(0, (f - BAU1) // 5))
        for n in range(gebaut):
            karte(bild, *klein[n], n)
    elif f < BAU2:                                      # und alles fällt
        p = weich(f, KNALL1, KNALL1 + 9)
        for n in range(TEIL1):
            karte(bild, *misch(klein[n], gefallen(n, menge), p), n)
    elif f < KNALL2:
        gebaut = min(menge, (f - BAU2) * 10 // 24)
        for n in range(gebaut, TEIL1):                  # der Rest liegt noch da
            karte(bild, *gefallen(n, menge), n)
        for n in range(gebaut):
            karte(bild, *klein[n], n)
    elif f < KNALL3:
        p = weich(f, KNALL2, KNALL2 + 10)
        for n in range(menge):
            karte(bild, *misch(klein[n], gefallen(n, menge), p), n)
    else:                                               # der große Knall: alles wirbelt hoch und wird zum Schloss
        for n, (a, b) in enumerate(SCHLOSS):
            ziel = ((CX + a[0], a[1]), (CX + b[0], b[1]))
            start = gefallen(n % menge, menge)
            t = KNALL3 + (n * 7) % 14
            p = weich(f, t, t + 24)
            if p == 0:
                if n < menge:
                    karte(bild, *start, n)
                continue
            q = misch(start, ziel, p)
            if p < 1:                                   # in der Luft sieht man sie von vorn, sie drehen sich
                mx = (q[0][0] + q[1][0]) / 2 + 7 * math.sin(p * 5 + n) * (1 - p)
                my = (q[0][1] + q[1][1]) / 2 - 2 - 7 * math.sin(math.pi * p)
                if n % 3 == 0:
                    spielkarte(bild, mx, my, (3, 2, 1, 2)[(f // 3 + n) % 4] + (n % 2), n)
                elif p > 0.8 or n % 3 == 1:
                    karte(bild, *q, n)
                continue
            karte(bild, *q, n)
    # die Maus
    x, links, z = 20, False, list(MAUS)
    y = 13
    if f < BAU1:
        x = -5 + 25 * f / BAU1
        y -= (f // 3) % 2
    elif f < KNALL1 or BAU2 <= f < KNALL2:              # huscht hin und her und stellt Karten auf
        if gebaut and gebaut < (TEIL1 if f < KNALL1 else menge):
            x = 21 + (f // 3) % 2
            y = 13 - (2 if gebaut > 10 and (f // 3) % 2 else 0)
            spielkarte(bild, x + 5, y - 5, 4, gebaut)   # die nächste Karte in der Pfote
    elif f < BAU2 or KNALL2 <= f < TRAURIG:
        x = 20 - (f // 2) % 2
        ausruf(bild, 25, 4)
    elif f < KNALL3:                                    # traurig
        z[2] = ".bbbba"
        x = 19
        if (f // 4) % 3:
            bild.setze(21, 11 + (f // 4) % 3, (130, 205, 255))
    elif f < STEHT:
        x = 19 - 4 * weich(f, KNALL3, KNALL3 + 8)
    else:                                               # nur nicht atmen!
        x = 14
        if f >= HAELT:
            z = list(BACKEN)
            x = 13.5
            if zu(f, 40, 20):
                z[2] = "bbbbbb."
            if (f // 5) % 2 and f > HAELT + 20:         # die Backen werden röter und röter
                z[3] = "rrrrbba"
        else:
            ausruf(bild, 19, 8)
    if zu(f, 46, 30) and f < STEHT:
        z[2] = ".bbbba"
    mal(bild, x, y, z, MF, links)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 226)

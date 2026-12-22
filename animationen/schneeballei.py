"""Der Pinguin hält einen Schneeball für ein Ei und setzt sich geduldig darauf, und die Robbe lacht ihn aus. Da bekommt der Schneeball einen Riss, und heraus schlüpft ein winziger Schneemann, der ihm überallhin nachwatschelt."""
import math

from basis import mischen
from szene import eff, szene
from _buehne import huepft, scheibe, weich
from _figurinen import bogen, pinguin, schlaf
from _form import mal
from _stell import platzer, stell

NAME = "schneeballei"
TITEL = "Das Schneeball-Ei"
MODELL = "Opus 5.6"

TAG, NACHT = (90, 165, 240), (6, 10, 50)
SCHNEE, SCHATTEN, BALL, BALL_D = (232, 240, 255), (140, 164, 226), (250, 252, 255), (176, 200, 246)
KLEIN = ["..hhh..", ".hhhhh.", "..www..", ".wkwkw.", "..woo..", ".wwwww.", "wwwwwww", ".wwwww."]
KLEINF = {"h": (230, 50, 80), "w": (255, 255, 255), "k": (25, 18, 45), "o": (255, 140, 30)}
BX = 18
KOMMT, HOCH, LACHT, ABEND, MORGEN, RISS, PLATZT, LOS, ENDE = 4, 30, 50, 86, 126, 140, 164, 192, 252


def nacht(f):
    return weich(f, ABEND, ABEND + 12) - weich(f, MORGEN - 10, MORGEN + 4)


def hinten(bild, f, leer):
    p = round(nacht(f) * 4) / 4
    for b, q in ((bild, p), (leer, 0)):
        b.rechteck(0, 0, 64, 14, mischen(TAG, NACHT, q))
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
    if p > 0.7:                                         # der Mond zieht vorbei
        u = (f - ABEND) / (MORGEN - ABEND)
        scheibe(bild, 6 + 54 * u, 4 - 2.4 * math.sin(math.pi * u), 2, (255, 240, 170))
        for x, y in ((12, 6), (36, 2), (57, 7), (47, 4)):
            bild.setze(x, y, (190, 200, 250))
    elif p == 0:
        scheibe(bild, 60, 2, 3, (255, 225, 90))
        scheibe(leer, 60, 2, 3, (255, 225, 90))


EI = ["..wwww..", ".wwwwww.", "wwwwwwww", "wwwwwwww", "wwwwwwwd", ".wwwwdd.", "..dddd.."]


def schneeball(bild, x, f):
    zittert = (f // 2) % 2 if RISS <= f < PLATZT and (f - RISS) % 12 > 4 else 0
    mal(bild, x + zittert, 13, EI, {"w": BALL, "d": BALL_D})
    n = min(7, max(0, (f - RISS) // 3))                 # der Riss wird länger
    for dx, dy in ((0, 8), (1, 9), (0, 10), (-1, 10), (-2, 11), (2, 10), (2, 11))[:n]:
        bild.setze(x + zittert + dx, dy, (60, 70, 130))


def extra(bild, f, leer):
    # die Robbe am Rand
    lacht = LACHT <= f < LACHT + 30
    schlaeft = ABEND + 8 <= f < MORGEN - 2
    ry = 13 - (huepft(f, 1, 4) if lacht else 0)
    if f >= LOS + 24:
        ry -= huepft(f, 1, 8)
    stell(bild, "robbe", 54, ry, "liegt" if schlaeft else "steht", 0, True)
    if f < PLATZT:
        schneeball(bild, BX, f)
    # der Pinguin kommt von links, brütet und springt rechts wieder hinunter
    if f < HOCH:
        p = min(1, max(0, (f - KOMMT) / (HOCH - KOMMT - 8)))
        pinguin(bild, -6 + (BX - 11 + 6) * p, 13, f, geht=p < 1)
    elif f < HOCH + 12:                                 # hüpft hinauf
        x, y = bogen((f - HOCH) / 12, BX - 11, 13, BX, 7, 2.5)
        pinguin(bild, x, max(7, y), f)
    elif f < RISS + 14:
        w = 1 if HOCH + 14 <= f < LACHT and (f // 5) % 2 else 0
        if RISS <= f:
            w = (f // 2) % 2
        pinguin(bild, BX + w, 7, f, links=RISS <= f and (f // 8) % 2 == 1, froh=schlaeft)
    elif f < LOS:
        p = min(1, (f - RISS - 14) / 10)
        x, y = bogen(p, BX, 7, BX + 12, 13, 2)
        pinguin(bild, x, y - (huepft(f, 2, 7) if f > PLATZT + 6 else 0), f, links=p >= 1, froh=f > PLATZT + 6)
    else:                                               # watschelt los und hüpft, das Kleine macht alles nach
        x = weg(f)
        pinguin(bild, x, 13 - (huepft(f - 6, 2, 8) if f > LOS + 36 else 0), f, geht=f < LOS + 30, froh=f > LOS + 36, links=f > LOS + 32)
    platzer(bild, f, PLATZT, BX, 10, BALL, 9, 12)
    if f >= PLATZT:
        u = f - PLATZT
        kx = BX if f < LOS + 5 else weg(f - 5) - 11
        ky = 13 - (huepft(u, 2, 9) if 8 < u < LOS - PLATZT - 2 else (f // 4) % 2 if LOS + 4 < f < LOS + 35 else huepft(f, 2, 8) if f > LOS + 36 else 0)
        z = list(KLEIN)
        if (f % 40) < 3:
            z[3] = ".wwwww."
        mal(bild, kx, ky, z, KLEINF)
    if schlaeft:
        schlaf(bild, f, 26, 4)


def weg(f):
    """Der Weg des Pinguins nach dem Schlüpfen."""
    return BX + 12 + 11 * weich(f, LOS, LOS + 30)


bilder = szene("kammer", [], [eff("frage", KOMMT + 14, 12, 14, 2), eff("note", LACHT + 4, 20, 41, 2), eff("ausruf", RISS + 2, 12, 25, 1), eff("herz", PLATZT + 8, 22, 23, 2), eff("ausruf", LOS + 8, 14, 49, 2), eff("herz", LOS + 38, 20, 35, 1)], ende=ENDE, hinten=hinten, extra=extra)

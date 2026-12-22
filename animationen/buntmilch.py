"""Die Kuh frisst am Neujahrsmorgen das ganze bunte Konfetti auf, der Wichtel melkt sie, und die Milch kommt in allen Farben heraus. Der weiße Kater schleckt davon und ist auf einmal gestreift wie ein Regenbogen."""
import math

from szene import eff, szene
from _buehne import weich
from _stell import platzer, stell, zu

NAME = "buntmilch"
TITEL = "Die bunte Milch"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN = (20, 56, 116), (240, 244, 255), (176, 192, 236)
C = {"w": (255, 255, 255), "k": (24, 20, 34), "r": (255, 160, 170), "h": (255, 235, 190), "g": (255, 200, 50), "d": (120, 100, 110)}
BUNT = [(255, 50, 70), (255, 150, 30), (255, 225, 50), (60, 215, 100), (60, 150, 255), (200, 90, 255)]
RUMPF = [
    "wwwwwwwwwwwwwwwwww",
    "wkkkwwwwwwkkkkwwww",
    "wkkkkwwwwwkkkkkwww",
    "wwkkwwwwwwwkkkwwww",
    "wwwwwwkkwwwwwwwwww",
    ".wwwwwkkwwwwwwwww.",
    ".ww.rrrr......ww..",
    ".ww.rrrr......ww..",
    ".ww...........ww..",
    ".ww...........ww..",
    ".ww...........ww..",
    ".dd...........dd..",
]
KOPF = [".h....h.", ".hh..hh.", "kwwwwwwk", ".wwkkww.", ".wwkkww.", ".rrrrrr.", ".rrrrrr."]
KX, KY = 28, 2                                          # Rumpf links oben
KONFETTI = [(47, 13, 0), (49, 12, 3), (51, 13, 4), (53, 13, 2), (54, 12, 5), (56, 13, 1), (58, 13, 3), (60, 12, 0), (62, 13, 4), (57, 12, 2)]
FRISST, SATT, KOMMT, MELKT, VOLL, KATER, SCHLECKT, BUNTDA, FREUT, ENDE = 12, 50, 48, 72, 104, 108, 128, 146, 162, 212
EX = 23                                                 # der Eimer


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)


def kopfort(f):
    """Linke obere Ecke des Kopfes: beim Fressen unten, sonst oben."""
    if FRISST <= f < SATT:
        p = (f - FRISST) / (SATT - FRISST)
        return 45 + round(10 * p), 7 - (f // 4) % 2
    q = weich(f, SATT, SATT + 8) if f >= SATT else 1 - weich(f, FRISST - 6, FRISST)
    return 45 + (round(10 * (1 - q)) if f >= SATT else 0), 7 - round(6 * q)


def kuh(bild, f):
    x, y = KX, KY
    kx, ky = kopfort(f)
    bild.figur(x, y, RUMPF, C)
    # Hals
    for k in range(6):
        p = k / 5
        bild.rechteck(round(x + 14 + (kx - x - 13) * p), round(y + 1 + (ky - y) * p), 4, 4, C["w"])
    s = (f // 16) % 2                                    # der Schwanz
    bild.rechteck(x - 1, y, 1, 4, C["w"])
    bild.rechteck(x - 2 + s, y + 4, 2, 2, C["k"])
    if f >= SATT:                                       # im Bauch schimmert es bunt
        for n in range(6):
            if (f // 12 + n) % 3 and f < VOLL + 6:
                bild.setze(x + 3 + 2 * n, y + 4 + n % 2, BUNT[n])
    bild.figur(kx, ky, KOPF, C)
    if zu(f, 50) or SATT + 8 <= f < SATT + 22:
        bild.rechteck(kx + 2, ky + 3, 1, 1, C["k"])
        bild.rechteck(kx + 5, ky + 3, 1, 1, C["k"])
        bild.rechteck(kx + 3, ky + 3, 2, 2, C["w"])
    else:
        bild.rechteck(kx + 3, ky + 3, 2, 2, C["w"])
        for dx in (1, 5):
            bild.rechteck(kx + dx, ky + 3, 2, 2, C["k"])
            bild.setze(kx + dx, ky + 3, (255, 255, 255))
    bild.setze(kx + 2, ky + 5, (190, 80, 100))
    bild.setze(kx + 5, ky + 5, (190, 80, 100))
    if f >= SATT + 4 and f < SATT + 26 and (f // 4) % 2:   # sie kaut
        bild.rechteck(kx + 2, ky + 6, 4, 1, (200, 60, 90))
    bild.rechteck(kx + 3, ky + 7, 2, 1, C["g"])         # die Glocke


def konfetti(bild, f):
    kx, _ky = kopfort(f)
    for x, y, c in KONFETTI:
        if f >= SATT or f >= FRISST and kx + 7 > x:
            continue
        bild.setze(x, y, BUNT[c])
        bild.setze(x + 1, y, BUNT[c])


def eimer(bild, f):
    if f < MELKT - 4:
        return
    voll = weich(f, MELKT, VOLL)
    bild.rechteck(EX + 6, 12, 7, 2, (150, 160, 185))
    bild.rechteck(EX + 6, 12, 1, 2, (205, 212, 230))
    if voll > 0.2:
        for k in range(5):
            bild.setze(EX + 7 + k, 12, BUNT[k % 6])
    if MELKT <= f < VOLL:                               # bunte Strahlen
        for n, dx in enumerate((9, 11)):
            c = BUNT[(f // 5 + n) % 6]
            bild.rechteck(EX + dx - (0 if n else 1), 10, 1, 2 + (f // 2 + n) % 2, c)


def wichtel(bild, f):
    if f < KOMMT:
        return
    if f < MELKT - 4:
        x = -4 + 27 * weich(f, KOMMT, MELKT - 4)
        stell(bild, "wichtel", x, 13, "geht", f // 4)
        bild.rechteck(round(x) + 6, 12, 7, 2, (150, 160, 185))
        return
    x, y, h = 23, 13, "steht"
    if f >= VOLL:                                       # er bringt dem Kater eine Schale
        x = 23 - 4 * weich(f, VOLL, KATER + 4)
        h = "jubelt" if f >= KATER + 4 else "geht"
        y -= (f // 6) % 2 if f >= FREUT else 0
    stell(bild, "wichtel", x, y, h, f // 5, f >= VOLL)
    if MELKT <= f < VOLL:                               # er melkt im Takt
        bild.rechteck(24, 10, 6, 1, (0, 170, 0))
        bild.rechteck(30, 9 + (f // 5) % 2, 2, 1, (214, 173, 143))


def schale(bild, f):
    """Der Wichtel stellt dem Kater eine Schale bunte Milch hin."""
    if f >= KATER + 2:
        bild.rechteck(11, 12, 5, 1, (255, 255, 255))
        bild.rechteck(12, 13, 3, 1, (200, 205, 230))
        if f < BUNTDA:
            for k in range(3):
                bild.setze(12 + k, 12, BUNT[(k * 2 + f // 6) % 6])


STREIFEN = [(255, 50, 70), (255, 140, 30), (255, 225, 50), (70, 220, 100), (90, 180, 255), (210, 110, 255), (210, 110, 255)]
KATZE = ["a.......a.a", "a.......aaa", "a.......aba", ".aaaaaaaaaa", ".aaaaaaaaa.", ".a.a...a.a.", ".a.a...a.a."]


def kater(bild, f):
    if f < KATER:
        return
    x = -12 + 12 * weich(f, KATER, SCHLECKT)
    y = 7
    if f >= FREUT:
        y -= round(2 * abs(math.sin((f - FREUT) * 0.32)))
    for r, z in enumerate(KATZE):
        for k, c in enumerate(z):
            if c == ".":
                continue
            weiss = (255, 255, 255)
            farbe = weiss
            if f >= BUNTDA and k >= 10 - (f - BUNTDA):   # von der Schnauze bis zum Schwanz
                farbe = STREIFEN[r]
            if c == "b":
                farbe = (10, 60, 30)
            xx = round(x) + k
            yy = y + r
            if SCHLECKT <= f < BUNTDA and k >= 8 and r < 5:   # der Kopf ist über der Schale
                yy += 2 + (f // 4) % 2
                xx += 1
            bild.setze(xx, yy, farbe)
    if SCHLECKT <= f < BUNTDA and (f // 4) % 2:
        bild.setze(round(x) + 11, 12, (255, 100, 130))


def extra(bild, f, leer):
    konfetti(bild, f)
    kuh(bild, f)
    eimer(bild, f)
    wichtel(bild, f)
    schale(bild, f)
    kater(bild, f)
    platzer(bild, f, BUNTDA + 8, 5, 9, (255, 255, 200), 8, 10)


bilder = szene("kammer", [], [eff("ausruf", MELKT + 6, 14, 25, 0), eff("ausruf", BUNTDA + 10, 14, 19, 0), eff("herz", FREUT + 4, 30, 14, 3)], ende=ENDE, hinten=hinten, extra=extra)

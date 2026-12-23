"""Der alte Mann mit dem weißen Haar sitzt da und träumt, da springt neben ihm die Maus hervor und ruft buh, und vor Schreck stehen ihm die Haare zu Berge, drei weiße Gipfel hoch. Schon klettert ein Steinbock hinauf, und winzige Skifahrer sausen hinunter, dem Mann gefällt es, und er hält ganz still, bis die Haare sich wieder legen."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import scheibe, weich
from _form import oval
from _gestalten import maus
from _pfad import pfad
from _raffen import gerafft
from _zutaten import zett

NAME = "haare_zu_berge"
TITEL = "Die Haare stehen zu Berge"
MODELL = "Opus 5.6"

HIMMEL = (70, 140, 236)
HAAR, HAAR_D, HAUT, HAUT_D, NASE = (255, 255, 255), (178, 198, 244), (250, 204, 168), (236, 150, 130), (255, 140, 130)
AUGE = (30, 24, 70)
KOMMT, BUH, HOCH, BOCK, SKI, LEGT, FLACH, ENDE = 20, 40, 54, 76, 96, 216, 236, 254
GIPFEL = ((15, 5), (31, 0), (46, 3))                    # Spalte und Zeile der drei Spitzen
CX = 30


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)


def berge(x):
    """Zeile der Bergkante in Spalte x."""
    return min(zeile + abs(x - sx) * (0.62 if zeile else 0.66) for sx, zeile in GIPFEL)


def haar(x):
    """Zeile der Haarkante, wenn es glatt liegt."""
    d = (x - CX) / 24
    return 9 - 3.4 * math.sqrt(max(0, 1 - d * d)) if abs(d) <= 1 else 16


def kante(x, p):
    return haar(x) + (min(berge(x), haar(x)) - haar(x)) * p


def kopf(b, f, p, augen):
    oval(b, CX, 17, 21, 9, HAUT)
    b.rechteck(CX - 21, 10, 43, 6, HAUT)
    for s in (-1, 1):                                   # Ohren
        b.rechteck(CX + s * 22 - (1 if s < 0 else 0), 11, 2, 4, HAUT_D)
    # das Haar
    for x in range(CX - 23, CX + 24):
        y = round(kante(x, p))
        unten = 9 if abs(x - CX) < 19 else 11
        for yy in range(y, unten + 1):
            c = HAAR
            if p > 0.6:                                 # Schattenseite der Berge
                sx = min(GIPFEL, key=lambda g: g[1] + abs(x - g[0]) * 0.64)[0]
                if x > sx + (yy - y) * 0.3 and yy > y:
                    c = HAAR_D
            elif (x + yy) % 5 == 0:
                c = HAAR_D
            b.setze(x, yy, c)
    # das Gesicht
    for s in (-1, 1):
        ex = CX + 9 * s
        if augen == "zu":
            b.rechteck(ex - 2, 13, 5, 1, AUGE)
        elif augen == "weit":
            b.rechteck(ex - 2, 11, 5, 4, (255, 255, 255))
            b.rechteck(ex - 1, 12, 3, 2, AUGE)
        else:                                           # er schielt nach oben
            b.rechteck(ex - 2, 11, 5, 3, (255, 255, 255))
            b.rechteck(ex - 1 + (f // 30) % 2, 11, 2, 2, AUGE)
        b.rechteck(ex + 3 * s - 1, 15, 3, 1, HAUT_D)
    b.rechteck(CX - 2, 12, 5, 3, NASE)
    b.rechteck(CX - 1, 11, 3, 1, NASE)
    b.rechteck(CX - 7, 15, 15, 1, HAAR)                 # der Schnurrbart


ABFAHRT = ((0, 35.5, 3), (8, 38, 4.6), (12, 40, 4.2), (24, 46, 3), (30, 50, 5.6), (36, 54, 8), (42, 58, 12), (46, 60, 17))


def skifahrer(b, u, farbe):
    """Winziger Skifahrer, 3 breit und 3 hoch, fährt vom Gipfel die Haarberge hinunter."""
    if not 0 <= u < 46:
        return
    x, y = pfad(u, ABFAHRT)
    if u < 38:
        y = berge(x)
    x, y = round(x), round(y) - 1
    b.setze(x, y - 2, (250, 204, 168))
    b.rechteck(x - 1, y - 1, 2, 1, farbe)
    b.rechteck(x - 1, y, 3, 1, (255, 150, 30))


def extra(bild, f, leer):
    if f < BUH:
        augen = "zu"
    elif f < HOCH + 10:
        augen = "weit"
    elif (f // 9) % 6 == 0:
        augen = "zu"
    else:
        augen = "oben"
    if f >= HOCH + 6:                                   # die Sonne geht über den Gipfeln auf
        scheibe(bild, 59, 2, 2.4, (255, 224, 70))
    p = weich(f, BUH + 2, HOCH) - weich(f, LEGT, FLACH)
    if BUH + 2 <= f < HOCH + 8:
        p *= 1 - 0.06 * ((f // 2) % 2)
    kopf(bild, f, p, "zu" if f >= FLACH else augen)
    if f < BUH - 6:
        zett(bild, f, 38, 2, (255, 255, 255))
    # die Maus ruft buh
    if KOMMT <= f < HOCH + 24:
        hoch = 7 * weich(f, KOMMT, KOMMT + 8) - 4 * weich(f, KOMMT + 8, BUH - 6) + 4 * weich(f, BUH - 6, BUH) - 9 * weich(f, HOCH + 10, HOCH + 22)
        maus(bild, 58, 20 - hoch, f, links=True)
        if BUH <= f < HOCH + 4:
            for x, y in ((53, 6), (52, 8), (53, 10)):
                bild.rechteck(x - (f // 3) % 2, y, 2, 1, (255, 235, 90))
    if BUH + 4 <= f < HOCH + 8:
        ausruf(bild, 6, 1)
    if p > 0.95:
        # der Steinbock auf dem linken Gipfel
        if BOCK <= f:
            x = -2 + 17 * weich(f, BOCK, BOCK + 26)
            y = round(berge(x)) - 1
            h = 1 if f < BOCK + 26 and (f // 4) % 2 else 0
            if x > 7:
                for dx, dy, c in ((-1, 0, "b"), (1, 0, "b"), (-1, -1, "b"), (0, -1, "b"), (1, -1, "b"), (2, -2, "b"), (1, -2, "h"), (0, -3, "h")):
                    bild.setze(x + dx, y + dy - h, (120, 66, 44) if c == "b" else (255, 220, 140))
    for n, t in enumerate((SKI, SKI + 26, SKI + 52, SKI + 76)):
        skifahrer(bild, f - t, ((240, 40, 70), (40, 170, 80), (170, 60, 220), (240, 40, 70))[n])


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

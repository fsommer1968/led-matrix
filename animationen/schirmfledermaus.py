"""Konfetti regnet vom Himmel, da holt sich die Maus einen lila Schirm, der zusammengefaltet am Ast hängt. Sie spannt ihn auf, und der Schirm reißt zwei Augen auf, denn es ist eine schlafende Fledermaus, sie schauen sich verdutzt an, dann schlägt die Fledermaus mit den Flügeln, und die Maus fliegt an ihren Füßen mitten durch das Feuerwerk."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _form import mal
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _stell import zu
from _strahlen import strahlen
from _zutaten import zett

NAME = "schirmfledermaus"
TITEL = "Der Schirm mit Augen"
MODELL = "Opus 5.6"

NACHT, SCHNEE, SCHATTEN = (18, 26, 98), (225, 232, 250), (120, 136, 192)
LILA, LILA_H, LILA_D, HOLZ = (168, 90, 240), (214, 160, 255), (110, 50, 180), (176, 110, 80)
BUNT = ((255, 90, 130), (255, 220, 80), (110, 230, 160), (130, 200, 255), (255, 160, 70))
GEFALTET = ["..f..", ".lhl.", "llhdl", "llhdl", "llhdl", ".lhd.", ".lhd.", "..h..", "..h.."]
SCHIRM = ["......lllll......", "...lllhhhllldd...", ".llllhhhhhllllld.", "lllllllhllllllldd", "ll.lll.lll.lll.dd", "l...l...l...l...d"]
OBEN = ["ll.............ll", "llll..l...l..llll", ".llllllllllllllll", "..lllllllllllllll", "....lllllllll....", "......lllll......"]
UNTEN = [".......l...l.....", "....lllllllll....", "..lllllllllllll..", ".llllllllllllllll", "llll..lllll..llll", "ll.....lll.....ll"]
F = {"l": LILA, "h": LILA_H, "d": LILA_D, "f": (255, 190, 200)}
AST = 47                                                # hier hängt der Schirm
LAEUFT, GREIFT, SPANNT, AUGEN, FLATTERT, FLIEGT, ENDE = 26, 52, 70, 88, 122, 140, 254


def boden(f):
    return 14 + round(8 * weich(f, FLIEGT, FLIEGT + 22))


def hinten(bild, f, leer):
    for b, y in ((bild, boden(f)), (leer, 14)):
        b.rechteck(0, 0, 64, 16, NACHT)
        b.rechteck(0, y, 64, 1, SCHNEE)
        b.rechteck(0, y + 1, 64, 16, SCHATTEN)
    ab = round(22 * weich(f, FLIEGT - 8, FLIEGT + 16))
    for b, d in ((bild, ab), (leer, 0)):                # Baum mit Ast
        b.rechteck(58 + d, 0, 4, boden(f) if b is bild else 14, HOLZ)
        b.rechteck(42 + d, 1, 16, 1, HOLZ)
    for n in range(6):
        strahlen(bild, f, FLIEGT + 8 + 14 * n, (10, 54, 8, 56, 12, 52)[n], (5, 5, 9, 9, 4, 6)[n], ((255, 250, 210), BUNT[n % 5]), 5, NACHT, 32)


def schirm(b, x, y, f, art="schirm", wach=False, froh=False):
    """Aufgespannter Schirm oder Fledermaus: Mitte bei x, unterste Zeile y."""
    x, y = round(x), round(y)
    mal(b, x + 0.5, y, {"schirm": SCHIRM, "oben": OBEN, "unten": UNTEN}[art], F)
    if not wach:
        return
    k = y - 3                                           # das Gesicht in der Mitte
    b.rechteck(x - 3, k - 2, 7, 4, LILA)
    b.setze(x - 3, k - 3, LILA_H)
    b.setze(x + 3, k - 3, LILA_H)
    if zu(f, 44, 12) or froh and (f // 11) % 2:
        b.rechteck(x - 2, k - 1, 2, 1, (30, 14, 60))
        b.rechteck(x + 1, k - 1, 2, 1, (30, 14, 60))
    else:
        b.rechteck(x - 2, k - 2, 2, 2, (255, 255, 255))
        b.rechteck(x + 1, k - 2, 2, 2, (255, 255, 255))
        b.setze(x - 1, k - 1, (30, 14, 60))
        b.setze(x + 1, k - 1, (30, 14, 60))
    b.rechteck(x - 1, k + 1, 3, 1, (30, 14, 60))
    b.setze(x - 1, k + 1, (255, 255, 255))
    b.setze(x + 1, k + 1, (255, 255, 255))


def extra(bild, f, leer):
    # Konfetti
    if f < FLIEGT + 6:
        for k in range(12):
            y = (f * 0.4 + 5.3 * k) % 17 - 1
            x = (k * 17 + 4 + 2 * math.sin(f * 0.1 + k)) % 64
            unter = f >= SPANNT + 6 and 24 < x < 42 and y > 4
            if y < 13 and not unter:
                bild.setze(x, y, BUNT[k % 5])
    mx = 12 + 31 * weich(f, LAEUFT, GREIFT)
    zurueck = 33
    # der gefaltete Schirm am Ast
    if f < GREIFT:
        mal(bild, AST + 0.5, 10, GEFALTET, F)
        if f > 8 and f < LAEUFT + 10:
            zett(bild, f, 51, 4, (230, 220, 255))
    if f < GREIFT:
        maus(bild, mx, 13, f, zu_=(f // 7) % 3 == 0 and f < LAEUFT)
        if f < LAEUFT:                                  # die Schnipsel kitzeln sie
            bild.setze(12, 8, BUNT[(f // 5) % 5])
            bild.setze(14, 9, BUNT[(f // 5 + 2) % 5])
    elif f < SPANNT:                                    # sie trägt ihn in die Mitte
        p = weich(f, GREIFT, SPANNT)
        x = 43 + (zurueck - 43) * p
        maus(bild, x, 13, f, links=True)
        mal(bild, x + 4.5 - 3 * p, 10 - 1 * p, GEFALTET, F)
    elif f < FLATTERT:
        auf = f >= SPANNT + 5
        wach = f >= AUGEN
        w = 1 if AUGEN - 8 <= f < AUGEN + 4 and (f // 2) % 2 else 0
        bild.rechteck(zurueck, 6, 1, 4, HOLZ if not wach else (255, 190, 200))
        if auf:
            schirm(bild, zurueck + w, 6, f, wach=wach)
        else:
            mal(bild, zurueck + 0.5, 8, GEFALTET, F)
        maus(bild, zurueck, 13, f, links=wach and (f // 14) % 2 == 0)
        if AUGEN + 4 <= f < AUGEN + 26:                 # beide erschrecken
            ausruf(bild, zurueck - 12, 1)
            ausruf(bild, zurueck + 13, 1)
    else:                                               # und los
        u = f - FLATTERT
        h = 1.5 * math.sin(f * 0.12)
        x = zurueck + 5 * math.sin(max(0, f - FLIEGT) * 0.05)
        y = 7 + h * weich(f, FLIEGT, FLIEGT + 10)
        art = "oben" if (f // 5) % 2 else "unten"
        bild.rechteck(round(x) - 1, round(y) + 1, 1, 2, (255, 190, 200))
        bild.rechteck(round(x) + 1, round(y) + 1, 1, 2, (255, 190, 200))
        schirm(bild, x, y, f, art=art, wach=True, froh=u > 30)
        maus(bild, x, y + 7, f, links=(f // 40) % 2 == 0)
    if f >= FLIEGT + 20:
        herzen(bild, f, FLIEGT + 20, ((47, 12), (17, 12)), farbe=(255, 80, 140))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 204)

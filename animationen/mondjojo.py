"""Der große Yeti langweilt sich in der Nacht, da greift er sich den Mond, bindet ihn an eine Schnur und spielt Jo-Jo mit ihm, auf und ab und einmal im Kreis herum. Bis dem Mond ganz schwindelig ist und er lachend an den Himmel zurückspringt."""
import math

from szene import eff, sternchen, szene
from _buehne import draussen, scheibe, weich
from _form import mal, strich
from _raffen import gerafft
from _stell import zu

NAME = "mondjojo"
TITEL = "Das Mond-Jo-Jo"
MODELL = "Opus 5.6"

NACHT = (14, 20, 84)
FELL, FELL_D, GESICHT, AUGE, HORN = (236, 244, 255), (170, 194, 240), (96, 150, 230), (18, 16, 44), (250, 200, 110)
MOND, MOND_D, WANGE, SCHNUR = (255, 226, 90), (240, 180, 50), (255, 140, 100), (255, 90, 130)
YETI = ["..n.......n..", "..nwwwwwwwn..", ".wwwwwwwwwww.", ".wwfffffffww.", "wwfwwfffwwfww", "wwfwkfffkwfww", "wwfffffffffww", "wwwfmmmmmfwww", "wwwwfffffwwww", "wwwwwwwwwwwww", "wdwwwwwwwwwdw", ".wwwwwwwwwww.", ".wwww...wwww.", ".fff.....fff."]
YF = {"w": FELL, "d": FELL_D, "f": GESICHT, "k": AUGE, "n": HORN, "m": AUGE}
YX, HX, HY = 22, 33, 3                                  # Yeti; seine Hand beim Spielen
PLATZ = (54, 5)                                         # dort steht der Mond am Himmel
GREIFT, FASST, SPIELT, KREIST, SCHWINDEL, SPRINGT, OBEN, ENDE = 34, 50, 70, 142, 178, 200, 220, 252


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=NACHT)
    for b in (bild, leer):
        for x, y in ((4, 4), (10, 9), (61, 12), (43, 1)):
            b.setze(x, y, (150, 162, 230))


def mond_ort(f):
    """(x, y, Hand x, Hand y, hängt an der Schnur?)"""
    if f < GREIFT:
        return (*PLATZ, None, None, False)
    if f < SPIELT:                                      # die Hand holt ihn heran
        p = weich(f, GREIFT, FASST)
        hx, hy = 29 + (PLATZ[0] - 5 - 29) * p, 9 + (PLATZ[1] - 9) * p
        q = weich(f, FASST, SPIELT)
        x, y = PLATZ[0] + (HX + 4 - PLATZ[0]) * q, PLATZ[1] + (5 - PLATZ[1]) * q
        if q > 0:
            hx, hy = hx + (HX - hx) * q, hy + (HY - hy) * q
        return x, y, hx, hy, False
    if f < KREIST:                                      # Jo-Jo: auf und ab, immer schneller
        u = f - SPIELT
        phase = u * 0.17 + u * u * 0.0011
        tief = abs(math.sin(phase))
        return HX + 7, 4.4 + 4.9 * tief, HX + 7, 0, True
    if f < SPRINGT:                                     # einmal, zweimal, dreimal im Kreis
        w = math.pi / 2 - 4 * math.pi * weich(f, KREIST, SCHWINDEL)
        return 48 + 10 * math.cos(w), 6.6 + 2.6 * math.sin(w), 47, 6, True
    p = weich(f, SPRINGT, OBEN)
    return 48 + (PLATZ[0] - 48) * p, 9.2 + (PLATZ[1] - 9.2) * p - 2 * math.sin(math.pi * p), None, None, False


def mond(bild, f, x, y):
    x, y = round(x), round(y)
    scheibe(bild, x, y, 4.3, MOND)
    schwindel = SCHWINDEL - 14 <= f < OBEN + 4
    lacht = f >= OBEN + 4
    staunt = GREIFT + 8 <= f < SPIELT + 10
    for s in (-1, 1):
        if schwindel:                                   # die Pupillen kreisen
            bild.rechteck(x + 2 * s - 1, y - 2, 3, 3, (255, 255, 255))
            dx, dy = ((1, 0), (0, 1), (-1, 0), (0, -1))[(f // 4) % 4]
            bild.setze(x + 2 * s + dx * s, y - 1 + dy, AUGE)
        elif lacht:
            bild.rechteck(x + (1 if s > 0 else -2), y - 1, 2, 1, AUGE)
        else:
            bild.rechteck(x + 2 * s, y - 2, 1, 3 if staunt else 2, AUGE)
    bild.rechteck(x - 1, y + 2, 3, 1, (200, 60, 60))
    if lacht:
        bild.rechteck(x - 2, y + 1, 5, 1, (200, 60, 60))
        bild.setze(x - 3, y + 1, WANGE)
        bild.setze(x + 3, y + 1, WANGE)


def extra(bild, f, leer):
    x, y, hx, hy, haengt = mond_ort(f)
    # Yeti
    z = list(YETI)
    if f < GREIFT and (f // 12) % 2 or zu(f, 55):       # gelangweilt: halb geschlossene Augen
        z[4] = "wwfffffffffww"
        z[5] = "wwfkkfffkkfww"
    if f >= SPIELT:
        z[7] = "wwwmmmmmmmwww"
        z[8] = "wwwwmmmmmwwww"
    wipp = 1 if SPIELT <= f < KREIST and (f // 6) % 2 else 0
    mal(bild, YX, 13, z, YF)
    # Arm, Schnur, Mond
    if hx is None:
        jubelt = f >= OBEN
        ende = (32, 5 if (f // 6) % 2 else 8) if jubelt else (31, 12)
        strich(bild, [(28, 9), ende], FELL, 2)
    else:
        if haengt and f < KREIST:
            hx, hy = HX + 7, 0
            strich(bild, [(28, 8), (34, 3), (HX + 6, wipp)], FELL, 2)
            bild.rechteck(HX + 7, 0, 1, max(0, round(y) - 3), SCHNUR)
        elif haengt:
            strich(bild, [(28, 8), (hx - 1, hy)], FELL, 2)
            strich(bild, [(hx + 1, hy), (x, y)], SCHNUR)
        else:
            strich(bild, [(28, 8), (hx, hy)], FELL, 2)
    mond(bild, f, x, y)
    if SCHWINDEL <= f < SPRINGT or OBEN <= f:           # Sternchen um den schwindligen Mond
        for k in range(3):
            w = f * 0.18 + k * 2.09
            sternchen(bild, round(x + 7 * math.cos(w)), round(y + 5 * math.sin(w)), False, (255, 250, 200))


bilder = gerafft(szene("kammer", [], [eff("frage", 14, 16, 33, 1), eff("herz", OBEN + 6, 22, 40, 5)], ende=ENDE, hinten=hinten, extra=extra), 253)

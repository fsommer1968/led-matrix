"""Der Weihnachtsmann macht auf einer Wolke Pause und hängt seine Mütze an die Mondsichel. Als er aufwacht, ist der Mond mitsamt der Mütze ein Stück weitergezogen und trägt sie so stolz, dass er sie ihm lachend schenkt und sich ein Stück Wolke auf den Kopf setzt."""
import math

from szene import eff, schnarchen, szene
from _buehne import weich

NAME = "mondgarderobe"
TITEL = "Die Mondgarderobe"
MODELL = "Opus 5.6"

HIMMEL, STERN, WOLKE, WOLKE_D = (8, 14, 64), (150, 160, 210), (225, 232, 252), (150, 164, 214)
MOND, MOND_D, AUGE = (255, 222, 100), (235, 180, 50), (40, 24, 20)
F = {"r": (225, 15, 30), "w": (252, 252, 255), "h": (240, 194, 160), "k": (16, 10, 14), "n": (255, 130, 110), "y": (255, 200, 0), "m": (150, 10, 30), "c": (225, 232, 252)}
MUETZE = ["....rrw", "..rrrr.", ".rrrrr.", "wwwwwww"]
LEIB = [".wwwwwww.", ".wwwwwww.", ".rwwwwwr.", "rrrwwwrrr", "rrrrrrrrr", "hkkkykkkh", ".rrrrrrr."]
GESICHT = {"da": [".whhhhhw.", ".whkhkhw.", ".whhnhhw."], "zu": [".whhhhhw.", ".wkkhkkw.", ".whhnhhw."], "staunt": [".wwkwkww.", ".wwkwkww.", ".whhnhhw."], "lacht": [".whhhhhw.", ".wkkhkkw.", ".wnhnhnw."]}
WX = 9                                                  # linke Kante des Weihnachtsmanns
NIMMT, WIRFT, HAENGT, SETZT, SCHLAEFT, ZIEHT, WACHT, SIEHT, LACHT, GREIFT, WOLKENHUT, ENDE = 14, 22, 34, 40, 50, 60, 118, 134, 160, 178, 190, 246


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        for x, y in ((28, 2), (33, 11), (61, 3)):
            b.setze(x, y, STERN)


def mondort(f):
    """Die Sichel zieht während des Nickerchens weiter."""
    return 42 + 10 * weich(f, ZIEHT, WACHT - 8)


def mond(bild, f):
    cx = mondort(f)
    stolz = f >= SIEHT
    cx += 1.2 * math.sin((f - SIEHT) * 0.2) if stolz else 0
    cx = round(cx)
    for y in range(3, 16):
        for x in range(cx - 8, cx + 8):
            if math.hypot(x - cx, y - 9) <= 6.4 and math.hypot(x - cx + 5, y - 8.6) > 5.4:
                bild.setze(x, y, MOND if x < cx + 5 else MOND_D)
    bild.setze(cx + 0, 11, MOND)                        # die Nase
    if f < ZIEHT + 20 and f % 80 > 3:
        bild.rechteck(cx + 2, 8, 2, 1, AUGE)            # er döst noch
    elif stolz:
        for dx, y in ((1, 8), (2, 7), (3, 8)):
            bild.setze(cx + dx, y, AUGE)
    else:
        bild.rechteck(cx + 2, 7, 2, 2, AUGE)
        bild.setze(cx + 3, 7, (255, 255, 255))
    if stolz or f > ZIEHT + 40:
        bild.rechteck(cx + 1, 12, 3, 1, (190, 40, 40))
        bild.setze(cx + 4, 11, (190, 40, 40))
        bild.setze(cx + 4, 10, (255, 150, 90))
    return cx


def muetze(bild, f, cx):
    if f < WIRFT:
        y = 1 - round(1.4 * weich(f, NIMMT, NIMMT + 5))
        bild.figur(WX + 1, y, MUETZE, F)
        return
    if f < HAENGT:                                      # im Bogen hinüber an die Spitze der Sichel
        p = (f - WIRFT) / (HAENGT - WIRFT)
        x, y = WX + 1 + (cx - 7 - WX - 1) * p, -1 + 3 * p - 3 * math.sin(math.pi * p)
        bild.figur(round(x), round(y), MUETZE, F)
        return
    p = weich(f, ZIEHT + 18, ZIEHT + 32)                # erst baumelt sie, dann rutscht sie ihm auf den Kopf
    baumelt = round(0.8 * math.sin(f * 0.3)) if f < HAENGT + 24 else 0
    bild.figur(round(cx - 7 + 3 * p) + baumelt, round(2 - 2 * p), MUETZE, F)


def weihnachtsmann(bild, f):
    sitzt = 3 * weich(f, SETZT, SCHLAEFT) - 3 * weich(f, WACHT + 2, WACHT + 8)
    lacht = f >= LACHT
    hopp = round(1.4 * abs(math.sin((f - LACHT) * 0.3))) if lacht and not GREIFT - 4 <= f < WOLKENHUT + 4 else 0
    y = round(2 + sitzt) - hopp
    art = "zu" if SCHLAEFT - 4 <= f < WACHT else "staunt" if WACHT <= f < LACHT - 6 else "lacht" if lacht else "da"
    x = WX + ((f // 2) % 2 if WACHT + 4 <= f < SIEHT - 2 else 0)            # brr, am Kopf wird es kalt
    if f >= WIRFT:                                      # ohne Mütze ist er kahl
        bild.rechteck(x + 2, y + 1, 5, 1, F["h"])
    bild.figur(x, y + 2, GESICHT[art] + LEIB, F)
    if lacht:
        bild.rechteck(x + 3, y + 5, 3, 1, F["m"])
    if NIMMT <= f < HAENGT - 4 or WACHT + 4 <= f < SIEHT - 2:               # die Hände am Kopf
        for s in (-1, 9):
            bild.linie(x + (0 if s < 0 else 8), y + 8, x + s, y + 4, F["r"])
            bild.setze(x + s, y + 3, F["h"])
    elif SIEHT <= f < LACHT:                            # da ist sie ja!
        bild.linie(x + 8, y + 8, x + 11, y + 6, F["r"])
        bild.setze(x + 12, y + 6, F["h"])
    if f >= GREIFT:                                     # ein Stück Wolke tut es auch
        p = weich(f, GREIFT, WOLKENHUT)
        hy = round(10 - (10 - y) * p) if f < WOLKENHUT else y
        hx = x + 1 + round(9 * (1 - p))
        bild.figur(hx, hy - 2, ["..cc.c.", ".cccccc", "ccccccc", "ddddddd"], {**F, "d": WOLKE_D})
        if f < WOLKENHUT:
            bild.linie(x + 8, y + 8, hx + 3, hy + 2, F["r"])


def wolke(bild, f):
    bild.rechteck(1, 12, 25, 1, WOLKE)
    bild.rechteck(0, 13, 29, 2, WOLKE)
    bild.rechteck(2, 15, 25, 1, WOLKE_D)
    bild.rechteck(3, 11, 6, 1, WOLKE)
    bild.rechteck(18, 11, 5, 1, WOLKE)


def extra(bild, f, leer):
    cx = mond(bild, f)
    weihnachtsmann(bild, f)
    wolke(bild, f)
    muetze(bild, f, cx)
    if SCHLAEFT + 4 <= f < WACHT - 4:
        schnarchen(bild, f, 21, 5)


bilder = szene("kammer", [], [eff("ausruf", WACHT + 1, 12, 23, 1), eff("herz", LACHT + 4, 26, 30, 4)], ende=ENDE, hinten=hinten, extra=extra)

"""Die Maus zieht ein buntes Tuch nach dem anderen aus dem Zylinder, die Kette hört gar nicht mehr auf, und am Himmel sinkt der Mond dabei tiefer und tiefer, bis er ganz weg ist. Da macht es plopp, und am Ende der Tücher kommt der verdutzte Mond aus dem Hut, mit einem Schwung wirft sie ihn zurück."""
import math

from basis import mischen
from szene import szene
from _beiwerk import ausruf, frage
from _buehne import huepft, scheibe, weich
from _figurinen import bogen
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _stell import platzer
from _strahlen import strahlen

NAME = "tuecherzauber"
TITEL = "Was hängt am Ende der Tücher?"
MODELL = "Opus 5.6"

HELL, FINSTER, SCHNEE, SCHATTEN, BERG = (34, 48, 140), (12, 14, 54), (222, 230, 250), (120, 136, 200), (70, 84, 170)
HUT, HUT_H, BAND = (110, 60, 170), (150, 100, 215), (255, 215, 70)
MOND, MOND_D, AUGE = (255, 232, 130), (230, 190, 90), (60, 40, 70)
FARBEN = ((255, 80, 110), (255, 200, 60), (90, 220, 130), (90, 180, 255), (230, 130, 255), (255, 150, 60))
HX = 33                                                 # der Zylinder
MX0, MY0 = 53, 5                                        # der Platz des Monds
ZIEHT, WEG, KLEMMT, PLOPP, STAUNT, WIRFT, OBEN, ENDE = 20, 132, 134, 154, 166, 186, 202, 254


def hell(f):
    return 1 - weich(f, WEG - 40, WEG) + weich(f, WIRFT + 6, OBEN + 4)


def mond_y(f):
    if f < ZIEHT:
        return MY0
    n = (f - ZIEHT) // 16                               # bei jedem Ruck sinkt er ein Stück
    u = (f - ZIEHT) % 16
    return MY0 + 1.9 * (n + weich(u, 2, 10))


def mond(b, x, y, f, augen="auf", r=4.2):
    x, y = round(x), round(y)
    scheibe(b, x, y, r, MOND)
    b.setze(x - 2, y + 3, MOND_D)
    b.setze(x + 2, y - 3, MOND_D)
    if augen != "zu":
        for dx in (-2, 1):
            b.rechteck(x + dx, y - 1, 1, 2, AUGE)
            if augen == "weit":
                b.rechteck(x + dx, y - 2, 2, 3, (255, 255, 255))
                b.setze(x + dx, y - 1, AUGE)
    else:
        for dx in (-2, 1):
            b.rechteck(x + dx, y, 2, 1, AUGE)
    if augen == "weit":
        b.rechteck(x, y + 2, 1, 1, (190, 60, 70))
    else:
        b.rechteck(x - 1, y + 2, 3, 1, (190, 60, 70))


def hinten(bild, f, leer):
    for b, g in ((bild, f), (leer, 0)):
        h = hell(g)
        b.rechteck(0, 0, 64, 14, mischen(FINSTER, HELL, round(4 * h) / 4))
        for k, (x, y) in enumerate(((5, 2), (18, 4), (31, 1), (43, 3))):
            b.setze(x, y, (210, 216, 255))
    if f < WEG + 10:
        mond(bild, MX0, mond_y(f), f, "zu" if f % 40 in (6, 7, 8) else "weit" if f > ZIEHT + 24 else "auf")
    elif f >= OBEN:
        mond(bild, MX0, MY0, f, "zu" if (f // 12) % 4 == 0 else "auf")
    for b, g in ((bild, f), (leer, 0)):
        h = round(4 * hell(g)) / 4
        for x in range(40, 64):                         # dahinter der Berg, hinter dem er versinkt
            y = 12 - (1 if 43 <= x < 61 else 0)
            b.rechteck(x, y, 1, 14 - y, mischen((30, 34, 90), BERG, h))
        b.rechteck(0, 14, 64, 1, mischen((130, 140, 190), SCHNEE, h))
        b.rechteck(0, 15, 64, 1, SCHATTEN)
    mond(leer, MX0, MY0, 0)                             # Anfang und Ende: der Mond an seinem Platz
    for n in range(4):
        strahlen(bild, f, OBEN + 6 + 11 * n, (12, 40, 24, 8)[n], (4, 5, 4, 5)[n], ((255, 250, 210), FARBEN[n + 1]), 4, HELL, 26)


def hut(b, wackelt=0):
    x = HX + wackelt
    b.rechteck(x - 4, 7, 9, 1, HUT_H)
    b.rechteck(x - 3, 8, 7, 5, HUT)
    b.rechteck(x - 3, 10, 7, 1, BAND)
    b.rechteck(x - 5, 13, 11, 1, HUT)


def kette(b, f, laenge, x1, y1):
    """Bunte Tücher vom Hut zur Pfote bei (x1, y1) und von dort auf einen Haufen am Boden."""
    for k in range(int(math.hypot(HX - x1, 7 - y1)) + 1):
        p = k / max(1, math.hypot(HX - x1, 7 - y1))
        x = HX + (x1 - HX) * p
        y = 6 + (y1 - 6) * p - 3.2 * math.sin(p * math.pi)
        c = FARBEN[(int((laenge - k) // 5)) % 6]
        b.rechteck(round(x), round(y), 1, 2, c)


def haufen(b, menge):
    """Die Tücher liegen links auf dem Boden, immer höher."""
    for k in range(int(menge)):
        zeile, spalte = divmod(k, 7)
        if zeile < 3:
            b.rechteck(1 + spalte * 2 + zeile, 13 - zeile, 2, 1, FARBEN[(k + zeile * 2) % 6])


def extra(bild, f, leer):
    zug = max(0, min(f, KLEMMT) - ZIEHT)
    u = zug % 16 if f < KLEMMT else 15
    ruck = weich(u, 0, 10)
    mx = 25 - 5 * ruck
    menge = 0 if f < ZIEHT else min(20, zug / 5.6)
    haufen(bild, menge)
    if f < ZIEHT:
        hut(bild)
        maus(bild, 25, 13 - (huepft(f, 1, 6)), f)
        return
    if f < PLOPP:
        klemmt = f >= KLEMMT + 2                        # am Ende steckt etwas Dickes
        w = (1 if (f // 2) % 2 else -1) if klemmt else 0
        if klemmt:
            mx = 20 - (f // 3) % 2
            g = weich(f, KLEMMT, PLOPP)
            scheibe(bild, HX + w, 6, 1.5 + 2 * g, MOND)
        hut(bild, w)
        kette(bild, f, zug * 1.4, mx + 3, 9)
        maus(bild, mx, 13, f)
        bild.rechteck(round(mx) + 2, 9, 2, 1, (185, 188, 210))
        if klemmt:
            frage(bild, 12, 1)
        elif f < WEG and mond_y(f) > 9:
            if f % 30 < 14:
                ausruf(bild, 44, 3)
        return
    hut(bild)
    platzer(bild, f, PLOPP, HX, 5, (255, 255, 255), 6)
    if f < WIRFT:                                       # der verdutzte Mond ist herausgesprungen
        p = weich(f, PLOPP, PLOPP + 10)
        x, y = HX, 6 - 3 * p + (1 if p == 1 and (f // 8) % 2 else 0)
        mond(bild, x, max(4, y), f, "weit", 3.6)
        maus(bild, 20 + 4 * weich(f, STAUNT, WIRFT - 4), 13 - (huepft(f, 2, 6) if f < STAUNT + 6 else 0), f)
        if f < STAUNT + 8:
            ausruf(bild, 43, 1)
            ausruf(bild, 23, 1)
    elif f < OBEN:                                      # mit Schwung zurück an seinen Platz
        p = (f - WIRFT) / (OBEN - WIRFT)
        x, y = bogen(p, HX, 4, MX0, MY0, 1)
        mond(bild, x, max(4, y), f, "weit", 3.6 + 0.6 * p)
        maus(bild, 25, 13 - (2 if f < WIRFT + 6 else 0), f)
    else:
        maus(bild, 25, 13 - huepft(f, 2, 7), f)
        herzen(bild, f, OBEN + 6, ((33, 5),))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

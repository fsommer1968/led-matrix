"""Die Maus klettert in eine leere Glaskugel und rollt darin durch die Stube. Der Kater springt darauf, rutscht ab und wird selbst überrollt, und am Ende hängt die Kugel mit der winkenden Maus am Christbaum."""
import math

from szene import eff, szene
from _buehne import huepft, scheibe, weich
from _figurinen import bogen, kugel
from _form import glanz
from _gestalten import maus
from _stell import stell, zimmer

NAME = "glaskugelmaus"
TITEL = "Die Glaskugelmaus"
MODELL = "Opus 5.6"

WAND = (44, 26, 88)
GLAS, GLAS_H, INNEN, KAPPE = (120, 190, 255), (255, 255, 255), (66, 60, 140), (255, 205, 70)
TANNE, TANNE_H = (0, 125, 55), (50, 185, 95)
R = 4                                                   # Halbmesser der Kugel, Mitte auf Zeile 9
STEIGT, ROLLT, SPRUNG, BALANCE, RUTSCHT, PLATT, BAUM, HAENGT, ENDE = 22, 36, 62, 74, 108, 128, 152, 168, 240
WEG = ((ROLLT, 13), (SPRUNG + 10, 32), (BALANCE + 14, 24), (RUTSCHT, 34), (PLATT - 8, 13), (BAUM, 38))


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    for b in (bild, leer):                              # die linke Hälfte des großen Christbaums
        for y in range(0, 14):
            n = 5 + y % 5 * 1.6 + y // 5 * 4
            b.rechteck(round(64 - n), y, 20, 1, TANNE)
            if y % 5 == 4:
                b.rechteck(round(64 - n), y, 2, 1, TANNE_H)
        for x, y, c in ((60, 3, (240, 50, 70)), (59, 12, (90, 170, 255)), (62, 8, (255, 200, 50))):
            kugel(b, x, y, c)


def rollort(f):
    for (t0, a), (t1, b) in zip(WEG, WEG[1:]):
        if t0 <= f < t1:
            p = (f - t0) / (t1 - t0)
            return a + (b - a) * p, (b > a) - (b < a)
    return (WEG[0][1], 0) if f < ROLLT else (WEG[-1][1], 0)


def glas(bild, x, y, dreh, inhalt=None):
    """Durchsichtige Kugel; dreh = Winkel der goldenen Kappe (0 = oben)."""
    scheibe(bild, x, y, R, GLAS)
    scheibe(bild, x, y, R - 1, INNEN)
    if inhalt:
        inhalt()
    kx, ky = x + (R + 0.6) * math.sin(dreh), y - (R + 0.6) * math.cos(dreh)
    bild.rechteck(round(kx), round(ky), 1 if abs(math.sin(dreh)) > 0.7 else 2, 1 if abs(math.sin(dreh)) < 0.7 else 2, KAPPE)
    bild.setze(x - 2, y - 2, GLAS_H)
    bild.setze(x - 1, y - 3, GLAS_H)


def kater(bild, f, gx, gy):
    if f < SPRUNG:                                      # lauert, der Schwanz zuckt
        stell(bild, "kater", 43, 13, "lauert" if f > ROLLT else "sitzt", f // 8, True)
    elif f < BALANCE:                                   # Sprung auf die Kugel
        p = (f - SPRUNG) / (BALANCE - SPRUNG)
        x, y = bogen(p, 43, 13, gx, 4, 1)
        stell(bild, "kater", x, max(4, y), "springt", 0, True)
    elif f < RUTSCHT:                                   # läuft oben wie im Zirkus
        stell(bild, "kater", gx + ((f // 4) % 2), 4, "rennt", f // 2, rollort(f)[1] > 0)
    elif f < RUTSCHT + 10:                              # rutscht nach links ab
        p = (f - RUTSCHT) / 10
        x, y = bogen(p, 34, 4, 22, 13, 1)
        stell(bild, "kater", x, y, "springt", 0, True)
    else:
        liegt = f < HAENGT + 6
        if f < PLATT - 8 and f >= RUTSCHT + 10 and rollort(f)[0] > 28:
            stell(bild, "kater", 22, 13, "lauert", 0, False)
        elif liegt:                                     # platt gewalzt
            bild.rechteck(15, 13, 14, 1, (255, 105, 0))
            bild.rechteck(26, 12, 5, 2, (255, 105, 0))
            bild.setze(26, 11, (255, 105, 0))
            bild.setze(30, 11, (255, 105, 0))
            bild.setze(29, 12, (20, 10, 20))
            bild.setze(27, 12, (20, 10, 20))
            for k in range(3):                          # Sternchen kreisen
                w = f * 0.25 + k * 2.1
                bild.setze(28 + 5 * math.cos(w), 8 + 1.5 * math.sin(w), (255, 225, 90))
        else:
            stell(bild, "kater", 22, 13 - (1 if (f // 14) % 3 == 0 else 0), "sitzt", f // 8, False)


def extra(bild, f, leer):
    x, richtung = rollort(f)
    y = 9
    dreh = (x - 13) / R
    if f < STEIGT:                                      # die Kugel liegt da, die Maus staunt
        glas(bild, 13, 9, 0.9)
        mx = -4 + 8 * weich(f, 0, 14)
        maus(bild, mx, 13 - (huepft(f, 2, 7) if f > 14 else 0), f)
        kater(bild, f, x, y)
        return
    if f >= BAUM:                                       # hüpft auf den Zweig
        p = min(1, (f - BAUM) / (HAENGT - BAUM))
        x, y = bogen(p, 38, 9, 47, 7, 2)
        dreh = (38 - 13) / R * (1 - weich(f, BAUM, HAENGT)) if p < 1 else 0
        if p >= 1:
            x += round(1.2 * math.sin((f - HAENGT) * 0.25) * max(0, 1 - (f - HAENGT) / 40))
            bild.rechteck(47, 1, 17, 1, TANNE_H)        # der Zweig ragt heraus
            bild.rechteck(50, 0, 14, 1, TANNE)
    x, y = round(x), round(y)
    laeuft = bool(richtung) or BAUM <= f < HAENGT

    def drin():
        if f < ROLLT:                                   # klettert hinein
            p = min(1, (f - STEIGT) / 10)
            mx, my = bogen(p, 4, 13, 13, 11, 5)
            maus(bild, mx, my, f)
        else:
            hoch = (f // 3) % 2 if laeuft else huepft(f, 1, 7) if f > HAENGT else 0
            maus(bild, x, y + 2 - hoch, f, richtung < 0 or f >= HAENGT)
    glas(bild, x, y, dreh if f >= ROLLT else 0.9 - 0.9 * weich(f, STEIGT, ROLLT), drin)
    if f >= HAENGT:
        glanz(bild, f, x + 3, y - 1)
    kater(bild, f, x, y)
    if PLATT - 8 <= f < PLATT + 12 and 12 < x < 32:     # die Kugel rollt über ihn hinweg
        glas(bild, x, y - 1, dreh, lambda: maus(bild, x, y + 1 - (f // 3) % 2, f, richtung < 0))


bilder = szene("kammer", [], [eff("ausruf", ROLLT + 4, 16, 51, 1), eff("herz", HAENGT + 22, 26, 38, 4)], ende=ENDE, hinten=hinten, extra=extra)

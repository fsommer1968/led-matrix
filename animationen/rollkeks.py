"""Ein großer runder Keks rollt davon, und Maus, Hase und Kater rennen hungrig hinterher. Da bleibt er stehen, dreht sich um, grinst und rollt zurück, und nun laufen alle drei vor dem Keks davon."""
import math

from szene import eff, szene
from _buehne import weich
from _gestalten import maus
from _stell import stell, zimmer

NAME = "rollkeks"
TITEL = "Der Rollkeks"
MODELL = "Opus 5.6"

WAND = (30, 48, 124)
TEIG, TEIG_D, SCHOKO, KRUME = (226, 150, 76), (176, 100, 46), (96, 40, 20), (240, 175, 100)
R = 5.4
HAELT, DREHT, JAGT, ENDE = 92, 116, 132, 226
STUECKE = ((3.6, 0.9), (3.9, 2.3), (3.7, 3.9), (4.0, 5.2))


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, boden=(150, 88, 44), dunkel=(100, 56, 28))
    for b in (bild, leer):
        b.rechteck(24, 1, 17, 8, (110, 64, 34))         # Fenster mit Winternacht
        b.rechteck(25, 2, 15, 6, (12, 16, 56))
        b.rechteck(32, 2, 1, 6, (110, 64, 34))
        b.rechteck(25, 7, 15, 1, (225, 235, 255))
        b.setze(28, 3, (255, 240, 170))
        b.setze(37, 4, (255, 240, 170))


def weg(f):
    if f < HAELT:
        return -8 + 61 * (1 - (1 - f / HAELT) ** 1.35)
    if f < JAGT:
        return 53
    return 53 - 66 * ((f - JAGT) / (222 - JAGT)) ** 1.25


def keks(bild, f):
    x = weg(f)
    y = 8 - (1 if DREHT <= f < DREHT + 6 else 0)
    w = (x - 53) / R                                    # er rollt, ohne zu rutschen
    if f >= JAGT:
        w = (x - 53) / R
    c, s = math.cos(w), math.sin(w)
    schaut = -1 if f >= DREHT else 1                    # wohin die Augen schauen
    grinst = f >= DREHT
    cx, cy = round(x), y
    for dy in range(-6, 7):
        for dx in range(-6, 7):
            d = math.hypot(dx, dy)
            if d <= 5.4:
                bild.setze(cx + dx, cy + dy, TEIG if d <= 4.7 else TEIG_D)

    def tupf(a, b, farbe):                              # Punkt im Gesicht, mitgedreht
        bild.setze(cx + a * c - b * s, cy + a * s + b * c, farbe)
    for r, a in STUECKE:
        tupf(r * math.cos(a), r * math.sin(a), SCHOKO)
    for e in (-2, 2):
        tupf(e, -1, (255, 255, 255))
        tupf(e, -2, (255, 255, 255))
        tupf(e + schaut, -1, (30, 14, 20))
        tupf(e + schaut, -2, (255, 255, 255) if not grinst else SCHOKO)
    if grinst:
        for a, b in ((-3, 1), (-2, 2), (-1, 2), (0, 2), (1, 2), (2, 2), (3, 1), (-1, 3), (0, 3), (1, 3)):
            tupf(a, b, (200, 40, 60) if b == 3 else (90, 20, 30))
    else:
        for a in (-1, 0, 1):
            tupf(a, 2, (90, 20, 30))


def extra(bild, f, leer):
    x = weg(f)
    jagd = f >= JAGT
    # Maus, Hase und Kater hinter dem Keks her und dann vor ihm davon
    for n, abstand in enumerate((11, 21, 34)):
        if not jagd:
            ziel = 53 - abstand - 1
            fx = min(ziel, weg(max(0, f - 5 - 2 * n)) - abstand - 1)
            laeuft = fx < ziel - 0.3 or f < HAELT
        else:
            fx = min(53 - abstand - 1, x - abstand - 1) - 30 * weich(f, JAGT - 2, JAGT + 50) * 0.35
            laeuft = True
        links = f >= JAGT - 4 + 2 * (2 - n)
        y = 13
        if laeuft:
            y -= 1 if (f // 3 + n) % 2 else 0
        elif DREHT + 2 <= f < JAGT:                     # erschrecken und hüpfen hoch
            y -= round(2 * abs(math.sin((f - DREHT - 2) * math.pi / 14)))
        if n == 0:
            maus(bild, fx, y, f, links)
        elif n == 1:
            stell(bild, "hase", fx, y, "satz" if laeuft and (f // 4) % 2 else "geht", 0, links)
        else:
            stell(bild, "kater", fx, y, "rennt" if laeuft else "steht", f // 4, links)
    keks(bild, f)
    if f < HAELT - 6 or jagd:                           # Krümel fliegen
        s = -1 if not jagd else 1
        for k in range(3):
            g = ((f + 5 * k) % 15) / 15
            bild.setze(x + s * (5 + 5 * g), 13 - 3 * math.sin(math.pi * g), KRUME)


bilder = szene("kammer", [], [eff("ausruf", DREHT + 2, 14, 17, 1), eff("ausruf", DREHT + 4, 14, 31, 1), eff("ausruf", DREHT + 6, 14, 41, 3)], ende=ENDE, hinten=hinten, extra=extra)

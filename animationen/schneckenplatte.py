"""Beim Silvesterfest zerbricht die Schallplatte, und keiner kann mehr tanzen. Da legt sich die Schnecke mit ihrem runden Haus auf den Plattenspieler, die Nadel senkt sich auf die Spirale, und alle tanzen weiter, nur der Schnecke ist am Ende schwindelig."""
import math

from szene import eff, sternchen, szene
from _buehne import huepft, scheibe, weich
from _figurinen import hase
from _form import anteil, strich
from _gestalten import maus
from _raffen import gerafft
from _stell import zimmer

NAME = "schneckenplatte"
TITEL = "Die Schneckenplatte"
MODELL = "Opus 5.6"

WAND = (70, 34, 104)
TELLER, PLATTE, GLANZ, ETIKETT = (176, 186, 226), (18, 16, 34), (110, 112, 160), (255, 80, 110)
HAUS, HAUS_D, KOERPER, AUGE = (255, 196, 90), (214, 92, 60), (150, 225, 130), (20, 16, 40)
ARM, ARM_H = (210, 218, 245), (255, 215, 70)
CX, CY = 20, 7
KRACH, FORT, KOMMT, DA, NADEL, SPIELT, SCHNELL, HALT, ENDE = 40, 58, 62, 100, 108, 118, 170, 212, 254


def drehung(f):
    """Aufsummierter Drehwinkel des Tellers."""
    if f < KRACH:
        return f * 0.16
    if f < SPIELT:
        return 0
    u = min(f, HALT) - SPIELT
    w = 0.13 * u + 0.0011 * u * u
    if f > HALT:                                        # läuft langsam aus
        v = min(20, f - HALT)
        w += 0.3 * (v - v * v / 40)
    return w


def musik(f):
    return f < KRACH or SPIELT <= f < HALT


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, boden=(150, 84, 44), dunkel=(90, 46, 26))
    for b in (bild, leer):
        scheibe(b, CX, CY, 6.4, TELLER)


def haus(bild, x, y, w):
    """Schneckenhaus von der Seite, zugleich die Platte: eine Spirale, um w gedreht."""
    scheibe(bild, x, y, 5.2, HAUS)
    for k in range(64):
        t = k / 63
        a = w + t * 4.4 * math.pi
        bild.setze(x + 4.9 * t * math.cos(a), y + 4.9 * t * math.sin(a), HAUS_D)


def kopf(bild, x, y, auge=True):
    bild.rechteck(round(x) - 1, round(y) - 1, 3, 3, KOERPER)
    if auge:
        bild.setze(x, y, AUGE)


def extra(bild, f, leer):
    w = drehung(f)
    # erst die Schallplatte
    if f < FORT + 10:
        ab = max(0, f - KRACH)
        fall = 0 if ab < 8 else (ab - 8) ** 2 * 0.07
        for dy in range(-6, 7):
            for dx in range(-6, 7):
                r = math.hypot(dx, dy)
                if r > 5.5:
                    continue
                q = 0 if ab == 0 else (1 if dx + (dy % 3) > 1 else -1)
                x, y = CX + dx + q * min(3, ab * 0.5) + (0.12 * ab * q if ab > 8 else 0), CY + dy + fall
                if y > 13.5:
                    continue
                a = math.atan2(dy, dx) - w
                c = ETIKETT if r < 1.9 else GLANZ if abs(math.sin(a)) < 0.17 and 3 < r < 5 else PLATTE
                bild.setze(x, y, c)
        if 0 < ab < 8:                                  # der Sprung
            for dx, dy in ((0, -5), (1, -3), (0, -1), (1, 1), (0, 3), (1, 5)):
                bild.setze(CX + dx, CY + dy, (255, 255, 255))
    # dann die Schnecke
    if KOMMT <= f < DA:
        p = weich(f, KOMMT, DA)
        x, y = -9 + (CX + 9) * p, 8 - p
        bild.rechteck(round(x) - 6, 13, 15, 1, KOERPER)
        bild.rechteck(round(x) + 6, 10, 3, 4, KOERPER)
        kopf(bild, x + 8, 9)
        bild.rechteck(round(x) + 7, 5 + (f // 8) % 2, 1, 3, KOERPER)
        bild.rechteck(round(x) + 9, 5 + (f // 8) % 2, 1, 3, KOERPER)
        haus(bild, x, y, 0)
    elif f >= DA:
        haus(bild, CX, CY, w)
        a = w - 0.5                                     # der Kopf schaut am Rand heraus und fährt mit
        hx, hy = CX + 5.8 * math.cos(a), CY + 5.8 * math.sin(a)
        for d in (-0.35, 0.35):
            fy = CY + 7.8 * math.sin(a + d)
            if fy < 13.5:                               # nicht in den Fußboden
                bild.setze(CX + 7.8 * math.cos(a + d), fy, KOERPER)
        kopf(bild, hx, hy, f < HALT or (f // 5) % 2)
    # der Tonarm
    auf = 1 if f < KRACH else 1 - weich(f, KRACH, KRACH + 8) + weich(f, NADEL, SPIELT)
    ex, ey = 32 - 7 * auf, 11 - 3 * auf
    strich(bild, [(32, 2), (32, 5), (ex, ey)], ARM)
    bild.rechteck(31, 1, 3, 3, ARM_H)
    bild.rechteck(round(ex) - 1, round(ey), 2, 2, ARM_H)
    # die Gäste
    tanzt = musik(f)
    for n, x in enumerate((43, 55)):
        if tanzt:
            dx = round(2 * math.sin(f * 0.18 + n * 3))
            hoch = huepft(f + 4 * n, 2, 7 if f > SCHNELL else 9)
        else:
            dx, hoch = 0, 0
        if n == 0:
            maus(bild, x + dx, 13 - hoch, f, math.cos(f * 0.18) < 0 if tanzt else True, (255, 215, 60))
        else:
            hase(bild, x + dx, 13 - hoch, f, froh=tanzt)
        if KRACH + 14 <= f < DA and (f + 9 * n) % 24 > 10:      # traurig
            bild.setze(x - 1, 12 + ((f + 9 * n) % 24 - 10) // 8, (130, 210, 255))
    # der Schnecke ist schwindelig: Zwei Sternchen tanzen über ihr
    if f >= HALT + 6:
        for k in range(2):
            sternchen(bild, 5 + 30 * k, 4 + round(1.4 * math.sin(f * 0.25 + 3 * k)), farbe=(255, 235, 90))


bilder = gerafft(szene("kammer", [], [eff("note", 10, 22, 35, 6), eff("ausruf", KRACH, 12, 49, 3), eff("note", SPIELT + 6, 22, 36, 6), eff("note", SPIELT + 30, 22, 49, 5), eff("note", SCHNELL, 20, 36, 6), eff("note", SCHNELL + 22, 20, 49, 5), eff("herz", HALT + 8, 24, 38, 5)], ende=ENDE, hinten=hinten, extra=extra), 236)

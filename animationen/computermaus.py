"""Die Maus verliebt sich in eine schöne weiße Maus mit einem langen Schwanz, sie bringt ihr eine Blume und einen Käse, doch die rührt sich nicht. Enttäuscht setzt sie sich auf sie drauf, da macht es klick, und auf dem großen Bildschirm platzt ein Feuerwerk, und bei jedem Hüpfer noch eines."""
import math

from szene import szene
from _beiwerk import herz
from _buehne import weich
from _figurinen import bogen
from _gestalten import maus
from _kabinett import wenig_farben
from _raffen import gerafft
from _requisiten import kaese
from _stell import zimmer
from _strahlen import strahlen
from _truhe import Ausschnitt

NAME = "computermaus"
TITEL = "Die schöne weiße Maus"
MODELL = "Opus 5.6"

WAND, SCHIRM = (96, 64, 160), (32, 32, 96)
CX = 23                                                 # die Computermaus
BLUME, LEGT1, HOLT, KAESE, LEGT2, WARTET, SETZT, KLICK, ENDE = 12, 40, 50, 66, 88, 98, 120, 130, 254
TAKT = 24
FARBEN = (((255, 240, 180), (255, 70, 90)), ((255, 255, 220), (90, 200, 255)), ((255, 220, 255), (255, 100, 210)), ((255, 255, 200), (120, 240, 120)), ((255, 250, 210), (255, 190, 60)))
ZIELE = ((44, 5), (55, 6), (50, 4), (43, 7), (56, 5))


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (224, 160, 96), (160, 96, 64))
    for b in (bild, leer):
        b.rechteck(37, 0, 26, 12, (224, 224, 255))      # Bildschirm
        b.rechteck(38, 1, 24, 10, SCHIRM)
        b.rechteck(47, 12, 6, 1, (160, 160, 224))
        b.rechteck(44, 13, 12, 1, (192, 192, 224))


def blume(b, x, y):
    x, y = round(x), round(y)
    b.rechteck(x, y - 3, 1, 4, (70, 210, 110))
    for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
        b.setze(x + dx, y - 5 + dy, (255, 90, 120))
    b.setze(x, y - 5, (255, 230, 90))


def extra(bild, f, leer):
    klicks = [KLICK + TAKT * k for k in range(5)]
    # Mauszeiger und Feuerwerk auf dem Bildschirm
    s = Ausschnitt(bild, 38, 1, 61, 10)
    for k, t in enumerate(klicks):
        strahlen(s, f, t, ZIELE[k][0], ZIELE[k][1], FARBEN[k], 5, SCHIRM, 26)
    px, py = 49, 6
    for k, t in enumerate(klicks):
        q = weich(f, t - 12, t - 3)
        px, py = px + (ZIELE[k][0] - px) * q, py + (ZIELE[k][1] - py) * q
    if not any(t <= f < t + 12 for t in klicks):
        for dy, z in enumerate(("w...", "ww..", "www.", "wwww", ".w..")):
            for dx, c in enumerate(z):
                if c == "w":
                    s.setze(px + dx, py - 1 + dy, (255, 255, 255))
    # Kabel und Computermaus
    druck = 1 if any(t <= f < t + 4 for t in klicks) else 0
    for x in range(CX + 5, 45):
        bild.setze(x, 12 + round(0.9 * math.sin(x * 0.6)), (70, 60, 120))
    bild.rechteck(CX - 4, 9 + druck, 9, 5 - druck, (250, 250, 255))
    bild.rechteck(CX - 5, 10 + druck, 11, 4 - druck, (250, 250, 255))
    bild.rechteck(CX - 5, 13, 11, 1, (176, 184, 226))
    bild.rechteck(CX + 1, 9 + druck, 1, 3, (150, 160, 210))
    bild.setze(CX + 3, 9 + druck, (255, 70, 90) if druck or (f // 12) % 2 else (150, 160, 210))
    # die Maus: Blume, Käse, Enttäuschung, Klick
    if f < HOLT:
        x = -8 + 19 * weich(f, BLUME, LEGT1 - 8)
        maus(bild, x, 13, f)
        if f < LEGT1:
            blume(bild, x + 4, 12)
        if LEGT1 - 14 <= f < HOLT:
            herz(bild, 10, 2, (255, 90, 150))
    elif f < KAESE:
        q = weich(f, HOLT, HOLT + 14)
        maus(bild, 11 - 19 * q, 13, f, links=True)
    elif f < SETZT:
        x = -10 + 19 * weich(f, KAESE, LEGT2 - 6)
        maus(bild, x, 13 + 0, f, zu_=f > WARTET and (f // 8) % 2 == 0)
        if f < LEGT2:
            kaese(bild, x - 1, 8)
        if WARTET <= f < SETZT:                         # nicht einmal ein Piep
            for k in range(min(3, (f - WARTET) // 5)):
                bild.rechteck(5 + 4 * k, 4, 2, 2, (230, 236, 255))
    if LEGT1 <= f:
        blume(bild, 14, 13)
    if f >= SETZT:
        if f < KLICK:
            p = (f - SETZT) / (KLICK - SETZT)
            x, y = bogen(p, 9, 13, CX - 1, 8, 6)
        else:
            u = (f - KLICK) % TAKT
            x, y = CX - 1, 8 + (1 if u < 4 else 0)
            if u >= TAKT - 9 and f < klicks[-1]:
                y = 8 - round(3 * math.sin(math.pi * (u - TAKT + 9) / 9))
        maus(bild, x, y, f, zu_=f > KLICK + 20 and (f // 9) % 3 == 0)
    if LEGT2 <= f:                                      # der Käse landet neben ihr
        p = min(1, (f - LEGT2) / 7)
        kaese(bild, 8 - 5 * p, 8 + 5 * p * p)


bilder = wenig_farben(gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208), 16)

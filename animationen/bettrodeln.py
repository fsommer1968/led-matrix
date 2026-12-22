"""Das Kind schläft in seinem Bett, da rollt das Bett leise zur Tür hinaus, saust den verschneiten Hang hinunter, fliegt über die Schanze und über den staunenden Schneemann hinweg und rollt durch die andere Tür wieder in die Stube. Am Morgen wacht das Kind auf und hat Schnee auf der Decke."""
import math

from basis import mischen
from szene import szene
from _beiwerk import frage
from _buehne import scheibe, weich
from _pfad import pfad
from _raffen import gerafft
from _schwenk import Blick
from _zutaten import zett

NAME = "bettrodeln"
TITEL = "Das Bett geht rodeln"
MODELL = "Opus 5.6"

WAND, DIELE, DIELE_D = (60, 44, 120), (150, 84, 40), (96, 50, 30)
NACHT, SCHNEE, SCHNEE_D, MORGEN = (14, 22, 86), (232, 238, 255), (150, 168, 226), (255, 200, 110)
HOLZ, HOLZ_D, DECKE, HAUT, HAAR = (226, 150, 84), (160, 94, 54), (240, 60, 90), (248, 206, 170), (190, 100, 40)
TUER1, TUER2 = 58, 402                                  # Weltspalten der beiden Türen
KANTE, TAL, SCHANZE, LANDET = 74, 214, 250, 300         # Hangkante, Talsohle, Absprung, Landung
TIEFE = 44
ROLLT, HALT, MORGENS, WACH, ENDE = 34, 172, 184, 204, 254
NEU = TUER2 + 6                                         # linke Kante der zweiten Stube


def boden(x):
    """Weltzeile des Bodens an der Weltspalte x (ohne die Luft unter dem Sprung)."""
    if x < KANTE:
        return 14
    if x < TAL:
        p = (x - KANTE) / (TAL - KANTE)
        return 14 + TIEFE * (p * p * (3 - 2 * p))
    if x < SCHANZE:
        p = max(0, (x - TAL - 12) / (SCHANZE - TAL - 12))
        return 14 + TIEFE - 5 * p * p
    return 14 + TIEFE


def ort(f):
    """Weltspalte des Bettes, Weltzeile seiner Rollen, Neigung."""
    x = pfad(f, [(ROLLT, 22, 0), (ROLLT + 22, 54, 0), (ROLLT + 36, 88, 0), (ROLLT + 98, 330, 0), (HALT - 16, 406, 0), (HALT, NEU + 22, 0)])[0]
    if SCHANZE <= x < LANDET:
        p = (x - SCHANZE) / (LANDET - SCHANZE)
        y0 = boden(SCHANZE - 1)
        return x, y0 + (14 + TIEFE - y0) * p - 4 * 13.5 * p * (1 - p), -0.25 + 0.5 * p
    return x, boden(x), (boden(x + 5) - boden(x - 5)) / 10 if x < SCHANZE - 5 else 0


def hinten(bild, f, leer):
    leer.rechteck(0, 0, 64, 14, WAND)
    leer.rechteck(0, 14, 64, 1, DIELE)
    leer.rechteck(0, 15, 64, 1, DIELE_D)


def welt(b, bild, f, hell):
    for sx in range(64):
        x = sx + b.dx
        g = round(boden(x)) - b.dy
        if x < TUER1 or x > TUER2:                      # drinnen
            bild.rechteck(sx, 0, 1, 16, WAND if hell == 0 else mischen(WAND, (150, 110, 170), hell))
            bild.rechteck(sx, g, 1, 1, DIELE)
            bild.rechteck(sx, g + 1, 1, 16 - g, DIELE_D)
        else:
            bild.rechteck(sx, 0, 1, 16, NACHT)
            if g < 16:
                bild.rechteck(sx, g, 1, 1, SCHNEE)
                bild.rechteck(sx, g + 1, 1, max(0, 15 - g), SCHNEE_D)
    # die beiden Hauswände mit der offenen Tür
    for x0 in (TUER1, TUER2 - 2):
        g = round(boden(x0))
        b.rechteck(x0, g - 40, 3, 29, HOLZ_D)
        b.rechteck(x0, g - 11, 3, 1, HOLZ)
    # Fenster in beiden Stuben
    for x0 in (38, NEU + 38):
        g = round(boden(x0))
        b.rechteck(x0, g - 12, 11, 8, HOLZ)
        b.rechteck(x0 + 1, g - 11, 9, 6, NACHT if x0 == 38 else mischen(NACHT, MORGEN, hell))
        b.rechteck(x0 + 5, g - 11, 1, 6, HOLZ)
        if x0 > 38 and hell > 0.5:
            b.rechteck(x0 + 7, g - 9, 2, 2, (255, 250, 200))
    # Tannen am Hang
    for x0 in (100, 128, 160, 190, 226, 322, 350, 380):
        g = round(boden(x0))
        for k in range(8):
            h = (0, 1, 2, 1, 2, 3, 2, 4)[k]
            b.rechteck(x0 - h, g - 9 + k, 2 * h + 1, 1, (30, 140, 90))
        b.setze(x0, g - 9, SCHNEE)
        b.rechteck(x0 - 1, g - 1, 2, 1, (150, 90, 60))


def schneemann(b, f):
    x, g = 276, 14 + TIEFE
    scheibe(b, x, g - 4, 4, SCHNEE)
    scheibe(b, x, g - 10, 2.6, (255, 255, 255))
    b.rechteck(x - 2, g - 12, 1, 2, (20, 20, 60))       # er schaut nach oben
    b.rechteck(x + 1, g - 12, 1, 2, (20, 20, 60))
    b.rechteck(x, g - 9, 2, 1, (255, 140, 40))
    b.rechteck(x - 1, g - 8, 2, 1, (60, 40, 90))
    b.rechteck(x - 3, g - 13, 7, 1, (90, 90, 160))
    b.rechteck(x - 2, g - 15, 5, 2, (90, 90, 160))


def bett(b, x, y, neigung, f, wach, schnee):
    x, y = round(x), round(y)

    def setze(dx, dy, farbe):
        b.setze(x + dx, y + dy + round(neigung * dx), farbe)

    for dy in range(-9, -1):                            # Kopfteil und Fußteil
        setze(-9, dy, HOLZ)
        setze(-8, dy, HOLZ)
    for dy in range(-6, -1):
        setze(8, dy, HOLZ)
        setze(9, dy, HOLZ)
    for dx in range(-9, 10):
        setze(dx, -2, HOLZ_D)
        if abs(dx) in (7, 8):
            setze(dx, -1, (230, 234, 255))
    for dx in range(-7, 8):
        setze(dx, -3, (250, 250, 255))
    if not wach:                                        # es schläft
        for dx in range(-7, -1):
            setze(dx, -4, (250, 250, 255))
        for dx in range(-6, -1):
            for dy in range(-7, -4):
                setze(dx, dy, HAUT)
            setze(dx, -8, HAAR)
        setze(-7, -7, HAAR)
        setze(-7, -6, HAAR)
        setze(-4, -6, (150, 90, 80))
        setze(-2, -6, (150, 90, 80))
    else:
        for dx in range(-5, 0):
            for dy in range(-9, -6):
                setze(dx, dy, HAUT)
            setze(dx, -10, HAAR)
            setze(dx, -6, (120, 190, 255))
            setze(dx, -5, (120, 190, 255))
        setze(-6, -9, HAAR)
        auf = f % 40 > 3
        for dx in (-3, -1):
            setze(dx, -8, (24, 16, 44) if auf else (150, 90, 80))
    atmet = 1 if not wach and (f // 16) % 2 else 0
    for dx in range(-2 if wach else -1, 8):
        for dy in range(-5 - atmet, -2):
            setze(dx, dy, DECKE)
        if schnee and (dx % 4 != 1):
            setze(dx, -6 - atmet, (255, 255, 255))
            if dx % 4 in (2, 3):
                setze(dx, -7 - atmet, (255, 255, 255))


def extra(bild, f, leer):
    x, y, neigung = ort(f)
    cx = x - 22
    if f >= HALT - 16:
        cx = min(cx, NEU)
    hoch = y - 14
    if SCHANZE <= x < LANDET:                           # beim Sprung bleibt der Schneemann im Bild
        p = (x - SCHANZE) / (LANDET - SCHANZE)
        hoch = y - 14 + 5 * math.sin(p * math.pi)
    b = Blick(bild, cx, hoch)
    hell = weich(f, MORGENS, WACH)
    welt(b, bild, f, hell)
    if TUER1 < x < TUER2:
        for k, (sx, sy) in enumerate(((6, 2), (19, 4), (33, 1), (47, 3), (59, 2))):
            bild.setze(sx, sy, (190, 200, 250))
    schneemann(b, f)
    wach = f >= WACH
    bett(b, x, y, neigung, f, wach, x > 120)
    if KANTE < x < SCHANZE or LANDET <= x < 330:        # Schnee stiebt hinter dem Bett
        for k in range(5):
            u = (f * 2 + 3 * k) % 12
            b.setze(x - 11 - u, y - 1 - (u * (12 - u)) // 10 - k % 2 - 0.3 * u * neigung * 3, (255, 255, 255))
    if not wach and (f < ROLLT + 10 or f > HALT - 4):
        zett(bild, f, 28, 1)
    if wach and f > WACH + 6:
        frage(bild, 26, 1)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 216)

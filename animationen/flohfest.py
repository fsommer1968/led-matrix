"""Auf dem Rücken des schlafenden Hundes blitzt es bunt, die Maus wundert sich und hält die Lupe darüber. Da feiern lauter winzige Flöhe mit Partyhütchen ihr eigenes Feuerwerk, bis der Hund sich kratzt und alle auf die Maus hinüberspringen."""
import math

from szene import eff, schnarchen, szene
from _buehne import weich
from _stell import bluete, stell, zimmer

NAME = "flohfest"
TITEL = "Das Flohfest"
MODELL = "Opus 5.6"

WAND = (36, 26, 92)
FELL, FELL_D, OHR, NASE, TEPPICH = (240, 214, 170), (200, 160, 110), (150, 84, 40), (16, 10, 16), (180, 40, 60)
RING, GRIFF, NACHT = (255, 200, 60), (190, 110, 50), (16, 22, 84)
BUNT = [(255, 70, 100), (255, 215, 60), (90, 230, 130), (100, 200, 255), (255, 120, 230)]
RX, RY = 36, 7                                          # Mitte der Lupe
KOMMT, HOLT, LUPE, FEST, WEGL, WACHT, KRATZT, SPRINGEN, JUCKT, ENDE = 18, 40, 48, 56, 132, 138, 146, 164, 176, 224


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (180, 110, 50), (110, 60, 24))


def hund(bild, f):
    """Liegt mit dem Kopf rechts; beim Kratzen kommt das Hinterbein hoch."""
    wach = f >= WACHT
    atmet = 1 if (f // 16) % 2 and not wach else 0
    w = (f // 2) % 2 if KRATZT <= f < SPRINGEN + 4 else 0
    bild.rechteck(20, 14, 42, 1, TEPPICH)
    # Rumpf
    bild.rechteck(24 + w, 8 - atmet, 22, 6 + atmet, FELL)
    bild.rechteck(23 + w, 9 - atmet, 24, 4 + atmet, FELL)
    bild.rechteck(26 + w, 7 - atmet, 17, 1, FELL)
    bild.rechteck(28 + w, 10, 7, 3, FELL_D)             # Fleck
    if not (KRATZT <= f < SPRINGEN + 4):
        bild.rechteck(24, 12, 9, 2, FELL_D)             # Hinterbein
        bild.rechteck(18, 12 - ((f // 5) % 2 if wach else 0), 6, 1, FELL)
    else:                                               # kratz, kratz
        k = (f // 2) % 2
        bild.linie(28, 12, 24, 8 + k, FELL_D)
        bild.linie(28, 13, 25, 8 + k, FELL_D)
        bild.rechteck(24, 5 + 2 * k, 8, 2, FELL_D)
    bild.rechteck(40, 13, 11, 1, FELL_D)                # Vorderpfoten
    # Kopf
    hy = 6 - (2 if wach else 0)
    bild.rechteck(46 + w, hy, 9, 7, FELL)
    bild.rechteck(47 + w, hy - 1, 7, 1, FELL)
    bild.rechteck(54 + w, hy + 3, 5, 4, FELL)
    bild.rechteck(58 + w, hy + 2, 2, 2, NASE)
    bild.rechteck(45 + w, hy, 3, 6, OHR)
    if wach:
        bild.rechteck(51 + w, hy + 1, 2, 2, (255, 255, 255))
        bild.setze(51 + w, hy + 2, NASE)
    else:
        bild.rechteck(51 + w, hy + 2, 3, 1, NASE)
    if f >= SPRINGEN + 6:
        bild.rechteck(55, hy + 6, 3, 1, (220, 60, 80))


def fuenkchen(bild, f, x, y):
    """Von weitem sind es nur winzige bunte Punkte."""
    for k in range(5):
        u = (f + 5 * k) % 24
        if u < 13:
            c = BUNT[(k + f // 20) % 5]
            px = x + (k * 7) % 13 - 6
            bild.setze(px, y - min(3, u), c)
            if u > 4:
                bild.setze(px - 1, y - 3, c)
                bild.setze(px + 1, y - 3, c)
                bild.setze(px, y - 4, c)


def lupe(bild, f):
    vergr = weich(f, LUPE, FEST) * (1 - weich(f, WEGL, WEGL + 6))
    if vergr <= 0.05:
        return
    r = 7.4 * vergr
    innen = {}

    class Fenster:                                      # zeichnet nur ins Glas
        @staticmethod
        def setze(x, y, c):
            if math.hypot(round(x) - RX, round(y) - RY) <= r - 0.6:
                bild.setze(x, y, c)

        @staticmethod
        def hole(x, y):
            return bild.hole(x, y)

    bild.linie(RX - 6, RY + 4, 21, 12, GRIFF)
    bild.linie(RX - 6, RY + 5, 21, 13, GRIFF)
    for y in range(16):
        for x in range(RX - 9, RX + 10):
            d = math.hypot(x - RX, y - RY)
            if d <= r + 0.6:
                bild.setze(x, y, RING if d > r - 0.6 else NACHT)
    g = Fenster()
    for x in range(RX - 8, RX + 9):                     # das Fell, riesengroß
        for y in range(RY + 5, 16):
            g.setze(x, y, FELL if (x + y) % 5 else FELL_D)
        if x % 3 == 0:
            g.setze(x, RY + 4, FELL)
    for n in range(12):
        t = FEST - 4 + 9 * n
        bluete(g, f, t, RX + (-4, 3, 0)[n % 3], RY - 4 + n % 2, BUNT[n % 5], NACHT, 3)
    for n, dx in enumerate((-4, 0, 4)):                 # die Flöhe tanzen
        hy = RY + 4 - (2 if (f // 4 + n) % 3 == 0 else 0)
        for dy, z in enumerate((".kkk.", "kwkwk", ".kkk.")):
            for k, c in enumerate(z):
                if c != "." and (n != 1 or k in (1, 2, 3)):
                    g.setze(RX + dx - 2 + k, hy - 2 + dy, (235, 110, 70) if c == "k" else (255, 255, 255))
        g.setze(RX + dx, hy - 3, BUNT[n])
        g.setze(RX + dx, hy - 4, (255, 255, 255))


def maus(bild, f):
    if f < KOMMT:
        return
    x = -5 + 20 * weich(f, KOMMT, HOLT)
    y, h, links = 13, "geht" if f < HOLT else "steht", False
    if WACHT <= f < SPRINGEN + 8:
        x = 15 - 5 * weich(f, WACHT, WACHT + 8)
        h = "schreck" if f < SPRINGEN + 8 and f >= WACHT + 8 else "steht"
    elif f >= SPRINGEN + 8:
        x = 10
        if f >= JUCKT:                                  # jetzt juckt es sie
            x += (f // 2) % 2
            h = "schreck" if (f // 10) % 2 else "steht"
    stell(bild, "maeuschen", x, y, h, f // 4, links)
    if f >= JUCKT and (f // 3) % 2:
        bild.rechteck(round(x) - 5, 9, 1, 2, (190, 190, 210))
        bild.rechteck(round(x) + 5, 9, 1, 2, (190, 190, 210))


def extra(bild, f, leer):
    hund(bild, f)
    if f < SPRINGEN:
        if not FEST <= f < WEGL:
            fuenkchen(bild, f, 35, 6 if f < WACHT else 7)
    else:
        for n in range(5):                              # hopp, alle hinüber
            p = (f - SPRINGEN - n) / 11
            if 0 <= p < 1:
                bild.rechteck(round(35 - 25 * p + n), round(6 + 1 * p - 20 * p * (1 - p)), 1, 1, BUNT[n])
        if f >= JUCKT:
            fuenkchen(bild, f, 11, 7)
    if f < WACHT:
        if f < LUPE or f >= WEGL + 4:
            schnarchen(bild, f, 57, 1, (190, 200, 255))
    maus(bild, f)
    lupe(bild, f)


bilder = szene("kammer", [], [eff("frage", HOLT - 2, 13, 21, 2), eff("ausruf", WACHT, 14, 50, -2)], ende=ENDE, hinten=hinten, extra=extra)

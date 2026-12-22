"""Dem Kind fliegt der runde gelbe Luftballon davon, und am Himmel stehen auf einmal zwei Monde nebeneinander. Der echte schielt verdutzt hinüber und rückt näher, da kitzelt eine Rakete den falschen, und er zerplatzt zu lauter Sternen."""
import math

from szene import eff, szene
from _buehne import draussen, huepft, scheibe, weich
from _figurinen import kind

NAME = "zweiter_mond"
TITEL = "Der zweite Mond"
MODELL = "Opus 5.6"

HIMMEL = (16, 22, 92)
MOND, MOND_D, AUGE = (255, 228, 120), (240, 196, 80), (60, 36, 60)
LOS, OBEN, SIEHT, RUECKT, RAKETE, PENG, ENDE = 34, 78, 88, 104, 148, 164, 246
FUNKEN = ((255, 90, 130), (90, 220, 255), (255, 240, 120), (140, 250, 130), (220, 140, 255))


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for b in (bild, leer):
        for x, y in ((3, 3), (17, 1), (61, 9)):
            b.setze(x, y, (180, 190, 240))


def ballonort(f):
    if f < LOS:
        return 18 + 0.6 * math.sin(f * 0.15), 5
    p = weich(f, LOS, OBEN)
    return 18 + 12 * p + 1.5 * math.sin(f * 0.12) * (1 - p), 5 + round(0.5 * math.sin(f * 0.1))


def mond(bild, f):
    x = 55 - 11 * weich(f, RUECKT, RUECKT + 20) + 4 * weich(f, PENG, PENG + 5)
    y = 5 + (0 if f < PENG or f > PENG + 14 else -(f // 2) % 2)
    x = round(x)
    scheibe(bild, x, y, 4.3, MOND)
    for a, b in ((3, 2), (2, 3), (3, 1)):               # leiser Schatten rechts
        bild.setze(x + a, y + b, MOND_D)
    zu = f % 52 < 3
    links = SIEHT <= f < PENG
    froh = f > PENG + 26 or RUECKT + 22 <= f < RAKETE + 6
    schreck = PENG <= f < PENG + 26
    for ex in (-3, 1):
        if froh or zu:
            bild.rechteck(x + ex, y - 1, 2, 1, AUGE)
        else:
            bild.rechteck(x + ex, y - 2, 2, 2, (255, 255, 255))
            bild.setze(x + ex + (0 if links else 1), y - 1, AUGE)
    if schreck:
        bild.rechteck(x - 1, y + 1, 2, 2, AUGE)
    elif froh:
        for a, b in ((-2, 1), (-1, 2), (0, 2), (1, 1)):
            bild.setze(x + a, y + b, (200, 80, 60))
        for a in (-4, 3):
            bild.setze(x + a, y + 1, (255, 150, 110))
    elif links:                                         # schiefer, verdutzter Mund
        bild.rechteck(x - 2, y + 2, 2, 1, AUGE)
    else:
        bild.rechteck(x - 2, y + 2, 4, 1, (200, 100, 60))


def extra(bild, f, leer):
    mond(bild, f)
    bx, by = ballonort(f)
    if f < PENG:                                        # der Luftballon mit Knoten und Schnur
        x, y = round(bx), round(by)
        wackelt = (f // 2) % 2 if RAKETE + 8 < f else 0
        x += wackelt
        lang = 5 if f >= LOS else 0
        if f < LOS:
            bild.linie(x, y + 5, 12, 10, (235, 235, 255))
        else:
            for k in range(lang):
                bild.setze(x + round(math.sin(f * 0.2 + k * 0.9)), y + 6 + k, (235, 235, 255))
        scheibe(bild, x, y, 4.3, MOND)
        bild.rechteck(x - 1, y + 5, 3, 1, MOND_D)
        bild.rechteck(x - 3, y - 2, 1, 2, (255, 255, 235))
        bild.setze(x - 2, y - 3, (255, 255, 235))
        for a, b in ((3, 2), (2, 3), (3, 1)):
            bild.setze(x + a, y + b, MOND_D)
    if RAKETE <= f < PENG:                              # die Rakete kitzelt ihn von unten
        p = (f - RAKETE) / (PENG - RAKETE)
        y = 14 - 3.5 * p - (1 if p > 0.8 else 0)
        rx = round(bx) - 6 + 6 * weich(f, RAKETE, PENG)
        for k, c in enumerate(((255, 255, 255), (240, 60, 90), (240, 60, 90), (255, 200, 60))):
            if y + k < 16:
                bild.setze(rx, y + k, c)
    if f >= PENG:                                       # lauter Sterne
        u = f - PENG
        for k in range(12):
            w = 2 * math.pi * k / 12 + 0.2
            r = 3 + 15 * (1 - math.exp(-u / 9)) * (1 if k % 2 else 0.6)
            x = 30 + r * math.cos(w)
            y = 6 + 0.5 * r * math.sin(w) + 0.0016 * u * u * (1 + k % 3 * 0.4)
            if y > 13 or (u + k) % 5 == 0 and u > 30:
                continue
            c = FUNKEN[k % 5]
            bild.setze(x, y, (255, 255, 255) if u < 5 else c)
            if u < 46 or k % 3 == 0:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    bild.setze(x + dx, y + dy, c)
    # das Kind
    kx, ky = 9, 13
    if LOS <= f < LOS + 26:                             # hüpft hinterher
        kx = 9 + 5 * weich(f, LOS, LOS + 24)
        ky -= huepft(f, 4, 7)
    elif f >= LOS + 26:
        kx = 14
        if f > PENG + 8:
            ky -= huepft(f, 3)
    kind(bild, kx, ky, f, froh=f > PENG + 8)
    if f < LOS + 26 and f >= LOS or f > PENG + 8:       # Arme nach oben
        bild.rechteck(round(kx) + 2, round(ky) - 6, 1, 3, (50, 130, 245))
        bild.rechteck(round(kx) - 4, round(ky) - 6, 1, 3, (50, 130, 245))


bilder = szene("kammer", [], [eff("frage", SIEHT, 16, 47, 1), eff("herz", RUECKT + 24, 20, 37, 3)], ende=ENDE, hinten=hinten, extra=extra)

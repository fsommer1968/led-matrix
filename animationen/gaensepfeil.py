"""Die Wildgänse ziehen im Keil davon, doch unten im Schnee hat die kleinste den Anschluss verloren. Da kommen alle zurück und bilden am Himmel einen Pfeil, der auf sie zeigt, und mit ihr als Spitze wird daraus ein großes Herz."""
import math

from szene import eff, szene
from _buehne import draussen, huepft, weich
from _form import mal

NAME = "gaensepfeil"
TITEL = "Der Gänsepfeil"
MODELL = "Opus 5.6"

HIMMEL = (36, 58, 150)
GANS = [[".w...", "wwwwo"], ["wwwwo", ".w..."]]
KLEIN = [["....y.", ".yyyko", "yyyyy.", ".yyy..", ".o.o.."], ["y...y.", "yyyyko", ".yyyy.", ".yyy..", ".o.o.."]]
FARBE = {"w": (255, 255, 255), "o": (255, 150, 40), "y": (255, 225, 90), "k": (30, 20, 50)}
MX = 32
ROSA = (170, 50, 130)
# Plätze der elf Gänse: Keil (Spitze rechts), Pfeil nach unten, Herz
KEIL = ((14, 4), (9, 3.2), (9, 4.8), (4, 2.4), (4, 5.6), (-1, 1.6), (-1, 6.4), (-6, 0.8), (-6, 7.2), (-11, 0), (-11, 8))
PFEIL = ((32, 7), (27, 5.4), (37, 5.4), (22, 3.7), (42, 3.7), (17, 2), (47, 2), (32, 5.2), (32, 3.4), (32, 1.6), (32, 0))
HERZ = ((32, 4), (28, 11), (36, 11), (23, 9), (41, 9), (20, 6), (44, 6), (20, 3), (44, 3), (25, 1), (39, 1))
WEG, FRAGT, KOMMEN, ZEIGT, STEIGT, HERZT, ZIEHT, ENDE = 54, 62, 92, 118, 146, 170, 218, 248


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)


def gans(bild, x, y, f, k, links=False):
    z = GANS[(f // 5 + k) % 2]
    mal(bild, x, y + ((f // 5 + k) % 2), z, FARBE, links)


def extra(bild, f, leer):
    if f < WEG:                                         # der Keil zieht vorbei
        for k, (x, y) in enumerate(KEIL):
            gans(bild, x + 72 * f / WEG, y, f, k)
    if HERZT <= f < ZIEHT + 4:                          # rosa Schimmer füllt das Herz
        gross = weich(f, HERZT, HERZT + 14) * (1 - weich(f, ZIEHT - 4, ZIEHT + 4))
        for y in range(1, 13):
            for x in range(19, 46):
                u, v = (x - MX) / 11.5, (6.2 - y) / 6.4 + 0.12
                if gross > 0.05 and (u * u + v * v - 0.62) ** 3 < u * u * v ** 3 * 1.1 * gross - 0.35 * (1 - gross):
                    bild.setze(x, y, ROSA)
    if f >= KOMMEN:
        for k in range(11):
            sx, sy = 76 + 2 * abs(KEIL[k][1] - 4), KEIL[k][1]
            p = weich(f, KOMMEN + k, ZEIGT)
            q = weich(f, STEIGT + 4, HERZT)
            x = sx + (PFEIL[k][0] - sx) * p + (HERZ[k][0] - PFEIL[k][0]) * q
            y = sy + (PFEIL[k][1] - sy) * p + (HERZ[k][1] - PFEIL[k][1]) * q
            if p >= 1 and f < STEIGT:                   # der Pfeil tippt nach unten
                y += (f // 6) % 2
            if f >= ZIEHT:                              # gemeinsam nach Süden
                x += 62 * ((f - ZIEHT) / 28) ** 2
            gans(bild, x, y, f, k, f < ZEIGT)
    # die kleinste
    x, y, z = 9, 13, KLEIN[0]
    if f < 34:                                          # rennt flatternd hinterher
        x = -8 + 18 * max(0, f - 8) / 26
        y -= (f // 3) % 2
        z = KLEIN[(f // 3) % 2]
    elif f < ZEIGT + 8:
        x = 10
        if f < FRAGT:                                   # hüpft und kommt nicht hoch
            y -= huepft(f, 3, 7)
            z = KLEIN[(f // 2) % 2]
    elif f < STEIGT:                                    # sieht den Pfeil und läuft darunter
        p = weich(f, ZEIGT + 12, STEIGT - 4)
        x = 10 + 22 * p
        y -= huepft(f, 1, 6)
        z = KLEIN[(f // 3) % 2]
    else:
        p = weich(f, STEIGT, HERZT)
        x, y = MX, 13
        z = KLEIN[(f // 3) % 2]
        if p > 0:
            y = 13 - round(0.4 + 0.6 * p + 0.5 * math.sin(f * 0.35))
        if f >= ZIEHT:
            x += 62 * ((f - ZIEHT) / 28) ** 2
            y -= round(6 * weich(f, ZIEHT, ZIEHT + 14))
    mal(bild, x, y, z, FARBE)


bilder = szene("kammer", [], [eff("frage", FRAGT, 30, 16, 5), eff("ausruf", ZEIGT - 2, 14, 10, 2)], ende=ENDE, hinten=hinten, extra=extra)

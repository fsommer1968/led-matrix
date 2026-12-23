"""Der Hase steckt drei Samenkörner in die Erde und gießt sie, da wachsen drei grüne Stängel, und auf jedem sitzt statt einer Blüte eine kleine Rakete. Um Mitternacht heben sie ab und blühen am Himmel als riesige bunte Blumen auf, und aus jeder fällt ein Funke, aus dem unten eine echte Blume wächst."""
import math

from szene import szene
from _beiwerk import herz
from _buehne import draussen, scheibe, weich
from _figurinen import hase
from _raffen import gerafft
from _sammelsurium import laufweg

NAME = "raketenbeet"
TITEL = "Das Raketenbeet"
MODELL = "Opus 5.6"

HIMMEL = (20, 24, 92)
ERDE, ERDE_H = (126, 74, 70), (176, 112, 92)
ROT, GELB, BLAU = (255, 70, 110), (255, 220, 70), (80, 190, 255)
BEETE = ((26, ROT), (40, GELB), (54, BLAU))
SAAT = (14, 28, 42)                                     # hier fällt jeweils ein Korn
GIESST, WAECHST, REIF, ENDE = 58, 88, 126, 254
START = (140, 150, 160)
OBEN = 14                                               # Bilder bis zum Aufblühen
FUNKE, UNTEN, BLUEHT = 200, 214, 226
WEG = ((0, 18), (10, 20), (16, 20), (24, 34), (30, 34), (38, 48), (44, 48), (56, 20), (62, 20), (76, 34), (78, 34), (90, 48), (94, 48), (108, 9))


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        for x, y in ((3, 3), (15, 1), (33, 2), (62, 1)):
            b.setze(x, y, (140, 150, 224))


def blume(b, x, y, r, farbe, mitte):
    """Große Blume aus sechs runden Blütenblättern."""
    if r < 1:
        scheibe(b, x, y, r, farbe)
        return
    for k in range(6):
        w = k * math.pi / 3 + 0.5
        scheibe(b, x + r * 0.62 * math.cos(w), y + r * 0.62 * math.sin(w), r * 0.42, farbe)
    scheibe(b, x, y, r * 0.34, mitte)


def rakete(b, x, y, farbe, feuer=0):
    """Kleine Rakete, Spitze oben, 3 breit und 4 hoch; unterste Zeile y."""
    x, y = round(x), round(y)
    b.setze(x, y - 3, (255, 255, 255))
    b.rechteck(x - 1, y - 2, 3, 2, farbe)
    b.setze(x - 1, y, farbe)
    b.setze(x + 1, y, farbe)
    if feuer:
        b.setze(x, y, (255, 240, 150))
        b.setze(x, y + 1, (255, 170, 40))
        if feuer > 1:
            b.setze(x, y + 2, (255, 110, 30))


def extra(bild, f, leer):
    # das Beet
    bild.rechteck(20, 13, 41, 1, ERDE_H)
    bild.rechteck(20, 14, 41, 2, ERDE)
    for n, (x, farbe) in enumerate(BEETE):
        # das Korn fällt, der Stängel wächst, oben sitzt die Rakete
        u = f - SAAT[n]
        if 0 <= u < 6:
            bild.setze(x, 7 + u, (255, 230, 150))
        elif u >= 6 and f < WAECHST + 4 * n:
            bild.setze(x, 13, (255, 230, 150) if u < 12 else (96, 52, 56))
        p = weich(f, WAECHST + 4 * n, REIF + 2 * n)
        if p > 0:
            hoch = round(6 * p)
            bild.rechteck(x, 13 - hoch, 1, hoch, (70, 210, 100))
            if p > 0.5:
                bild.setze(x - 1, 11, (70, 210, 100))
                bild.setze(x + 1, 10, (70, 210, 100))
            t = START[n]
            if p > 0.75 and f < t:
                wackelt = (1 if (f // 2) % 2 else 0) if f > t - 8 else 0
                rakete(bild, x + wackelt, 7, farbe, 1 if f > t - 8 else 0)
            elif t <= f < t + OBEN:                     # sie hebt ab
                q = (f - t) / OBEN
                rakete(bild, x - 7 * weich(q, 0.2, 1), 7 - 3.6 * q ** 1.4, farbe, 2)
        # am Himmel blüht sie auf und verblasst am Ende
        t = START[n] + OBEN
        if f >= t:
            r = 4.6 * weich(f, t, t + 12) * (1 - weich(f, FUNKE - 4 + 4 * n, FUNKE + 10 + 4 * n))
            if r > 0.4:
                blume(bild, x - 7, 4, r, farbe, (255, 255, 230) if farbe == GELB else GELB)
        if FUNKE + 4 * n <= f < UNTEN + 4 * n:          # der Funke fällt
            q = (f - FUNKE - 4 * n) / (UNTEN - FUNKE)
            fx, fy = round(x - 7 + 7 * q), round(4 - 2 * math.sin(math.pi * q) + 3 * q)
            for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                bild.setze(fx + dx, fy + dy, (255, 250, 200))
        if f >= UNTEN + 4 * n:                          # und unten wächst eine echte Blume
            q = weich(f, UNTEN + 4 * n, BLUEHT + 4 * n)
            blume(bild, x, 6, 0.5 + 2.2 * q, farbe, (255, 255, 230) if farbe == GELB else GELB)
    # der Hase sät, gießt und geht zur Seite
    x, laeuft, links = laufweg(f, *WEG)
    y = 13 - ((f // 3) % 2 if laeuft else 0)
    freut = f > BLUEHT + 6
    hase(bild, x, y - (round(1.2 * abs(math.sin(f * 0.3))) if f > BLUEHT else 0), f, links=links, froh=freut)
    if f >= GIESST and f < WEG[-2][0] + 2:              # die Gießkanne
        kx = round(x) + 3
        bild.rechteck(kx, 8 - (y < 13), 3, 3, (90, 230, 220))
        bild.setze(kx + 3, 8 - (y < 13), (90, 230, 220))
        for k in range(3):
            u = (f + 3 * k) % 8
            if f < WEG[-2][0] and 9 + u * 0.7 < 13:
                bild.setze(kx + 3 + k % 2, 9 + u * 0.7, (120, 200, 255))
    if f >= BLUEHT + 4:
        herz(bild, 9, 1 + (f // 12) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 255)

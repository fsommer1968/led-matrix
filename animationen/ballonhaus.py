"""Dichter Nebel liegt über dem Tal, und die Maus sieht aus ihrem Häuschen nichts vom Feuerwerk, da bindet sie einen bunten Luftballon an den Schornstein, dann noch einen und noch einen. Bis das ganze Häuschen abhebt, durch den Nebel steigt, und oben ist der Himmel klar und voller Feuerwerk."""
import math

from basis import mischen
from szene import szene
from _beiwerk import herz
from _buehne import scheibe, weich
from _form import strich
from _raffen import gerafft
from _stell import zu
from _strahlen import strahlen

NAME = "ballonhaus"
TITEL = "Ein Haus geht in die Luft"
MODELL = "Opus 5.6"

NEBEL, NEBEL_H, NACHT = (120, 128, 164), (146, 154, 190), (12, 18, 74)
WIESE = (190, 200, 230)
HX = 32                                                 # Mitte des Häuschens
SCHAUT, ERSTER, TAKT, HEBT, OBEN, FEUER, ENDE = 14, 34, 15, 116, 168, 164, 254
BALLONS = ((-1, 4, (255, 80, 100)), (-6, 5, (90, 180, 255)), (5, 5, (255, 215, 70)), (-10, 7, (130, 230, 130)), (9, 7, (255, 130, 220)))


def steigt(f):
    """So viele Zeilen ist das Haus schon gestiegen."""
    return 30 * weich(f, HEBT, OBEN)


def hinten(bild, f, leer):
    leer.rechteck(0, 0, 64, 16, NEBEL)
    hoch = steigt(f)
    grenze = -18 + hoch                                 # Oberkante des Nebels im Bild
    for x in range(64):
        g = grenze + 1.4 * math.sin(x * 0.28 + 0.6) + 0.9 * math.sin(x * 0.11)
        for y in range(16):
            if y < g - 0.5:
                bild.setze(x, y, NACHT)
            else:
                bild.setze(x, y, NEBEL_H if y < g + 1 else NEBEL)
    if grenze < 2:                                      # träge Schwaden
        for k in range(3):
            y = 3 + 4 * k + round(hoch)
            x0 = round((f * (0.12 + 0.05 * k) + 23 * k) % 90) - 20
            bild.rechteck(x0, y, 18, 1, NEBEL_H)
    boden = 14 + round(hoch)
    if boden < 16:
        bild.rechteck(0, boden, 64, 2, WIESE)
    leer.rechteck(0, 14, 64, 2, WIESE)
    if grenze > 4:
        for k, (x, y) in enumerate(((4, 2), (20, 1), (45, 3), (60, 6), (12, 7))):
            if y < grenze - 2:
                bild.setze(x, y, (255, 250, 210) if (f // 9 + k) % 4 else (160, 165, 210))
    if f < SCHAUT + 76:                                 # von dem Feuerwerk dringt nur ein matter Schimmer durch
        for t, x, c in ((6, 12, (150, 120, 160)), (40, 53, (120, 146, 186)), (72, 10, (150, 146, 150))):
            u = f - t
            if 0 <= u < 18:
                scheibe(bild, x, 4, min(3, 1 + u // 4), c)
    for n in range(8):
        strahlen(bild, f, FEUER + 11 * n, (9, 55, 14, 50, 7, 57, 13, 50)[n], (5, 5, 7, 6, 4, 5, 6, 5)[n],
                 ((255, 250, 210), ((255, 90, 120), (110, 190, 255), (255, 205, 60), (225, 120, 255), (120, 240, 140))[n % 5]), 5 if n % 2 == 0 else 4, NACHT, 28)


def blass(f, c):
    """Im Nebel sind alle Farben matter."""
    n = 1 - weich(f, OBEN - 26, OBEN - 6)
    return mischen(c, NEBEL, 0.3 * round(n * 3) / 3)


def ballon(b, x, y, c, f):
    x, y = round(x), round(y)
    c = blass(f, c)
    b.rechteck(x - 1, y - 2, 3, 5, c)
    b.rechteck(x - 2, y - 1, 5, 3, c)
    b.setze(x - 1, y - 1, (255, 255, 255))


def haus(b, x, y, f):
    """Häuschen, 11 breit und 8 hoch, mit Schornstein und Fenster; y = unterste Zeile."""
    x, y = round(x), round(y)
    b.rechteck(x - 4, y - 4, 9, 5, blass(f, (236, 120, 90)))
    for k in range(3):
        b.rechteck(x - 5 + k, y - 5 - k, 11 - 2 * k, 1, blass(f, (150, 60, 90)))
    b.rechteck(x - 2, y - 8, 2, 2, blass(f, (200, 190, 210)))
    b.rechteck(x - 2, y - 3, 5, 3, (255, 230, 140))
    # die Maus im Fenster
    b.rechteck(x - 1, y - 3, 3, 3, (196, 200, 226))
    b.setze(x - 2, y - 4, (255, 120, 160))
    b.setze(x + 2, y - 4, (255, 120, 160))
    if not zu(f, 46, 12):
        b.setze(x - 1, y - 2, (18, 12, 34))
        b.setze(x + 1, y - 2, (18, 12, 34))
    b.setze(x, y - 1, (255, 90, 130))


def extra(bild, f, leer):
    n = sum(f >= ERSTER + TAKT * k for k in range(5))
    wackel = (1 if (f // 3) % 2 else 0) if HEBT - 14 < f < HEBT + 4 else 0
    schwebt = f >= HEBT
    y = 13 - (round(0.6 + 0.6 * math.sin(f * 0.12)) if schwebt else 0)
    hy = y
    # die Ballons am Schornstein
    ax, ay = HX - 1 + wackel, hy - 8
    for k in range(n - 1, -1, -1):
        dx, by, c = BALLONS[k]
        u = f - ERSTER - TAKT * k
        p = weich(u, 0, 10)
        # jeder Ballon steigt vom Fenster herauf an seinen Platz
        x = HX + dx * p + 0.8 * math.sin(f * 0.09 + k * 1.7)
        yy = (hy - 3) + (by - 1 - hy + 3) * p
        yy = max(2, yy)
        strich(bild, [(ax, ay), (x, yy + 3)], blass(f, (235, 235, 255)))
        ballon(bild, x, yy, c, f)
    haus(bild, HX + wackel, hy, f)
    # oben angekommen freut sie sich
    if f >= FEUER + 14:
        herz(bild, 43, 8 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

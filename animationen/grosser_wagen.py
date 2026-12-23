"""Maus und Hase zeigen auf die sieben hellen Sterne am Himmel, da ziehen sich Linien von einem zum anderen, und es ist ein großer Wagen. Er rollt vom Himmel herunter bis vor ihre Füße, sie steigen ein, und der hellste Stern vorn an der Deichsel zieht sie hoch hinauf zum Feuerwerk, und zum Schluss hängt der Wagen wieder oben, nur ein bisschen schief."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import SCHATTEN, SCHNEE, draussen, huepft, weich
from _figurinen import bogen, hase, stern
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _strahlen import strahlen

NAME = "grosser_wagen"
TITEL = "Der große Wagen"
MODELL = "Opus 5.6"

NACHT = (14, 16, 72)
STERN, LINIE, RAD = (255, 232, 110), (110, 150, 255), (255, 170, 60)
# der Kasten (vier Ecken) und die Deichsel, bezogen auf die untere linke Ecke des Kastens
WAGEN = ((-1, -6), (0, 0), (14, 0), (15, -5), (20, -4), (25, -5), (30, -3))
KANTEN = ((0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6))
ZEIGT, LINIEN, FERTIG, ROLLT, DA, STEIGT, SITZT, AB, HOCH, RUNTER, STEHT, AUS, OBEN, ENDE = 14, 34, 62, 70, 96, 98, 122, 128, 142, 194, 206, 210, 236, 254


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    fliegt = weich(f, AB, HOCH) - weich(f, RUNTER, STEHT)
    if fliegt > 0:                                      # der Boden sinkt weg
        bild.rechteck(0, 14, 64, 2, NACHT)
        y = 14 + round(3 * fliegt)
        if y < 16:
            bild.rechteck(0, y, 64, 1, SCHNEE)
            bild.rechteck(0, y + 1, 64, 1, SCHATTEN)
    s = 1.2 * max(0, min(f, STEHT) - AB)
    for k in range(9):                                  # kleine Sterne ziehen vorbei
        bild.setze((7 + 23 * k - s) % 64, (2, 6, 1, 9, 4, 11, 3, 7, 1)[k], (110, 120, 200))
    farben = (((255, 90, 120), (255, 220, 120)), ((120, 230, 255), (255, 255, 255)), ((140, 255, 140), (255, 240, 130)), ((255, 150, 220), (255, 230, 250)))
    for k in range(6):                                  # und das Feuerwerk vor ihnen
        t = HOCH + 9 * k
        strahlen(bild, f, t, 57 + (k % 2), 4 + 7 * (k % 2), farben[k % 4], 4)


def punkt(b, x, y, f, k):
    b.setze(x, y, STERN)
    if (f // 6 + 2 * k) % 5 < 2:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            b.setze(x + dx, y + dy, (170, 150, 90))
        b.setze(x, y, (255, 255, 230))


def kippen(orte, winkel):
    c, s = math.cos(winkel), math.sin(winkel)
    return [(x * c - y * s, x * s + y * c) for x, y in orte]


def wagen(b, x, y, f, linien, winkel=0.0, raeder=0.0, dreh=0.0, vorn=False):
    """Sternenwagen; linien = 0 bis 6 fertige Striche; vorn = nur die vordere Bordwand (verdeckt die Füße der Fahrgäste)."""
    orte = [(x + dx, y + dy) for dx, dy in kippen(WAGEN, winkel)]
    for n, (i, j) in enumerate(KANTEN):
        if n < linien:
            p = min(1, linien - n)
            (ax, ay), (bx, by) = orte[i], orte[j]
            b.linie(round(ax), round(ay), round(ax + (bx - ax) * p), round(ay + (by - ay) * p), LINIE)
    if vorn:
        b.rechteck(round(x) + 1, round(y) - 2, 13, 2, (54, 70, 170))
    for k, (px, py) in enumerate(orte):
        punkt(b, px, py, f, k)
    if raeder > 0.5:
        for cx in (x + 2, x + 12):
            cx = round(cx)
            for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                b.setze(cx + dx, y + 1 + dy, RAD)
            b.setze(cx + round(math.cos(dreh)), y + 1 + round(math.sin(dreh)), (255, 240, 190))


def extra(bild, f, leer):
    # Ort des Wagens: oben am Himmel, unten im Schnee, mitten im Flug, wieder oben
    if f < ROLLT:
        wx, wy, w = 28, 8, 0
    elif f < AB:
        p = weich(f, ROLLT, DA)
        wx, wy, w = 28 - 14 * p, 8 + 4 * p, 0.12 * math.sin(p * math.pi)
    elif f < AUS + 6:
        hoch = weich(f, AB, HOCH) - weich(f, RUNTER, STEHT)
        wx, wy, w = 14, 12 - 1 * hoch + round(0.8 * math.sin(f * 0.16)) * (1 if hoch >= 1 else 0), 0
    else:
        p = weich(f, AUS + 6, OBEN)
        wx, wy, w = 14 + 14 * p, 12 - 5.5 * p, 0.16 * p
    linien = 6 * weich(f, LINIEN, FERTIG)
    amboden = 1 if DA - 10 <= f < AUS + 10 else 0
    dreh = f * 0.5 if ROLLT <= f < DA or AB <= f < STEHT else 0
    faehrt = SITZT <= f < AUS
    # die beiden Freunde
    def platz(n):
        """(x, y, im Wagen?) für Maus (0) und Hase (1)."""
        t = STEIGT + 12 * (1 - n)                         # erst der Hase, dann die Maus
        if f < ROLLT - 4:
            return (6, 16)[n], 13, False
        if f < t:                                       # sie machen Platz
            p = weich(f, ROLLT - 4, ROLLT + 12)
            return (6, 16)[n] + ((4, 10)[n] - (6, 16)[n]) * p, 13, False
        if f < t + 11:
            x, y = bogen((f - t) / 10, (4, 10)[n], 13, wx + (4, 10)[n], wy - 1, 2)
            return x, y, False
        if f < AUS + 4 * n:
            return wx + (4, 10)[n], wy - 1, True
        x, y = bogen((f - AUS - 4 * n) / 9, 14 + (4, 10)[n], 11, (4, 13)[n], 13, 2)
        return x, y, False
    if not faehrt:
        wagen(bild, wx, wy, f, linien, w, amboden, dreh)
    for n in (0, 1):
        x, y, drin = platz(n)
        hops = huepft(f + 4 * n, 1, 9) if f >= OBEN and f < 246 else 0
        if n == 0:
            maus(bild, x, y - hops, f)
        else:
            hase(bild, x, y - hops, f, froh=drin or f >= OBEN)
    if faehrt:
        wagen(bild, wx, wy, f, linien, 0, 1, dreh, vorn=True)
    if ZEIGT <= f < LINIEN + 6:                         # schau mal!
        bild.linie(20, 9, 22, 7, (246, 246, 255))
        ausruf(bild, 9, 2)
    # der hellste Stern vorn an der Deichsel zieht
    if AB - 8 <= f < AUS:
        sx, sy = round(wx) + 30, round(wy) - 3
        stern(bild, sx, sy)
        for k in range(3):
            if (f // 3 + k) % 3 == 0:
                bild.setze(sx - 5 - 3 * k, sy + 4 + k % 2, (255, 230, 140))
    if f >= OBEN:
        herzen(bild, f, OBEN, ((20, 6),), farbe=(255, 110, 160))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)

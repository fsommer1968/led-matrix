"""Das große Fenster ist ganz zugefroren, und die Maus wischt mit dem Fensterwischer einen Streifen frei. Da schauen zwei Augen herein, und sie macht einen Satz zurück. Sie wischt weiter unten, da kommen eine rote Nase und ein weißer Bart, und zuletzt oben eine rote Mütze, und der Weihnachtsmann lacht sie an."""
import math

from szene import szene
from _beiwerk import ausruf
from _form import oval
from _gestalten import huepft
from _krimskrams import wegpunkt
from _raffen import gerafft
from _schatulle import dunkle_maus
from _setzkasten import herzchen
from basis import Bild

NAME = "frei_gewischt"
TITEL = "Wer steht vor dem Fenster?"
MODELL = "Opus 5.6"

FROST, FROST_D, NACHT, RAHMEN = (186, 210, 250), (240, 248, 255), (14, 22, 84), (150, 84, 70)
HAUT, WEISS, BART_D, ROT, DUNKEL = (250, 206, 172), (255, 255, 255), (200, 210, 244), (226, 34, 48), (24, 16, 44)
CX = 42
WISCH1, HUCH, WISCH2, WISCH3, FREI, ENDE = 26, 64, 92, 134, 184, 256
# Wischwege: Bild, x, y
WEGE = (((WISCH1, 26, 6), (WISCH1 + 18, 58, 6), (WISCH1 + 34, 26, 6)),
        ((WISCH2, 26, 11), (WISCH2 + 18, 58, 11), (WISCH2 + 34, 26, 11)),
        ((WISCH3, 26, 2), (WISCH3 + 18, 58, 2), (WISCH3 + 34, 26, 2)))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, FROST)
        b.rechteck(0, 14, 64, 2, RAHMEN)
        b.rechteck(0, 14, 64, 1, (214, 140, 100))       # das Fensterbrett
        b.rechteck(0, 0, 2, 14, RAHMEN)
        b.rechteck(62, 0, 2, 14, RAHMEN)
        for x, y in ((5, 3), (17, 4), (19, 9), (29, 4), (37, 12), (44, 3), (52, 10), (60, 5), (14, 12), (57, 5)):
            for dx, dy in ((0, 0), (1, 1), (-1, 1), (1, -1), (-1, -1)):
                b.setze(x + dx, y + dy, FROST_D)


def santa(b, f, lacht):
    """Großes Gesicht des Weihnachtsmanns draußen in der Nacht."""
    b.rechteck(0, 0, 64, 16, NACHT)
    for x, y in ((24, 3), (61, 2), (21, 12), (62, 11)):
        b.setze(x, y, (200, 210, 250))
    oval(b, CX, 8, 13, 7, HAUT)
    oval(b, CX, 13, 15, 4, WEISS)
    b.rechteck(CX - 15, 9, 3, 5, WEISS)
    b.rechteck(CX + 13, 9, 3, 5, WEISS)
    for r, h in enumerate((8, 10, 12, 13)):
        b.rechteck(CX - h, r - 1, 2 * h + 1, 1, ROT)
    b.rechteck(CX - 14, 3, 29, 2, WEISS)
    for s in (-1, 1):
        e = CX + s * 6 - 1
        if lacht and (f // 9) % 2 or f % 46 in (3, 4, 5):
            b.rechteck(e - 1, 7, 4, 1, DUNKEL)
        else:
            b.rechteck(e, 6, 3, 3, DUNKEL)
            b.setze(e, 6, WEISS)
        b.rechteck(CX + s * 9 - 1, 9, 3, 1, (255, 150, 140))
    oval(b, CX, 9, 2, 1.4, (255, 84, 80))
    b.rechteck(CX - 7, 11, 15, 1, WEISS)
    b.rechteck(CX - 9, 12, 5, 1, BART_D)
    b.rechteck(CX + 5, 12, 5, 1, BART_D)
    if lacht:
        b.rechteck(CX - 3, 12, 7, 2, (170, 24, 60))
        b.rechteck(CX - 2, 13, 5, 1, (255, 130, 150))
    else:
        b.rechteck(CX - 2, 12, 5, 1, (170, 24, 60))


def ort(weg, t):
    for (t0, x0, y0), (t1, x1, y1) in zip(weg, weg[1:]):
        if t0 <= t <= t1:
            p = (t - t0) / (t1 - t0)
            return x0 + (x1 - x0) * p, y0 + (y1 - y0) * p
    return None


def extra(bild, f, leer):
    draussen = Bild()
    lacht = f >= FREI
    santa(draussen, f, lacht)
    # was schon frei gerieben ist
    frei = set()
    for weg in WEGE:
        for t in range(weg[0][0], min(f, weg[-1][0]) + 1):
            x, y = ort(weg, t)
            for dy in range(-2, 4):
                for dx in range(-4, 5):
                    if abs(dx) < 4 or dy in (0, 1):
                        frei.add((round(x) + dx, round(y) + dy))
    if f >= WISCH3 + 34:                                # der Rest taut von selbst
        r = (f - WISCH3 - 34) * 1.6
        frei |= {(x, y) for y in range(16) for x in range(22, 64) if math.hypot((x - CX) * 0.7, y - 7) < r}
    for x, y in frei:
        if 2 <= x < 62 and 0 <= y < 14:
            bild.px[y][x] = draussen.px[y][x]
    # die kleine Maus läuft auf dem Fensterbrett und schiebt den Wischer an seinem Stiel vor sich her
    huch = HUCH <= f < WISCH2 - 8
    weg = next(((ort(w, f), w) for w in WEGE if w[0][0] <= f <= w[-1][0]), None)
    if weg:
        (hx, hy), w = weg
        mx, links = hx, f > w[1][0]
        bild.rechteck(round(hx), round(hy) + 1, 1, 11 - round(hy), (170, 100, 60))
        bild.rechteck(round(hx) - 3, round(hy), 7, 1, (255, 214, 60))
        bild.rechteck(round(hx) - 3, round(hy) + 1, 7, 1, (40, 70, 180))
    else:
        mx = wegpunkt(f, ((0, -5), (16, 11), (WISCH1 - 8, 11), (WISCH1, 26), (HUCH - 4, 26), (HUCH + 6, 9), (WISCH2 - 10, 9), (WISCH2, 26), (WISCH2 + 34, 26), (WISCH3, 26), (WISCH3 + 34, 26), (WISCH3 + 48, 10)))
        links = False
        if not huch and WISCH1 - 8 <= f < WISCH3 + 40:  # der Wischer steht neben ihr
            bild.rechteck(round(mx) + 4, 6, 1, 8, (170, 100, 60))
            bild.rechteck(round(mx) + 1, 4, 7, 1, (255, 214, 60))
            bild.rechteck(round(mx) + 1, 5, 7, 1, (40, 70, 180))
    hop = 4 if HUCH <= f < HUCH + 5 else huepft(f, 2, 9) if lacht else 0
    dunkle_maus(bild, mx + ((f // 2) % 2 if huch and f > HUCH + 6 else 0), 13 - hop, f, links=links, schal=(230, 50, 90))
    if huch and f >= HUCH + 6:
        ausruf(bild, 9, 2, (226, 40, 60))
    if lacht and f > FREI + 6:
        herzchen(bild, 10, 1 + (f // 10) % 2, (240, 30, 90))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 204)

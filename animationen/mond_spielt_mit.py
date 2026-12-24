"""Maus und Kater spielen vier in einer Reihe, sie mit gelben Scheiben und er mit roten. Drei gelbe liegen schon nebeneinander, doch die Maus hat keine mehr. Da hüpft der runde gelbe Mond vom Himmel und fällt genau in die Lücke, und die ganze Reihe leuchtet auf, und er lacht."""
from szene import szene
from _beiwerk import frage
from _buehne import scheibe
from _figurinen import bogen
from _gestalten import huepft, maus
from _raffen import gerafft
from _setzkasten import herzchen, nacht
from _truhe import katersitzt

NAME = "mond_spielt_mit"
TITEL = "Der Mond ist der Vierte"
MODELL = "Opus 5.6"

BRETT, BRETT_H = (36, 84, 230), (90, 140, 255)
GELB, ROT, MOND, K = (255, 206, 30), (244, 44, 66), (255, 240, 180), (60, 40, 90)
X0, OBEN, UNTEN = 17, 4, 10                             # linker Rand des Bretts, Mitte der beiden Reihen
MX, KX = 7, 57
# (Bild, Spalte 0 bis 4, Reihe, Farbe): wann welche Scheibe hineinfällt
ZUEGE = ((-30, 0, 1, GELB), (-30, 4, 1, ROT), (26, 1, 1, GELB), (54, 0, 0, ROT), (82, 2, 1, GELB), (110, 4, 0, ROT))
LEER, GUCKT, SPRINGT, FAELLT, DRIN, ENDE = 126, 150, 164, 184, 194, 262


def ort(spalte):
    return X0 + 3 + 6 * spalte


def hinten(bild, f, leer):
    nacht(bild, leer, ())


def runde(b, x, y, c):
    x, y = round(x), round(y)
    b.rechteck(x - 1, y - 2, 3, 5, c)
    b.rechteck(x - 2, y - 1, 5, 3, c)


def mondchen(b, x, y, f, lacht=False, blick=0):
    """Der Mond, genau so groß wie eine Scheibe."""
    runde(b, x, y, MOND)
    x, y = round(x), round(y)
    if lacht and (f // 9) % 2 or f % 50 in (7, 8, 9):
        b.setze(x - 1, y, (190, 150, 90))
        b.setze(x + 1, y, (190, 150, 90))
    else:
        b.setze(x - 1 + blick, y - 1, K)
        b.setze(x + 1 + blick, y - 1, K)
    b.rechteck(x - 1, y + 1, 3, 1, (230, 60, 100) if lacht else (200, 150, 90))


def himmelsmond(b, x, y, f):
    """Der Mond am Himmel, 7 breit, mit freundlichem Gesicht."""
    x, y = round(x), round(y)
    scheibe(b, x, y, 3.2, MOND)
    lid = f % 50 in (7, 8, 9)
    for s in (-1, 1):
        b.rechteck(x + 2 * s, y - 1 + lid, 1, 2 - lid, K)
    b.rechteck(x - 1, y + 2, 3, 1, (220, 90, 90))
    b.setze(x + 1, y - 2, (226, 196, 120))


def extra(bild, f, leer):
    gewonnen = f >= DRIN + 6
    # die Scheiben fallen hinter dem Brett herunter
    for t, s, r, c in ZUEGE:
        if f < t:
            continue
        ziel = UNTEN if r else OBEN
        y = min(ziel, -3 + 0.16 * (f - t) ** 2)
        if gewonnen and c == GELB and (f // 5) % 3 == 0:
            c = (255, 250, 200)
        runde(bild, ort(s), y, c)
    if f >= FAELLT:
        y = min(UNTEN, -3 + 0.16 * (f - FAELLT) ** 2)
        mondchen(bild, ort(3), y, f, lacht=gewonnen)
    # das Brett mit seinen runden Löchern
    loecher = set()
    for s in range(5):
        for m in (OBEN, UNTEN):
            for dy in range(-2, 3):
                for dx in range(-2, 3):
                    if abs(dx) + abs(dy) < 4:
                        loecher.add((ort(s) + dx, m + dy))
    for y in range(1, 14):
        for x in range(X0, X0 + 31):
            if (x, y) not in loecher:
                bild.setze(x, y, BRETT_H if y == 1 or x == X0 else BRETT)
    for t, s, r, c in ZUEGE:                            # die nächste Scheibe fliegt vor dem Brett nach oben
        p = (f - t + 9) / 9
        if t > 0 and 0 <= p < 1:
            runde(bild, *bogen(p, 14 if c == GELB else 50, 10, ort(s), -4, 2), c)
    # der Mond am Himmel, dann springt er nach oben hinaus
    if f < SPRINGT:
        my = 3 + (1 if GUCKT <= f and (f // 4) % 2 else 0)
        himmelsmond(bild, 8, my + 1, f)
    elif f < FAELLT:
        u = f - SPRINGT
        himmelsmond(bild, 8 + 1.2 * u, 4 + (2 - u) * 0.9 if u > 2 else 5, f)
    # Maus und Kater
    hat = [t for t, s, r, c in ZUEGE if c == GELB and t > 0]
    hop = 0
    for t in hat:
        if t - 8 <= f < t:
            hop = 1
    if gewonnen:
        hop = huepft(f, 2, 9)
    maus(bild, MX, 13 - hop, f, schal=(255, 90, 150))
    katersitzt(bild, KX, 13, f, augen="weit" if DRIN <= f < DRIN + 26 else "links", maul="auf" if DRIN <= f < DRIN + 26 else "zu", nickt=1 if any(t - 6 <= f < t for t, s, r, c in ZUEGE if c == ROT) else 0)
    if LEER <= f < GUCKT + 4:
        frage(bild, 13, 8)
    if gewonnen:                                        # Funken um die Viererreihe
        for k in range(4):
            if (f // 4 + k) % 3 == 0:
                bild.setze(ort(k) + 3, 13 - (k % 2) * 6, (255, 255, 255))
        herzchen(bild, 7, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)

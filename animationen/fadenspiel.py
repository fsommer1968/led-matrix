"""Maus und Kater halten einen roten Wollfaden zwischen den Pfoten, und bei jedem Zug entsteht daraus ein neues Bild, erst ein leuchtender Stern, dann ein Christbaum mit bunten Lichtern, dann ein Haus, in dem das Licht angeht. Da zieht der Kater einmal zu fest, und nun sitzt er selbst eingewickelt da, und die Maus bindet ihm eine Schleife."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import huepft, weich
from _fundus import faden
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _stell import zimmer
from _truhe import LAMPEN, kater, katersitzt

NAME = "fadenspiel"
TITEL = "Das Fadenspiel"
MODELL = "Opus 5.6"

WAND = (30, 48, 128)
WOLLE = (255, 70, 90)
STERN, BAUM, HAUS, ZERRT, KNOTEN, GEHT, SCHLEIFE, ENDE = 34, 82, 130, 178, 192, 202, 224, 254
CX = 29                                                 # Mitte des Fadenbilds
FERTIG = 16                                             # so lange dauert ein Zug


def _stern():
    z = []
    for k in range(10):
        r = 7.4 if k % 2 == 0 else 3
        w = -math.pi / 2 + k * math.pi / 5
        z.append((CX + r * 1.1 * math.cos(w), 7.0 + r * math.sin(w)))
    return z


FORMEN = [
    [(CX, 5), (CX + 6, 5), (CX + 11, 9), (CX + 6, 12), (CX, 8), (CX - 6, 12), (CX - 11, 9), (CX - 6, 5)],
    _stern(),
    [(CX, 1), (CX + 4, 5), (CX + 2, 5), (CX + 7, 9), (CX + 4, 9), (CX + 9, 13), (CX, 13), (CX - 9, 13), (CX - 4, 9), (CX - 7, 9), (CX - 2, 5), (CX - 4, 5)],
    [(CX, 1), (CX + 10, 6), (CX + 8, 6), (CX + 8, 13), (CX, 13), (CX - 8, 13), (CX - 8, 6), (CX - 10, 6)],
    [(CX + 26, 6), (CX + 29, 8), (CX + 29, 11), (CX + 26, 13), (CX + 24, 13), (CX + 21, 11), (CX + 21, 8), (CX + 24, 6)],
]
N = 60


def _gleich(punkte):
    """Der geschlossene Linienzug als N gleich weit entfernte Punkte."""
    p = punkte + punkte[:1]
    lang = [math.dist(a, b) for a, b in zip(p, p[1:])]
    s, z = sum(lang), []
    for k in range(N):
        d, i = s * k / N, 0
        while d > lang[i]:
            d -= lang[i]
            i += 1
        q = d / lang[i]
        z.append((p[i][0] + (p[i + 1][0] - p[i][0]) * q, p[i][1] + (p[i + 1][1] - p[i][1]) * q))
    return z


BAHN = [_gleich(p) for p in FORMEN]


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (196, 124, 80), (130, 78, 60))


def innen(b, ecken, farbe):
    """Füllt den Linienzug."""
    for y in range(0, 14):
        for x in range(CX - 12, CX + 13):
            drin = False
            for (x0, y0), (x1, y1) in zip(ecken, ecken[1:] + ecken[:1]):
                if (y0 > y) != (y1 > y) and x < (x1 - x0) * (y - y0) / (y1 - y0) + x0:
                    drin = not drin
            if drin:
                b.setze(x, y, farbe)


def extra(bild, f, leer):
    zeiten = (STERN, BAUM, HAUS, ZERRT)
    n = sum(f >= t for t in zeiten)                     # Form, auf die der Faden gerade zugeht
    t = zeiten[n - 1] if n else -99
    dauer = FERTIG if n < 4 else KNOTEN - ZERRT
    p = weich(f, t, t + dauer) if n else 1
    zieht = math.sin(math.pi * p) if n else 0           # beide ziehen kurz auseinander
    leuchtet = p == 1
    if f < KNOTEN:
        if leuchtet and n == 1:
            innen(bild, FORMEN[1], (255, 220, 70) if (f // 7) % 2 else (255, 190, 40))
            for k in range(6):
                if (f // 4 + k) % 3 == 0:
                    w = k * math.pi / 3
                    bild.setze(CX + 11 * math.cos(w), 7 + 7 * math.sin(w), (255, 250, 200))
        elif leuchtet and n == 2:
            innen(bild, FORMEN[2], (0, 130, 56))
            for k, (dx, y) in enumerate(((0, 4), (-2, 7), (2, 8), (-5, 11), (0, 11), (5, 11))):
                bild.setze(CX + dx, y, LAMPEN[(k + f // 9) % 5])
            bild.rechteck(CX - 1, 0, 3, 1, (255, 225, 90))
        elif leuchtet and n == 3:
            innen(bild, FORMEN[3], (120, 60, 110))
            an = f > HAUS + FERTIG + 6
            bild.rechteck(CX - 5, 7, 4, 3, (255, 225, 90) if an else (50, 40, 90))
            bild.rechteck(CX + 2, 8, 4, 5, (255, 170, 60) if an else (50, 40, 90))
            if an:                                      # der Schornstein raucht
                bild.rechteck(CX + 5, 1, 2, 2, WOLLE)
                for k in range(3):
                    u = (f + 8 * k) % 24
                    if u < 14:
                        bild.rechteck(round(CX + 7 + u * 0.4), max(0, 1 - u // 7), 2, 1, (210, 220, 250))
        a, b = BAHN[max(0, n - 1)], BAHN[n]
        punkte = [(x0 + (x1 - x0) * p, y0 + (y1 - y0) * p) for (x0, y0), (x1, y1) in zip(a, b)]
        for (x0, y0), (x1, y1) in zip(punkte, punkte[1:] + punkte[:1]):
            faden(bild, x0, y0, x1, y1, WOLLE)
        # die Enden zu den Pfoten
        li, re = min(punkte), max(punkte)
        mx, kx = 8 - 2 * zieht, 53 + 2 * zieht
        if n < 4:
            faden(bild, mx + 3, 9, *li, WOLLE)
            faden(bild, kx - 6, 9, *re, WOLLE)
        maus(bild, mx, 13, f)
        bild.rechteck(round(mx) + 2, 9, 2, 1, (255, 150, 180))
        if n < 4:
            kater(bild, kx, 13, f, links=True, maul="auf" if leuchtet and n and f < t + FERTIG + 12 else "zu")
            bild.rechteck(round(kx) - 6, 9, 2, 1, (255, 245, 230))
        else:
            kater(bild, kx + 1, 13, f, links=True, augen="weit")
            ausruf(bild, 44, 0)
        return
    # der Kater sitzt eingewickelt da
    kx = 55
    froh = f >= SCHLEIFE
    katersitzt(bild, kx, 13, f, augen="weit" if f < GEHT + 8 else "auf", maul="zunge" if froh else "zu")
    for k, y in enumerate((9, 11, 13, 5)):
        for dx in range(-4, 5):
            bild.setze(kx + dx, y - (1 if (dx + k) % 4 < 2 and y != 5 else 0), WOLLE)
    if froh:                                            # die Schleife auf dem Kopf
        for dx, dy in ((-3, 0), (-2, 1), (-3, 1), (3, 0), (2, 1), (3, 1), (-2, 0), (2, 0), (0, 1), (-1, 1), (1, 1)):
            bild.setze(kx + dx, 1 + dy, (255, 220, 70))
    x = 8 + 38 * weich(f, GEHT, SCHLEIFE - 6)
    maus(bild, x, 13 - (huepft(f, 2, 8) if f >= SCHLEIFE - 6 else 0), f)
    if froh:
        herzen(bild, f, SCHLEIFE + 4, ((38, 6), (27, 6)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

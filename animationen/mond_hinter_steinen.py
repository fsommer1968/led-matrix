"""Der Himmel ist hinter einer Mauer aus bunten Steinen versteckt, und die Maus wirft den Ball dagegen. Bei jedem Treffer verschwinden Steine, und dahinter blinzelt erst ein Auge und dann noch eines. Als alle Steine weg sind, strahlt der Mond, und er wirft ihr den Ball zurück."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _buehne import scheibe
from _figurinen import bogen
from _gestalten import huepft, maus
from _raffen import gerafft
from _setzkasten import herzchen, nacht
from _stell import zu

NAME = "mond_hinter_steinen"
TITEL = "Hinter der Mauer wohnt der Mond"
MODELL = "Opus 5.6"

FARBEN = ((244, 60, 80), (255, 150, 40), (255, 214, 60), (60, 200, 100), (70, 140, 255))
MX, WX = 9, 37                                          # die Maus und der linke Rand der Mauer
OX, OY, R = 52, 6, 6.3                                  # der Mond dahinter
# (Reihe des Treffers, (Spalte, Reihe) der Steine, die dabei verschwinden)
TREFFER = ((3, ((0, 3), (0, 4))), (1, ((0, 1), (0, 0))), (2, ((0, 2),)), (4, ((1, 4), (2, 4))), (1, ((1, 1), (1, 0))), (3, ((1, 3), (2, 3))), (1, ((2, 1), (2, 0))), (2, ((1, 2), (2, 2))))
START, TAKT, HIN = 24, 19, 9
ALLE = START + TAKT * len(TREFFER)
WIRFT, FAENGT, ENDE = ALLE + 22, ALLE + 36, ALLE + 88


def hinten(bild, f, leer):
    nacht(bild, leer, ((20, 2), (31, 5)))


def mondgesicht(b, f, lacht, schaut):
    scheibe(b, OX, OY, R, (255, 238, 176))
    for dx, dy in ((4, -3), (-4, 4), (3, 5)):
        b.setze(OX + dx, OY + dy, (226, 196, 120))
    k = (60, 40, 90)
    lid = zu(f, 46, 6) or lacht and (f // 10) % 3 == 2
    for s in (-1, 1):
        ex = OX + s * 3 - (1 if schaut else 0)
        if lid:
            b.rechteck(ex - 1, OY - 2, 3, 1, k)
        else:
            b.rechteck(ex, OY - 3, 2, 3, k)
    x = OX - (1 if schaut else 0)
    if lacht:
        b.rechteck(x - 2, OY + 2, 6, 1, (170, 30, 70))
        b.rechteck(x - 1, OY + 3, 4, 1, (255, 110, 140))
    else:
        b.rechteck(x - 1, OY + 2, 4, 1, k)


def ball(b, x, y):
    x, y = round(x), max(1, round(y))
    b.rechteck(x - 1, y - 1, 2, 4, (255, 90, 160))
    b.rechteck(x - 2, y, 4, 2, (255, 90, 160))
    b.setze(x - 1, y, (255, 230, 240))


def extra(bild, f, leer):
    fertig = f >= ALLE
    mondgesicht(bild, f, f >= ALLE + 6, True)
    # die Mauer: drei Spalten, fünf Reihen
    weg = {}
    for n, (_, steine) in enumerate(TREFFER):
        for st in steine:
            weg[st] = START + TAKT * n + HIN
    for (s, r), t in weg.items():
        x, y, h = WX + 9 * s, 3 * r, 3 if r < 4 else 2
        c = FARBEN[(s + r) % 5]
        if f < t:
            bild.rechteck(x, y, 9, h, tuple(v * 3 // 5 for v in c))
            bild.rechteck(x, y, 8, h - 1, c)
        elif f < t + 9:                                 # er zerspringt in kleine Stücke
            u = f - t
            for k in range(6):
                w = k * math.pi / 3 + 0.4
                bild.setze(x + 4 + (1 + u * 0.8) * math.cos(w), y + 1 + (1 + u * 0.5) * math.sin(w) + u * u * 0.04, c)
    # der Ball fliegt zur Mauer und springt zurück
    wirft = False
    if f < START:
        ball(bild, MX + 6, 11)
    for n, (reihe, steine) in enumerate(TREFFER):
        t = START + TAKT * n
        tx = min(43, WX + 9 * min(s for s, r in steine) - 2)     # nie bis vor das Gesicht
        ty = 3 * reihe + 1
        if t <= f < t + HIN:
            ball(bild, *bogen((f - t) / HIN, MX + 6, 9, tx, ty, 0.8))
            wirft = wirft or f < t + 5
        elif t + HIN <= f < t + TAKT:
            ball(bild, *bogen((f - t - HIN) / (TAKT - HIN), tx, ty, MX + 6, 9, 1.2))
    if ALLE <= f < WIRFT:                               # ein letzter Wurf, und der Mond fängt ihn
        u = min(1, (f - ALLE) / 12)
        ball(bild, *bogen(u, MX + 6, 9, OX - 9, 9, 1))
    elif WIRFT <= f:                                    # er wirft ihn zurück
        u = (f - WIRFT) / (FAENGT - WIRFT)
        hop = huepft(f, 2, 9) if f >= FAENGT + 4 else 0
        if u < 1:
            ball(bild, *bogen(u, OX - 9, 9, MX + 6, 9, 1.8))
        else:
            ball(bild, MX + 6, 10 - hop)
    froh = f >= FAENGT + 4
    maus(bild, MX, 13 - (2 if wirft else huepft(f, 2, 9) if froh else 0), f, schal=(90, 210, 255))
    if START + TAKT * 5 + HIN + 2 <= f < START + TAKT * 6 + 4:
        frage(bild, MX, 1)
    if ALLE + 2 <= f < ALLE + 18:
        ausruf(bild, MX, 1)
    if froh:
        herzchen(bild, 26, 3 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

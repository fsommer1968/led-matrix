"""Zwei Kinder stehen in der Silvesternacht nebeneinander und schwenken ihre Wunderkerzen. Jedes malt eine Hälfte, und zusammen leuchtet ein großes Herz in der Luft."""
from szene import P, R, L, eff, fig, szene
from _winterbild import winterhimmel
import math

NAME = "wunderkerzen_herz"
TITEL = "Das Wunderkerzen-Herz"
MODELL = "Opus 5.5"

MALEN, FERTIG = 30, 150
GOLD, HELL = (255, 200, 80), (255, 255, 230)


def herzpunkt(p):
    t = p * math.pi                                     # p in 0..1 = eine Hälfte
    x = 16 * math.sin(t) ** 3
    y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
    return x * 0.42, -y * 0.33 + 5


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def extra(bild, f, leer):
    p = min(1, max(0, (f - MALEN) / (FERTIG - MALEN)))
    for seite in (-1, 1):
        n = int(p * 40)
        for k in range(n + 1):
            x, y = herzpunkt(k / 40)
            frisch = n - k < 4
            if f >= FERTIG and (k + f // 3) % 7 == 0:
                farbe = HELL
            else:
                farbe = HELL if frisch else GOLD
            bild.setze(32 + round(seite * x), round(y), farbe)
        if f < FERTIG and n:
            x, y = herzpunkt(n / 40)
            for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                if (f + d[0]) % 3:
                    bild.setze(32 + round(seite * x) + d[0], round(y) + d[1], HELL)


bilder = szene("kammer", [
    fig("kind_rot", P(0, 14, haltung="jubelt", **R), P(240, 14, haltung="jubelt", **R)),
    fig("kind_pink", P(0, 50, haltung="jubelt", **L), P(240, 50, haltung="jubelt", **L))],
    [eff("herz", FERTIG + 20, 40, 14, 0), eff("herz", FERTIG + 40, 40, 50, 0)], ende=240, hinten=hinten, extra=extra)

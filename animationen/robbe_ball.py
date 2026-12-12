"""Ein Pinguin wirft der Robbe einen Schneeball zu, und sie fängt ihn mit der Nase. Sie lässt ihn hüpfen, immer höher – und fängt ihn jedes Mal wieder."""
import math
from basis import WEISS
from szene import L, P, R, eff, fig, szene

NAME = "robbe_ball"
TITEL = "Die Ballkünstlerin"
MODELL = "Opus 5.5"

WURF, AN = 40, 58
SPRUENGE = ((90, 4), (120, 6), (150, 9), (180, 14))
NASE = (31, 6)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, (90, 150, 215))
        b.rechteck(0, 13, 64, 3, (225, 235, 250))
        b.rechteck(0, 13, 64, 1, WEISS)


def extra(bild, f, leer):
    if f < WURF:
        return
    if f < AN:                                          # Flug vom Pinguin zur Nase
        p = (f - WURF) / (AN - WURF)
        x, y = 50 + (NASE[0] - 50) * p, 6 + (NASE[1] - 6) * p - 10 * p * (1 - p)
    else:
        x, y = NASE[0] + math.sin(f / 7) * 0.6, NASE[1]
        for t, h in SPRUENGE:
            u = f - t
            dauer = 6 + h * 1.6
            if 0 <= u < dauer:
                q = u / dauer
                y = NASE[1] - 4 * h * q * (1 - q)
    x, y = round(x), round(y)
    bild.rechteck(x - 1, y - 2, 3, 3, (230, 235, 255))
    bild.setze(x, y - 2, WEISS)


bilder = szene("kammer", [
    fig("robbe", P(0, 27, **R), P(240, 27, **R)),
    fig("pinguin_blau", P(0, 70, **L), P(WURF - 20, 52, **L), P(WURF - 8, 52, haltung="ausholen", **L), P(WURF + 4, 52, **L), P(SPRUENGE[-1][0] + 26, 52, haltung="jubelt", bewegung="huepfen", **L), P(240, 52, haltung="jubelt", **L)),
    fig("pinguin", P(0, 76, **L), P(WURF, 60, **L), P(SPRUENGE[2][0], 60, haltung="jubelt", **L), P(SPRUENGE[2][0] + 20, 60, **L), P(SPRUENGE[-1][0] + 26, 60, haltung="jubelt", bewegung="huepfen", **L), P(240, 60, haltung="jubelt", **L))],
    [eff("ausruf", WURF + 2, 14, 27, 0), eff("frage", SPRUENGE[-1][0] + 4, 16, 52, 0), eff("herz", 214, 30, 30, 1), eff("stern", AN, 14, 34, 3)],
    ende=240, hinten=hinten, extra=extra)

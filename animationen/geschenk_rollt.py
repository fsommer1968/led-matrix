"""Ein kugelrundes Geschenk fällt vom Schlitten und rollt den Hang hinunter, immer schneller. Der Wichtel rennt hinterher, bis eine Tanne es auffängt."""
import math

from basis import WEISS
from szene import P, R, eff, fig, szene, zwischen

NAME = "geschenk_rollt"
TITEL = "Das rollende Geschenk"
MODELL = "Opus 5.5"

LOS, STOPP = 30, 130


def hang(x):
    return 5 + round(7 * min(max(x, 0), 54) / 54)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, (4, 6, 30))
        for sx, sy in ((30, 1), (44, 0), (60, 2), (12, 0)):
            b.setze(sx, sy, (150, 150, 190))
        for x in range(64):
            y = hang(x)
            b.rechteck(x, y, 1, 16 - y, (120, 130, 175))
            b.setze(x, y, (215, 225, 250))


def gx(f):
    p = zwischen(f, LOS, STOPP, 0, 1)
    return round(6 + 48 * p * p)


def extra(bild, f, leer):
    x = gx(f)
    y = hang(x) - 3
    bild.kreis(x, y, 2, (220, 20, 40))
    w = (x - 6) / 2.5                                   # das Band dreht sich mit
    for r in (-2, -1, 0, 1, 2):
        bild.setze(x + round(r * math.cos(w)), y + round(r * math.sin(w)), (255, 200, 0))
    if f < LOS:
        bild.setze(x, y - 3, (255, 200, 0))


bilder = szene("kammer", [
    fig("tanne", P(0, 59, y=12), P(STOPP, 59, y=12), P(STOPP + 2, 59, y=12, bewegung="wackeln"), P(STOPP + 12, 59, y=12), P(240, 59, y=12)),
    fig("wichtel", P(0, -6, y=6, **R), P(LOS + 10, 2, y=5, **R), *[P(t, gx(t - 14), y=hang(gx(t - 14)), **R) for t in range(LOS + 20, STOPP + 30, 10)], P(STOPP + 34, 49, y=hang(49), haltung="jubelt"), P(240, 49, y=hang(49), haltung="jubelt"))],
    [eff("ausruf", LOS, 14, 6, 0), eff("stern", STOPP, 24, 56, 6), eff("herz", STOPP + 40, 30, 49, 0)],
    ende=240, hinten=hinten, extra=extra)

"""Curling auf dem See: Der Stein gleitet übers Eis, zwei Kinder wischen wie verrückt davor her. Er bleibt genau in der Mitte des Hauses liegen."""
from basis import WEISS
from szene import P, R, eff, fig, szene, zwischen

NAME = "curling"
TITEL = "Curling"
MODELL = "Opus 5.5"

WURF, HALT = 24, 130
ZIEL = 52


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 11, (4, 6, 30))
        for sx, sy in ((8, 2), (22, 5), (35, 1), (47, 3), (59, 6)):
            b.setze(sx, sy, (150, 150, 190))
        b.rechteck(0, 11, 64, 1, (200, 230, 255))
        b.rechteck(0, 12, 64, 4, (110, 160, 220))
        for r, farbe in ((10, (40, 90, 230)), (7, WEISS), (4, (220, 30, 40)), (1, WEISS)):
            for x in range(ZIEL - r, ZIEL + r + 1):     # das Haus, flach auf dem Eis
                b.setze(x, 13, farbe)
                if abs(x - ZIEL) < r - 1:
                    b.setze(x, 12, farbe)
                    b.setze(x, 14, farbe)


def sx(f):
    p = zwischen(f, WURF, HALT, 0, 1)
    return round(6 + (ZIEL - 2 - 6) * (1 - (1 - p) ** 2))


def extra(bild, f, leer):
    x = sx(f)
    bild.rechteck(x, 11, 5, 2, (130, 130, 145))         # der Stein
    bild.rechteck(x + 1, 10, 3, 1, (220, 30, 40))
    bild.setze(x + 2, 9, (220, 30, 40))
    if WURF + 10 <= f < HALT - 6:                       # die Besen wischen
        for k, d in enumerate((8, 15)):
            bx = x + d + ((f // 2 + k) % 2) * 2
            bild.linie(bx - 2, 8, bx, 12, (200, 160, 90))
            bild.rechteck(bx, 12, 2, 1, (60, 60, 200))


def wischer(name, d, k):
    bahn = [P(t, sx(t) + d + 1, y=12, **R) for t in range(WURF + 10, HALT - 5, 6)]
    return fig(name, P(0, d - 10, y=12, **R), P(WURF + 4, sx(WURF + 10) + d + 1, y=12, **R), *bahn, P(HALT, sx(HALT) + d - 4 + 6 * k, y=12, haltung="jubelt"), P(240, sx(HALT) + d - 4 + 6 * k, y=12, haltung="jubelt"))


bilder = szene("kammer", [
    fig("kind_rot", P(0, -6, y=12, **R), P(WURF - 4, 4, y=12, **R), P(WURF + 4, 4, y=12, **R), P(HALT, 4, y=12, **R), P(HALT + 4, 4, y=12, haltung="jubelt"), P(240, 4, y=12, haltung="jubelt")),
    wischer("laeufer", 8, 0), wischer("laeuferin", 15, 1)],
    [eff("frage", HALT - 30, 24, 54, 0), eff("stern", HALT + 2, 24, 54, 6), eff("konfetti", HALT + 4, 40, 40, 0), eff("herz", HALT + 30, 30, 4, 0)],
    ende=240, hinten=hinten, extra=extra)

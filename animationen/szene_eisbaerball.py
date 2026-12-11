"""Zwei Pinguine werfen sich über einen schlafenden Eisbären hinweg einen Ball zu. Er trifft den Bären, der wacht auf – und spielt mit."""
from basis import GELB, ROT
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "szene_eisbaerball"
TITEL = "Vorsicht, schlafender Eisbär!"
MODELL = "Opus 5.5"


# Ball: (Zeit, x, y, Bogen bis zum nächsten Punkt); zwischen den Punkten fliegt er
BALL = [(0, 16, 6, 0), (10, 16, 6, 8), (28, 48, 6, 0), (34, 48, 6, 8), (52, 16, 6, 0), (58, 16, 6, 8), (76, 48, 6, 0),
        (82, 48, 6, 3), (94, 38, 6, 0), (104, 38, 6, 1), (112, 43, 12, 0), (148, 43, 12, 9), (168, 16, 6, 0), (174, 16, 6, 8),
        (190, 48, 6, 0), (194, 48, 6, 4), (206, 38, 4, 0), (208, 38, 4, 5), (224, 16, 6, 0), (254, 16, 6, 0)]


def extra(bild, f, leer):
    i = max(k for k, b in enumerate(BALL) if b[0] <= f)
    a, b = BALL[i], BALL[min(i + 1, len(BALL) - 1)]
    p = (f - a[0]) / (b[0] - a[0]) if b[0] > a[0] else 0
    bx = round(a[1] + (b[1] - a[1]) * p)
    by = max(1, round(a[2] + (b[2] - a[2]) * p - a[3] * 4 * p * (1 - p)))
    bild.rechteck(bx - 1, by - 1, 3, 3, ROT)
    bild.rechteck(bx, by - 1, 1, 3, GELB) if (f // 4) % 2 else bild.rechteck(bx - 1, by, 3, 1, GELB)

bilder = szene("schneefeld", [
    fig("pinguin", P(0, 8, **R), P(8, 8, haltung="jubelt", **R), P(24, 8, **R), P(56, 8, haltung="jubelt", **R), P(72, 8, **R), P(104, 8, bewegung="wackeln", **R), P(148, 8, **R), P(168, 8, haltung="jubelt", **R), P(254, 8)),
    fig("pinguin_blau", P(0, 56, **L), P(32, 56, haltung="jubelt", **L), P(48, 56, **L), P(80, 56, haltung="jubelt", **L), P(94, 56, **L), P(104, 56, bewegung="wackeln", **L), P(148, 56, **L), P(172, 56, haltung="jubelt", **L), P(254, 56)),
    fig("eisbaer_gross", P(0, 32, haltung="liegt", **R), P(102, 32, haltung="duckt", **R), P(116, 32, haltung="steht", **R), P(136, 32, haltung="schnuppert", **R), P(150, 32, haltung="steht", **R), P(168, 32, haltung="steht", **R), P(230, 32, haltung="duckt", **R), P(242, 32, haltung="liegt", **R), P(254, 32))],
    [eff("ausruf", 106, 30, 20, 1), eff("ausruf", 106, 30, 46, 1)], extra=extra)

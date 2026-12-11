"""Viele kleine Lichter steigen in den Nachthimmel. Sie formen ein Herz, ein Kleeblatt und das neue Jahr."""
import math

from basis import Bild, GELB, NEUES_JAHR, WEISS, mischen
from szene import L, P, R, eff, fig, szene

NAME = "drohnenshow"
TITEL = "Die Drohnenshow"
MODELL = "Opus 5.5"

HERZ = ["..###...###..", ".#...#.#...#.", "#.....#.....#", "#...........#", ".#.........#.", "..#.......#..", "...#.....#...", "....#...#....", ".....#.#.....", "......#......"]
KLEE = ["...##.##...", "..####.##..", "..#######..", ".##.###.##.", "###########", ".##.###.##.", "..#######..", "..##.#.##..", ".....#.....", "....##....."]
ROTT, GRUEN, GOLD, BLAU = (255, 30, 60), (40, 255, 60), (255, 200, 0), (70, 140, 255)


def punkte(zeilen, x0, y0):
    return [(x0 + x, y0 + y) for y, z in enumerate(zeilen) for x, c in enumerate(z) if c == "#"]


def jahr():
    b = Bild()
    b.text(32 - 23 // 2, 2, str(NEUES_JAHR), WEISS)
    return [(x, y) for x in range(64) for y in range(16) if b.px[y][x] == WEISS]


FORMEN = [(punkte(HERZ, 25, 0), ROTT), (punkte(KLEE, 26, 0), GRUEN), (jahr(), GOLD)]
N = max(len(p) for p, _ in FORMEN)
BODEN = [(12 + round(k * 40 / N), 12) for k in range(N)]


def fuellen(p):
    p = sorted(p)
    return [p[k * len(p) // N] for k in range(N)]


WEGE = [(0, BODEN, BLAU)] + [(t, fuellen(p), c) for t, (p, c) in zip((56, 112, 172), FORMEN)] + [(240, BODEN, BLAU)]
FLUG = 26


def extra(bild, f, leer):
    for k in range(len(WEGE) - 1):
        (t0, a, ca), (t1, b, cb) = WEGE[k], WEGE[k + 1]
        if t0 <= f <= t1:
            p = min(1, max(0, (f - (t1 - FLUG)) / FLUG))
            p = p * p * (3 - 2 * p)
            for n in range(N):
                x = a[n][0] + (b[n][0] - a[n][0]) * p
                y = a[n][1] + (b[n][1] - a[n][1]) * p
                bild.setze(round(x), round(y), mischen(ca, cb, p))
            break


bilder = szene("schneefeld", [
    fig("kind_rot", P(0, 5, **R), P(58, 5, haltung="jubelt", bewegung="huepfen"), P(86, 5, **R), P(176, 5, haltung="jubelt", bewegung="huepfen"), P(216, 5, **R)),
    fig("kind_pink", P(0, 58, **L), P(116, 58, haltung="jubelt", bewegung="huepfen"), P(140, 58, **L), P(176, 58, haltung="jubelt", bewegung="huepfen"), P(216, 58, **L))],
    [eff("herz", 62, 22, 12, 4)], ende=250, extra=extra)

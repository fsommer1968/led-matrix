"""Die Zuckerwatte wächst und wächst, bis das Kind dahinter verschwindet. Es beißt sich einfach ein Loch hinein."""
import math

from basis import WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "zuckerwatte"
TITEL = "Zuckerwatte"
MODELL = "Opus 5.5"

ROSA, HELL, TIEF = (255, 95, 165), (255, 160, 205), (200, 50, 120)
VOLL, BISS = 100, 132


def topf(bild, leer):
    for b in (bild, leer):
        b.rechteck(44, 9, 16, 5, (150, 160, 190))
        b.rechteck(43, 8, 18, 1, (215, 222, 240))
        b.rechteck(46, 10, 4, 2, (255, 60, 60))


def hinten(bild, f, leer):
    if 30 <= f < VOLL:                          # Zuckerfäden fliegen hinüber
        for k in range(6):
            u = (f * 2 + k * 9) % 34
            bild.setze(44 - u * 0.5, 6 - 3 * math.sin(u / 34 * math.pi) + k % 3, HELL if k % 2 else ROSA)


def wolke(bild, cx, cy, r, loecher):
    for y in range(16):
        for x in range(64):
            w = math.atan2(y - cy, x - cx)
            d = math.hypot(x - cx, y - cy)
            rand = r + 0.7 * math.sin(w * 5 + 1)
            if d <= rand and not any(math.hypot(x - lx, y - ly) <= lr for lx, ly, lr in loecher):
                licht = (x - cx) * 0.6 + (y - cy)
                bild.setze(x, y, HELL if licht < -r * 0.45 else TIEF if licht > r * 0.7 else ROSA)


def extra(bild, f, leer):
    topf(bild, leer)
    if f < 24:
        return
    bild.rechteck(28, 8, 1, 6, (235, 190, 110))
    if f >= 226:
        # nur noch ein rosa Bart bleibt übrig
        for x, y in ((26, 9), (27, 9), (28, 10), (25, 10)):
            bild.setze(x, y, ROSA)
        return
    r = zwischen(f, 30, VOLL, 0.5, 7)
    if f >= 176:
        r = zwischen(f, 176, 224, 7, 2)
    loecher = []
    if f >= BISS:
        loecher.append((26, 8, 2.4 if f >= BISS + 6 else 1.2))
    if 154 <= f < 200:
        loecher.append((33, 4, 2))
    if 164 <= f < 200:
        loecher.append((31, 10, 1.6))
    wolke(bild, 28, 7, r, loecher)


bilder = szene("schneefeld", [
    fig("kind_gelb", P(0, 6, **R), P(22, 25, **R), P(VOLL, 25, **R), P(226, 25, haltung="jubelt", bewegung="huepfen", **R), P(254, 25)),
    fig("opa", P(0, 52, y=11, **L), P(30, 52, y=11, bewegung="wackeln", **L), P(VOLL, 52, y=11, **L), P(254, 52, y=11)),
    fig("rotkehlchen", P(146, 70, y=4, haltung="fliegt", **L), P(168, 40, y=5, haltung="fliegt", **L), P(176, 37, y=5, haltung="fliegt", bewegung="wackeln", **L), P(192, 72, y=2, **R))],
    [eff("ausruf", 106, 16, 42, 0), eff("herz", 146, 22, 14, 4), eff("herz", 230, 24, 38, 3)], hinten=hinten, extra=extra)

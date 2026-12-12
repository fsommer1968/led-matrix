"""An Silvester fliegen Luftschlangen durchs Zimmer. Der kleine Kater springt hinterher, verheddert sich und rennt mit einem bunten Schweif aus Luftschlangen durch den Raum."""
import math

from basis import BUNT
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "luftschlangen"
TITEL = "Luftschlangen"
MODELL = "Opus 5.5"

PUSTEN = [(10, 8, 1), (30, 56, -1), (50, 8, 1), (70, 56, -1)]
SPRUNG, RENNEN = 96, 120


def schlange(bild, f, t, x0, r, farbe, laenge):
    u = f - t
    if u < 0:
        return
    n = min(laenge, u * 2)
    for k in range(n):
        x = x0 + r * k
        y = 4 + round(1.6 * math.sin(k / 2.2)) + (k * k) // 120
        bild.setze(x, min(12, y), farbe)


def kx(f):
    if f < RENNEN:
        return 34
    p = (f - RENNEN) / 30
    return round(32 + 24 * math.sin(p))


def extra(bild, f, leer):
    for i, (t, x0, r) in enumerate(PUSTEN):
        if f < SPRUNG + 8 or i % 2:
            schlange(bild, f, t, x0, r, BUNT[i * 2 % len(BUNT)], 26)
    if f >= SPRUNG + 8:                                 # der Schweif am Kater
        x = kx(f)
        richtung = 1 if math.cos((f - RENNEN) / 30) >= 0 or f < RENNEN else -1
        for k in range(14):
            bild.setze(x - richtung * (6 + k), 10 + round(math.sin(k / 2 + f / 3)), BUNT[(k // 3) % len(BUNT)])


BAHN = [P(0, 34, haltung="sitzt", **R), P(SPRUNG - 10, 34, haltung="lauert", **R), P(SPRUNG, 32, y=11, haltung="springt", bogen=6, **R), P(SPRUNG + 8, 34, haltung="steht", bewegung="wackeln", **R)]
BAHN += [P(t, kx(t), haltung="rennt", **(R if math.cos((t - RENNEN) / 30) >= 0 else L)) for t in range(RENNEN, 230, 6)] + [P(236, kx(236), haltung="sitzt", **R), P(244, kx(236), haltung="sitzt", **R)]
bilder = szene("kammer", [
    fig("kind_rot", P(0, 6, **R), P(244, 6, haltung="jubelt")), fig("kind_pink", P(0, 58, **L), P(244, 58, haltung="jubelt")),
    fig("kater", *BAHN)],
    [eff("ausruf", SPRUNG + 8, 14, 34, 0), eff("konfetti", 200, 40, 32, 0), eff("herz", 220, 20, 6, 0)],
    ende=244, extra=extra)

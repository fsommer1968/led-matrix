"""Silvester: Die Katze sitzt am Fenster und verfolgt jede Rakete mit dem Kopf – hoch, runter, links, rechts. Bei der allergrößten macht sie einen Satz rückwärts."""
from basis import BUNT
from szene import L, P, R, eff, fig, szene
from _silvesterbild import nachtstube, rakete

NAME = "katze_feuerwerk"
TITEL = "Die Feuerwerkskatze"
MODELL = "Opus 5.5"

RAKETEN = [(20, 44), (50, 56), (75, 48), (100, 52), (125, 44), (150, 50)]
GROSS = 175


def hinten(bild, f, leer):
    for b in (bild, leer):
        nachtstube(b)
        b.rechteck(36, 10, 26, 1, (150, 110, 70))      # Fensterbank


def extra(bild, f, leer):
    for i, (t, x) in enumerate(RAKETEN):
        rakete(bild, f, t, x, BUNT[i % len(BUNT)])
    u = f - GROSS
    if 0 <= u < 40:                                     # die ganz große
        r = min(9, u // 2)
        for k in range(16):
            import math
            px = 50 + round(r * math.cos(k * math.pi / 8))
            py = 4 + round(r * 0.6 * math.sin(k * math.pi / 8))
            if 40 <= px < 60 and 1 <= py < 10:
                bild.setze(px, py, BUNT[(k + u) % len(BUNT)])


def blick(t):
    for tt, x in RAKETEN:
        if tt <= t < tt + 26:
            return R if x >= 50 else L
    return R


BAHN = [P(0, 38, y=10, haltung="sitzt", **R)] + [P(t, 38, y=10, haltung="sitzt", **blick(t)) for t in range(10, GROSS, 5)]
bilder = szene("kammer", [
    fig("katze", *BAHN, P(GROSS + 6, 38, y=10, haltung="sitzt", bewegung="wackeln", **R), P(GROSS + 14, 20, haltung="springt", bogen=5, **L), P(GROSS + 24, 14, haltung="lauert", **L), P(GROSS + 40, 14, haltung="sitzt", **R), P(240, 14, haltung="sitzt", **R)),
    fig("kind_pink", P(0, 4, **R), P(240, 4, **R))],
    [eff("ausruf", GROSS + 6, 14, 40, 0), eff("frage", GROSS + 44, 30, 16, 0), eff("herz", 220, 20, 6, 0)],
    ende=240, hinten=hinten, extra=extra)

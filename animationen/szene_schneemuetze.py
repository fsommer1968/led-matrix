"""Ein Fuchs sitzt unter einem verschneiten Ast. Ein Rotkehlchen landet darauf, der Schnee fällt dem Fuchs auf den Kopf, und er trottet davon."""
import math

from basis import WEISS
from szene import L, P, R, eff, fig, szene

NAME = "szene_schneemuetze"
TITEL = "Der Fuchs bekommt eine Schneemütze"
MODELL = "Opus 5.5"


def ast(x):
    return 3 + (x - 38) * 6 / 22


def extra(bild, f, leer):
    wipp = 1 if 98 <= f < 108 and (f // 2) % 2 == 0 else 0
    bild.rechteck(61, 0, 3, 14, (50, 25, 8))
    for xx in range(36, 62):
        bild.setze(xx, round(ast(xx)) + (wipp if xx < 52 else 0), (70, 36, 12))
    for xx in range(46, 60, 1):
        if not 50 <= xx <= 57:
            bild.setze(xx, round(ast(xx)) - 1, (170, 185, 230))
    if f < 104:                                 # Schneehaufen auf der Astspitze
        for xx in range(37, 45):
            for k in range(1, 3 if xx in (37, 44) else 4):
                bild.setze(xx, round(ast(xx)) - k + wipp, WEISS)
    elif f < 110:                               # fällt
        bild.rechteck(38, 2 + (f - 104), 7, 3, WEISS)
    if 106 <= f < 122:
        for k in range(8):
            u = f - 106
            bild.setze(41 + (k - 3.5) * (1 + u / 4), 5 + u * 0.6 - (3.5 - abs(k - 3.5)), WEISS)
    if 152 <= f < 184:                          # schüttelt den Schnee ab
        for k in range(7):
            u = (f + k * 5) % 12
            bild.setze(43 + (1 if k % 2 else -1) * (2 + u), 6 - 3 * math.sin(u * math.pi / 9) + u / 3, WEISS)

bilder = szene("schneefeld", [
    fig("fuchs", P(0, -10), P(52, 40, haltung="sitzt", **R), P(108, 40, haltung="haube", **R), P(152, 40, haltung="schuettelt", **R), P(184, 40, haltung="sitzt", **R), P(204, 40, haltung="trottet"), P(254, -10)),
    fig("rotkehlchen", P(70, 74, y=2, haltung="fliegt", **L), P(98, 54, y=6, haltung="steht", **L), P(120, 54, y=6, haltung="steht", bewegung="wackeln", **L), P(140, 54, y=6, **L), P(160, 54, y=6, haltung="steht", bewegung="wackeln", **L), P(200, 54, y=6, **L), P(254, 54, y=6))],
    [eff("ausruf", 112, 26, 33, 3), eff("note", 124, 26, 31, 4)], extra=extra)

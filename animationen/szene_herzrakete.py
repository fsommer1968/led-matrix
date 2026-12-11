"""Ein Kind zündet eine Rakete. Am Himmel wird daraus ein großes Herz."""
import math

from basis import GELB, ORANGE, ROT
from szene import L, P, R, fig, szene

NAME = "szene_herzrakete"
TITEL = "Die Herzrakete"
MODELL = "Opus 5.5"


def extra(bild, f, leer):
    rx = 40
    if f < 112:
        y = 13 if f < 96 else 13 - ((f - 96) ** 2) // 16
        if y > -8:
            bild.rechteck(rx, y - 5, 2, 5, ROT)
            bild.rechteck(rx, y - 6, 2, 1, GELB)
            bild.setze(rx, y, (150, 90, 40))
        if 50 <= f < 96:
            bild.setze(rx - 1 - (96 - f) // 20, 13, (GELB, ORANGE)[f % 2])
            if f % 3:
                bild.setze(rx - 2 - (96 - f) // 20, 12, GELB)
        elif 96 <= f:
            for k in range(6):
                bild.setze(rx + (f + k) % 2, y + 1 + k, (GELB, ORANGE, ROT)[k // 2])
    elif f < 190:
        u = f - 112
        for k in range(16):
            a = k * math.pi / 8
            for r, c in ((u * 0.55, (255, 60, 120)), (u * 0.4, GELB)):
                if r < 20 and (k + f // 3) % 3:
                    bild.setze(rx + r * math.cos(a) * 1.4, 6 + r * math.sin(a), c)

bilder = szene("schneefeld", [
    fig("kind_rot", P(0, 22, **R), P(20, 22), P(36, 33, **R), P(54, 33, haltung="geht", **L), P(80, 14, **R), P(118, 14, haltung="jubelt", bewegung="huepfen", **R), P(254, 14)),
    fig("kind_pink", P(0, 6, **R), P(118, 6, haltung="jubelt", **R), P(254, 6)),
    fig("herz", P(122, 40, y=10), P(254, 40, y=10))], extra=extra)

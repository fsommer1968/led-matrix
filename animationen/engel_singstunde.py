"""Ein kleiner Engel übt sein Weihnachtslied, aber so schief, dass die Sterne wackeln und einer herunterfällt. Nach etwas Übung klingt es wunderschön, und alle Sterne funkeln."""
import math

from basis import WEISS
from szene import P, R, L, eff, fig, sternchen, szene

NAME = "engel_singstunde"
TITEL = "Die Singstunde"
MODELL = "Opus 5.5"

SCHIEF, FALL, SCHOEN = 20, 80, 140
STERNE = [(8, 2), (20, 1), (34, 3), (46, 1), (58, 3), (52, 6), (28, 6)]


def extra(bild, f, leer):
    for i, (x, y) in enumerate(STERNE):
        if i == 2 and f >= FALL:                        # einer fällt
            y = min(16, y + (f - FALL) // 3)
            if f > FALL + 40:
                continue
        dx = (1 if (f // 3 + i) % 2 else -1) if SCHIEF <= f < SCHOEN else 0
        gross = f >= SCHOEN and (f // 8 + i) % 3 == 0
        sternchen(bild, x + dx, y, gross=gross, farbe=(255, 220, 80))


SCHIEF_NOTEN = [eff("note", t, 22, 22 + (t % 3) * 3, 2) for t in range(SCHIEF, SCHOEN - 20, 16)]
SCHOEN_NOTEN = [eff("note", t, 30, 20 + (t % 2) * 6, 1) for t in range(SCHOEN + 4, 236, 14)]
bilder = szene("himmel", [
    fig("engel", P(0, 18, haltung="singt", bewegung="schweben", **R), P(SCHIEF, 18, haltung="singt", bewegung="wackeln", **R), P(SCHOEN - 20, 18, haltung="steht", bewegung="schweben", **R), P(SCHOEN, 18, haltung="singt", bewegung="schweben", **R), P(240, 18, haltung="singt", bewegung="schweben", **R)),
    fig("engel", P(0, 44, bewegung="schweben", **L), P(SCHIEF + 10, 44, bewegung="wackeln", **L), P(SCHOEN - 20, 44, bewegung="schweben", **L), P(SCHOEN, 44, haltung="singt", bewegung="schweben", **L), P(240, 44, haltung="singt", bewegung="schweben", **L))],
    SCHIEF_NOTEN + SCHOEN_NOTEN + [eff("ausruf", SCHIEF + 12, 14, 44, 0), eff("ausruf", FALL + 2, 14, 34, 4), eff("herz", SCHOEN + 30, 30, 44, 0), eff("funken", SCHOEN + 40, 60, 32, 2)],
    ende=240, extra=extra)

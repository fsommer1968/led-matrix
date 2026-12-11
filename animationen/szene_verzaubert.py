"""Ein Zauberer verwandelt ein Paket in einen Hasen, den Hasen in ein Schwein und das Schwein in einen Eisbären. Vor Schreck verzaubert er sich selbst."""
import math

from basis import GELB, WEISS
from szene import L, P, R, eff, fig, szene, sternchen

NAME = "szene_verzaubert"
TITEL = "Der Zauberer verwandelt zu viel"
MODELL = "Opus 5.5"

ZAUBER = (34, 78, 122)
SELBST = 182


def wolke(bild, u, x, y):
    for k in range(12):
        r = 2 + u * 0.6
        if (k + u) % 3:
            bild.setze(x + 1.4 * r * math.cos(k * math.pi / 6), y + 0.8 * r * math.sin(k * math.pi / 6),
                       (GELB, WEISS, (200, 60, 255))[k % 3])


def extra(bild, f, leer):
    if f < SELBST:                              # Zauberstab
        auf = any(t - 14 <= f < t for t in (*ZAUBER, SELBST))
        bild.linie(13, 8, 16, 4 if auf else 8, (150, 90, 30))
        if auf:
            sternchen(bild, 17, 3, f // 3 % 2 == 0)
    for t in ZAUBER:
        if t - 6 <= f < t:                      # Strahl
            for k in range(4):
                p = min(1, (f - t + 6 + k * 0.5) / 7)
                bild.setze(17 + 19 * p, 3 + 6 * p + k % 2, (GELB, WEISS)[k % 2])
        if t <= f < t + 12:
            wolke(bild, f - t, 37, 9)
    if SELBST <= f < SELBST + 14:
        wolke(bild, f - SELBST, 9, 8)


bilder = szene("schneefeld", [
    fig("zauberer", P(0, 9, **R), P(148, 9, bewegung="wackeln", **R), P(SELBST, 9)),
    fig("pinguin_blau", P(SELBST + 2, 9, **R), P(204, 9, **L), P(216, 9, **R), P(254, 9)),
    fig("paket", P(0, 37), P(ZAUBER[0], 37)),
    fig("hase", P(ZAUBER[0] + 2, 37, haltung="maennchen", **L), P(ZAUBER[1], 37)),
    fig("schwein", P(ZAUBER[1] + 2, 38, **L), P(ZAUBER[2], 38)),
    fig("eisbaer_gross", P(ZAUBER[2] + 2, 40, **L), P(142, 40, **L), P(166, 28, **L), P(212, 28, haltung="schnuppert", **L), P(234, 28, **L), P(254, 28))],
    [eff("ausruf", 144, 26, 14, 0), eff("frage", 200, 26, 18, 1), eff("herz", 228, 26, 18, 4)], extra=extra)

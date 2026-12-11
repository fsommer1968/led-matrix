"""Ein kleines Schaf hat die Herde verloren. Da strahlt der Stern auf, es trottet ihm nach und findet die anderen an der Krippe."""
from basis import mischen
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "schaf_verirrt"
TITEL = "Das verirrte Schaf"
MODELL = "Opus 5.5"


def extra(bild, f, leer):
    if f < 70:
        return
    hell = min(1, (f - 70) / 30)
    for y in range(1, 10):                      # Strahl vom Stern zur Krippe
        halb = 1 + y // 3
        for x in range(32 - halb, 33 + halb):
            bild.px[y][x] = mischen(bild.px[y][x], (255, 220, 110), 0.55 * hell)
    for k in range(4):
        weit = 2 + (f // 6 + k) % 3
        for s in (-1, 1):
            bild.setze(32 + s * weit, 1 + (k % 2) * (s * 0), (255, 230, 120))


bilder = szene("stall", [
    fig("schaf", P(0, 60, **L), P(254, 60)), fig("schaf", P(0, 52, haltung="frisst", **L), P(254, 52)), fig("hirte", P(0, 42, **L), P(254, 42)),
    fig("schaf", P(0, 6, **R), P(20, 14, **R), P(34, 14, **L), P(48, 6, **L), P(60, 6, **L), P(88, 6, **R), P(110, 6, **R), P(170, 17, **R), P(184, 17, haltung="steht", bewegung="huepfen", **R), P(216, 17, **R), P(254, 17))],
    [eff("frage", 22, 24, 10, 3), eff("frage", 54, 22, 10, 3), eff("ausruf", 88, 20, 10, 3), eff("herz", 186, 30, 17, 5), eff("herz", 220, 28, 52, 5)], extra=extra)

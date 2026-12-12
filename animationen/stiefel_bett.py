"""Ein müder Wichtel klettert in den Nikolausstiefel, kuschelt sich ein und schläft. Die Katze kommt, schnuppert und rollt sich daneben zusammen."""
from szene import L, P, R, eff, fig, schnarchen, szene

NAME = "stiefel_bett"
TITEL = "Das Stiefelbett"
MODELL = "Opus 5.5"

DRIN, KATZE = 70, 140


def extra(bild, f, leer):
    if DRIN + 20 <= f <= 236:
        schnarchen(bild, f, 35, 1)
    if KATZE + 50 <= f <= 236:
        schnarchen(bild, f + 21, 49, 5, (150, 150, 160))


bilder = szene("kammer", [
    fig("wichtel", P(0, -4), P(40, 20), P(54, 20, bewegung="wackeln"), P(DRIN - 6, 24, bogen=6), P(DRIN, 32, y=10), P(240, 32, y=10)),
    fig("stiefel", P(0, 32), P(240, 32)),
    fig("katze", P(KATZE, 70, **L), P(KATZE + 26, 44, **L), P(KATZE + 36, 44, haltung="sitzt", **L), P(KATZE + 46, 46, haltung="sitzt", **L), P(240, 46, haltung="sitzt", **L))],
    [eff("frage", 44, 16, 20, 0), eff("herz", KATZE + 30, 30, 40, 2), eff("herz", 205, 30, 32, 2)],
    ende=240, extra=extra)

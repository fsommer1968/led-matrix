"""Ein kleiner Drache landet zwischen zwei Kerzen und zündet sie nacheinander mit seinem Feuer an."""
from basis import GELB, ORANGE, ROT
from szene import L, P, R, eff, fig, flamme, szene

NAME = "szene_drache"
TITEL = "Der kleine Drache macht Licht"
MODELL = "Opus 5.5"


def extra(bild, f, leer):
    for t, kx, mx, ri in ((85, 17, 28, -1), (145, 47, 37, 1)):
        if t <= f < t + 24:
            lang = min(9, (f - t) // 2)
            for k in range(lang):
                for dy in range(-(k // 3), k // 3 + 1):
                    if k < 3 or (f + k + dy) % 4:
                        bild.setze(mx + ri * k, 7 + dy - k // 3, (GELB, ORANGE, ROT)[min(2, k // 3 + (dy != 0))])
        if f >= t + 16:
            flamme(bild, f + t, kx, 5)

bilder = szene("schneefeld", [
    fig("kerze", P(0, 18), P(254, 18)), fig("kerze", P(0, 48), P(254, 48)),
    fig("drache", P(0, 74, y=8), P(50, 33, y=8, **L), P(60, 33, y=13, **L), P(125, 33, **R), P(185, 33, bewegung="huepfen", **R), P(254, 33))],
    [eff("herz", 190, 60, 33, 4)], extra=extra)

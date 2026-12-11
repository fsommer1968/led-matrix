"""Ein Schwan landet auf dem Eis, rutscht aus und setzt sich auf den Hintern. Drei kleine Heuler geben dafür die Höchstnote."""
from basis import WEISS, klein_text
from szene import L, P, R, eff, fig, szene

NAME = "szene_punktlandung"
TITEL = "Die Punktlandung"
MODELL = "Opus 5.5"

JURY = ((36, 128), (47, 138), (58, 148))        # x, ab Bild


def extra(bild, f, leer):
    if 92 <= f < 108:                           # Schnee stiebt beim Hinsetzen
        u = f - 92
        for k in range(9):
            bild.setze(14 + (k - 4) * (1 + u / 5), min(12, 11 - u * 0.9 - k % 3 + u * u / 11), WEISS)
    for x, t in JURY:
        if f >= t:
            oben = 1 if f >= t + 4 else 4
            bild.rechteck(x - 4, oben, 9, 7, (235, 235, 255))
            klein_text(bild, x - 3, oben + 1, "10", (200, 0, 30))


def heuler(x, t):
    return fig("heuler", P(0, x, haltung="steht", **L), P(t, x, haltung="vorn"), P(254, x))


bilder = szene("eis", [
    fig("schwan", P(4, -10, y=5, haltung="fliegt", **R), P(40, 4, y=11, haltung="rutscht", **R), P(80, 18, y=12, haltung="rutscht", bewegung="wackeln", **R), P(92, 14, y=12, haltung="sitzt", **R), P(160, 14, y=12, haltung="flattert", bewegung="huepfen", **R), P(254, 14)),
    *[heuler(x, t) for x, t in JURY]],
    [eff("ausruf", 94, 26, 25, 1), eff("herz", 172, 30, 26, 3), eff("herz", 212, 30, 26, 3)], extra=extra)

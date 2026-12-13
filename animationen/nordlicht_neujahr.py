"""Zwei Eisbären schauen in der Silvesternacht dem grünen Nordlicht zu. Um Mitternacht mischt sich ein Feuerwerk hinein, und die beiden kuscheln sich zusammen."""
from szene import P, R, L, eff, fig, szene, blume

NAME = "nordlicht_neujahr"
TITEL = "Nordlicht und Feuerwerk"
MODELL = "Opus 5.5"

RAKETEN = ((110, 18, 4, (255, 60, 60)), (135, 46, 3, (255, 210, 0)), (160, 28, 4, (200, 90, 255)), (185, 54, 3, (80, 200, 255)))


def extra(bild, f, leer):
    for t, x, y, farbe in RAKETEN:
        blume(bild, f, t, x, y, farbe)


bilder = szene("eis", [
    fig("eisbaer", P(0, -10, **R), P(60, 24, **R), P(65, 24, haltung="liegt", **R), P(240, 24, haltung="liegt", **R)),
    fig("eisbaer", P(20, 75, **L), P(80, 38, **L), P(85, 38, haltung="liegt", **L), P(200, 38, haltung="liegt", **L), P(215, 33, haltung="liegt", **L), P(240, 33, haltung="liegt", **L))],
    [eff("herz", 215, 25, 28, 3)], wetter="nordlicht", ende=240, extra=extra)

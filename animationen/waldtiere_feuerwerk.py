"""In der Silvesternacht sitzen ein Reh, ein Fuchs und ein Hase oben auf dem Hügel. Gemeinsam schauen sie dem Feuerwerk über dem Dorf im Tal zu."""
from szene import P, R, eff, fig, szene, blume
from _winterbild import winterhimmel

NAME = "waldtiere_feuerwerk"
TITEL = "Feuerwerk vom Hügel aus"
MODELL = "Opus 5.5"

RAKETEN = ((60, 44, 5, (255, 60, 60)), (85, 56, 3, (80, 200, 255)), (110, 48, 4, (255, 210, 0)), (135, 58, 6, (200, 90, 255)),
           (170, 46, 5, (80, 255, 120)))


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=15)
        for x in range(0, 36):                          # Hügel
            h = 10 if x < 26 else 10 + (x - 26) // 2
            b.rechteck(x, h, 1, 16 - h, (215, 225, 245))
        for x, y in ((44, 13), (50, 14), (55, 13), (60, 14)):   # Dorf im Tal
            b.rechteck(x, y, 3, 2, (60, 40, 30))
            b.setze(x + 1, y, (255, 210, 80))


def extra(bild, f, leer):
    for t, x, y, farbe in RAKETEN:
        if t - 12 <= f < t:
            bild.setze(x, y + (t - f) // 2 + 1, (255, 220, 150))
        blume(bild, f, t, x, y, farbe)


bilder = szene("kammer", [
    fig("reh", P(0, -8, y=10, **R), P(40, 8, y=10, **R), P(240, 8, y=10, **R)),
    fig("fuchs", P(10, -8, y=10, **R), P(48, 17, y=10, **R), P(52, 17, y=10, haltung="sitzt", **R), P(240, 17, y=10, haltung="sitzt", **R)),
    fig("hase", P(20, -6, y=10, **R), P(55, 24, y=10, **R), P(60, 24, y=10, haltung="maennchen", **R), P(240, 24, y=10, haltung="maennchen", **R))],
    [eff("herz", 207, 24, 17, 0)],
    ende=232, hinten=hinten, extra=extra)

"""Zwei Wichtel rollen Schnee zusammen und bauen dem großen Schneemann einen winzigen Freund. Der große freut sich so, dass sein Zylinder hüpft."""
from basis import WEISS
from szene import L, P, R, eff, fig, szene
from _winterbild import winterhimmel

NAME = "mini_schneemann"
TITEL = "Ein Freund für den Schneemann"
MODELL = "Opus 5.5"

BAUCH, KOPF, HUT = 70, 110, 140


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def extra(bild, f, leer):
    x = 30
    if f >= BAUCH:
        bild.rechteck(x - 1, 10, 4, 3, WEISS)
        bild.rechteck(x, 9, 2, 1, WEISS)
    if f >= KOPF:
        bild.rechteck(x, 7, 2, 2, WEISS)
        bild.setze(x + 2, 8, (255, 120, 0))
    if f >= HUT:
        bild.rechteck(x - 1, 6, 4, 1, (20, 20, 20))
        bild.rechteck(x, 5, 2, 1, (20, 20, 20))


bilder = szene("kammer", [
    fig("schneemann", P(0, 46, **L), P(HUT + 6, 46, **L), P(HUT + 8, 46, bewegung="huepfen", **L), P(200, 46, **L), P(240, 46, **L)),
    fig("wichtel", P(0, -4, **R), P(BAUCH - 30, 22, **R), P(BAUCH - 10, 26, bewegung="wackeln", **R), P(BAUCH, 26, **R), P(KOPF - 14, 24, **R), P(KOPF, 27, bewegung="wackeln", **R), P(KOPF + 4, 25, **R), P(HUT + 4, 25, haltung="jubelt", **R), P(240, 22, haltung="jubelt", **R)),
    fig("wichtel", P(0, -10, **R), P(BAUCH - 26, 16, **R), P(BAUCH - 10, 18, **R), P(HUT - 20, 18, **R), P(HUT - 4, 31, y=6, bogen=5, **R), P(HUT, 31, y=6, **R), P(HUT + 6, 36, **R), P(HUT + 10, 36, haltung="jubelt", **L), P(240, 38, haltung="jubelt", **L))],
    [eff("rauch", BAUCH - 12, 14, 30, 9), eff("rauch", KOPF - 6, 12, 31, 7), eff("ausruf", HUT + 4, 16, 46, 0),
     eff("herz", HUT + 14, 30, 38, 1), eff("herz", HUT + 34, 30, 30, 2)],
    wetter="schnee", ende=240, hinten=hinten, extra=extra)

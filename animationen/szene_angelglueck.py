"""Ein Pinguin angelt am Eisloch. Erst hat er einen Stiefel am Haken, dann taucht ein kleiner Heuler auf und wirft ihm einen Fisch zu."""
from basis import ORANGE, ROT
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "szene_angelglueck"
TITEL = "Ein Stiefel am Haken"
MODELL = "Opus 5.5"


def hinten(bild, f, leer):
    for b in (bild, leer):                      # Eisloch
        b.rechteck(32, 13, 12, 3, (0, 14, 70))


def extra(bild, f, leer):
    bild.rechteck(31, 13, 1, 3, (215, 225, 250))
    bild.rechteck(44, 13, 1, 3, (215, 225, 250))
    if f < 168:                                 # Angel
        zieht = 46 <= f < 78 or 134 <= f < 150
        bild.linie(22, 8, 37, 4 if zieht else 2, (190, 130, 60))
        spitze = 4 if zieht else 2
        if 62 <= f < 78:
            ende = round(zwischen(f, 62, 78, 12, 4))
        else:
            ende = 12 + (f // 4) % 2 if zieht else 12
        if not 78 <= f < 100 and f < 150:
            bild.rechteck(37, spitze, 1, max(1, ende - spitze), (150, 160, 190))
            if not 62 <= f < 78:
                bild.rechteck(36, ende, 3, 1, ROT)
    if 192 <= f < 216:                          # Fisch
        p = (f - 192) / 23
        x, y = round(34 - 10 * p), round(8 - 20 * p * (1 - p))
        bild.rechteck(x, y, 4, 2, ORANGE)
        bild.setze(x + 4, y - 1, ORANGE)
        bild.setze(x + 5, y + 2, ORANGE)
        bild.setze(x + 4, y + 1, ORANGE)


bilder = szene("eis", [
    fig("pinguin", P(0, 18, **R), P(46, 18, bewegung="wackeln", **R), P(78, 18, **R), P(134, 18, bewegung="wackeln", **R), P(150, 18, bewegung="huepfen", **R), P(168, 18, **R), P(210, 18, haltung="jubelt", bewegung="huepfen", **R), P(254, 18)),
    fig("stiefel", P(62, 38, y=20), P(78, 38, y=10, bogen=5), P(100, 72, y=12)),
    fig("heuler", P(150, 38, y=18, haltung="vorn"), P(162, 38, y=12, haltung="vorn"), P(182, 38, y=12, haltung="steht", **L), P(216, 38, y=12, haltung="vorn", bewegung="wackeln"), P(254, 38, y=12))],
    [eff("ausruf", 48, 14, 26, 1), eff("frage", 80, 22, 26, 1), eff("ausruf", 150, 16, 46, 2), eff("herz", 216, 34, 29, 4)], hinten=hinten, extra=extra)

"""Das Auto steckt im Schnee fest, die Räder drehen durch. Opa, Mama und das Kind schieben mit aller Kraft – es ruckt, fährt los und ist weg. Ohne sie. Dann hupt es und kommt zurück."""
from szene import L, P, R, eff, fig, szene

NAME = "auto_schieben"
TITEL = "Alle schieben"
MODELL = "Opus 5.5"

SCHIEB, LOS, ZURUECK = 50, 120, 180


def hinten(bild, f, leer):
    for b in (bild, leer):
        for x, h in ((38, 1), (40, 2), (42, 3), (45, 2), (47, 1)):
            b.rechteck(x, 13 - h, 3, h, (235, 240, 255))


bilder = szene("schneefeld", [
    fig("auto", P(0, 30, **R), P(LOS - 4, 30, bewegung="wackeln", **R), P(LOS, 31, **R), P(LOS + 24, 80, **R), P(ZURUECK, 80, **L), P(ZURUECK + 26, 46, **L), P(240, 46, **L)),
    fig("opa", P(0, -6, **R), P(SCHIEB, 21, **R), P(LOS, 21, bewegung="wackeln", **R), P(LOS + 6, 26, **R), P(240, 26, **R)),
    fig("mama", P(0, -12, **R), P(SCHIEB + 4, 17, **R), P(LOS, 17, bewegung="wackeln", **R), P(LOS + 6, 20, **R), P(240, 20, **R)),
    fig("kind_rot", P(0, -18, **R), P(SCHIEB + 8, 12, **R), P(LOS, 12, bewegung="wackeln", **R), P(LOS + 6, 14, **R), P(ZURUECK + 26, 14, **R), P(ZURUECK + 30, 14, haltung="jubelt", **R), P(240, 14, haltung="jubelt", **R))],
    [eff("rauch", 10, 100, 22, 9), eff("funken", SCHIEB, 60, 30, 12), eff("ausruf", LOS + 2, 16, 26, 0), eff("frage", LOS + 20, 40, 20, 0),
     eff("ausruf", ZURUECK + 4, 16, 58, 0), eff("herz", ZURUECK + 34, 30, 30, 1)],
    ende=240, hinten=hinten)

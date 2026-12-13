"""Ein Schwan setzt zur Landung auf dem See an – doch der ist zugefroren. Er schlittert quer übers Eis; der zweite landet hinterher und rutscht ihm direkt in die Flügel."""
from szene import L, P, R, eff, fig, szene

NAME = "schwan_landung"
TITEL = "Landung auf dem Eis"
MODELL = "Opus 5.5"

LAND1, LAND2 = 50, 140


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 11, (110, 160, 220))
        b.rechteck(0, 11, 64, 5, (180, 215, 240))
        for x in range(2, 62, 7):
            b.setze(x, 12 + x % 3, (230, 245, 255))
        b.rechteck(0, 11, 64, 1, (230, 240, 255))


bilder = szene("kammer", [
    fig("schwan", P(0, -10, y=5, haltung="fliegt", **R), P(LAND1, 14, y=14, haltung="rutscht", **R), P(LAND1 + 40, 48, y=14, haltung="rutscht", bewegung="wackeln", **R),
        P(LAND1 + 50, 50, y=14, haltung="sitzt", **R), P(LAND2 + 34, 50, y=14, haltung="sitzt", **L), P(LAND2 + 40, 50, y=14, haltung="steht", **L), P(240, 50, y=14, haltung="steht", **L)),
    fig("schwan", P(LAND2 - 50, -10, y=4, haltung="fliegt", **R), P(LAND2, 12, y=14, haltung="rutscht", **R), P(LAND2 + 30, 36, y=14, haltung="rutscht", **R),
        P(LAND2 + 34, 37, y=14, haltung="sitzt", bewegung="wackeln", **R), P(LAND2 + 44, 37, y=14, haltung="steht", **R), P(240, 37, y=14, haltung="steht", **R))],
    [eff("funken", LAND1 + 4, 30, 24, 13), eff("ausruf", LAND1 + 8, 16, 30, 0), eff("frage", LAND1 + 54, 24, 50, 0),
     eff("funken", LAND2 + 4, 26, 20, 13), eff("stern", LAND2 + 30, 14, 43, 4), eff("herz", LAND2 + 46, 40, 44, 1)],
    ende=240, hinten=hinten)

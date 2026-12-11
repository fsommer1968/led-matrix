"""Eine Maus stibitzt der schlafenden Katze ein Plätzchen. Dann überlegt sie es sich und bringt ihr die Hälfte zurück."""
from szene import L, P, R, eff, fig, schnarchen, szene, zwischen

NAME = "szene_halbes_plaetzchen"
TITEL = "Das geteilte Plätzchen"
MODELL = "Opus 5.5"

KEKS, ZUCKER = (230, 140, 30), (255, 60, 120)


def keks(bild, x, y, teil=2):
    """Plätzchen 4×4, unten links bei (x, y); teil = 1: nur die Hälfte."""
    bild.rechteck(x, y - 3, 2 * teil, 4, KEKS)
    bild.setze(x + 1, y - 2, ZUCKER)
    if teil == 2:
        bild.setze(x + 2, y - 1, ZUCKER)


def extra(bild, f, leer):
    if f < 96:
        keks(bild, 31, 13)
    elif f < 148:                               # die Maus trägt es
        x = round(zwischen(f, 100, 128, 26, 6))
        keks(bild, x - 7, 9) if 100 <= f < 130 else keks(bild, 31, 13) if f < 100 else keks(bild, 12, 13)
    else:
        keks(bild, 1, 13, 1)
        keks(bild, round(zwischen(f, 154, 182, 12, 31)), 10 if f < 182 else 13, 1)
    if f < 64 or 92 <= f < 190:
        schnarchen(bild, f, 54, 4)


bilder = szene("kammer", [
    fig("tiger", P(0, 46, haltung="schlaeft", **L), P(66, 46, haltung="ruht", **L), P(90, 46, haltung="schlaeft", **L), P(192, 46, haltung="ruht", **L), P(254, 46)),
    fig("maeuschen", P(8, -6), P(62, 24, haltung="steht", **R), P(68, 24, haltung="schreck"), P(92, 24, **R), P(100, 26, **L), P(128, 6, haltung="steht", **R), P(154, 8, **R), P(182, 26, haltung="sitzt", **R), P(206, 22, haltung="sitzt", **R), P(254, 22))],
    [eff("ausruf", 68, 20, 29, 1), eff("frage", 130, 22, 14, 1), eff("herz", 202, 40, 34, 4)], extra=extra)

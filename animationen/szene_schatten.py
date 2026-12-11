"""Eine Katze schleicht sich an die Maus heran. Die geht zur Kerze, ihr Schatten an der Wand wird riesig, und die Katze läuft davon."""
from szene import L, P, R, eff, fig, flamme, szene, zwischen

NAME = "szene_schatten"
TITEL = "Der große Schatten"
MODELL = "Opus 5.5"

SCHATTEN = [".###.......###.",
            "#####.....#####",
            "#####.....#####",
            "#####.###.#####",
            ".#############.",
            "...#########...",
            "..###########..",
            "..##..###..##..",
            "..##..###..##..",
            "..###########..",
            "...#########...",
            "....#######....",
            "..###########..",
            ".#############."]


def hinten(bild, f, leer):
    if not 60 <= f <= 206:
        return
    g = zwischen(f, 66, 96, 0.4, 1) if f < 170 else zwischen(f, 170, 200, 1, 0.4)
    b, h = round(15 * g), round(14 * g)
    x0 = round(44 - 18 * g - b / 2)
    for j in range(h):
        for i in range(b):
            if SCHATTEN[int(j * 14 / h)][int(i * 15 / b)] == "#":
                bild.setze(x0 + i, 14 - h + j, (6, 2, 12))


def extra(bild, f, leer):
    bild.rechteck(59, 8, 3, 6, (210, 0, 30))
    flamme(bild, f, 59, 7)


bilder = szene("kammer", [
    fig("maeuschen", P(0, 41, haltung="sitzt", **L), P(60, 41, **R), P(90, 52, **L), P(166, 52, **L), P(196, 41, haltung="sitzt", **L), P(254, 41)),
    fig("kater", P(8, -10, haltung="geht"), P(40, 6, haltung="lauert", **R), P(76, 12, haltung="lauert", **R), P(104, 12, haltung="buckel", bewegung="wackeln", **R), P(130, 12, haltung="rennt", **L), P(150, -12))],
    [eff("ausruf", 104, 26, 17, 0), eff("frage", 140, 24, 46, 1), eff("herz", 212, 36, 33, 4)], hinten=hinten, extra=extra)

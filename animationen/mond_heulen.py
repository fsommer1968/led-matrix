"""Ein Hund sitzt im Schnee und heult den Vollmond an. Weit hinten auf dem Hügel antworten die Wölfe – und der Hund wedelt zufrieden."""
from szene import L, P, R, eff, fig, szene

NAME = "mond_heulen"
TITEL = "Antwort vom Hügel"
MODELL = "Opus 5.5"

HEUL = (30, 100, 170)
ANTWORT = (60, 130, 196)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, (6, 8, 32))
        b.kreis(22, 4, 3, (240, 235, 190))
        for x in range(34, 64):                          # Hügel
            h = 10 - round(4 * (1 - abs(x - 50) / 16))
            b.rechteck(x, h, 1, 16 - h, (70, 85, 140))
        b.rechteck(0, 13, 64, 3, (190, 200, 235))


def wolf(bild, x, y, heult):
    c = (150, 150, 175)
    bild.rechteck(x, y, 4, 2, c)
    bild.setze(x, y + 2, c)
    bild.setze(x + 3, y + 2, c)
    if heult:
        bild.rechteck(x + 4, y - 2, 1, 2, c)
        bild.setze(x + 5, y - 3, c)
    else:
        bild.rechteck(x + 4, y - 1, 2, 1, c)


def extra(bild, f, leer):
    for i, (x, y) in enumerate(((41, 5), (48, 3), (55, 5))):
        heult = any(t + i * 4 <= f < t + i * 4 + 22 for t in ANTWORT)
        wolf(bild, x, y, heult)


bahn = [P(0, 10, haltung="steht", **R)]
for t in HEUL:
    bahn += [P(t, 10, haltung="heult", **R), P(t + 22, 10, haltung="steht", **R)]
bahn += [P(HEUL[-1] + 50, 10, bewegung="wackeln", **R), P(240, 10, **R)]

bilder = szene("kammer", [fig("jaulhund", *bahn)],
               [eff("note", t, 24, 14, 0) for t in HEUL] + [eff("note", t + 4, 24, 50, 0) for t in ANTWORT] + [eff("herz", HEUL[-1] + 54, 30, 14, 1)],
               ende=240, hinten=hinten, extra=extra)

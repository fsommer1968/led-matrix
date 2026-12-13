"""Ein Wanderer stapft gebeugt den verschneiten Hang hinauf. Oben angekommen liegt unter ihm das Nebelmeer, die Sonne geht auf – und er reißt jubelnd die Arme hoch."""
from basis import mischen
from szene import L, P, R, eff, fig, szene

NAME = "gipfelglueck"
TITEL = "Über dem Nebelmeer"
MODELL = "Opus 5.5"

OBEN = 150


def hang(x):
    return round(15 - min(x, 40) * 9 / 40) if x <= 40 else round(6 + (x - 40) * 0.5)


def hinten(bild, f, leer):
    hell = min(1, max(0, (f - OBEN + 20) / 60))
    for b in (bild, leer):
        himmel = mischen((20, 30, 80), (250, 170, 120), hell)
        b.rechteck(0, 0, 64, 16, himmel)
    sy = round(14 - 6 * hell)
    if hell > 0:
        bild.kreis(56, sy, 2, (255, 220, 80))
    for x in range(64):                                 # Nebelmeer
        y = 12 + (x + f // 10) % 4 // 3
        bild.rechteck(x, y, 1, 16 - y, (200, 205, 220))
    for x in range(0, 64):                              # Berg
        y = hang(x)
        if y < 16:
            bild.rechteck(x, y, 1, 16 - y, (235, 240, 255) if x < 41 else (200, 210, 235))


bahn = [P(0, -4, y=16, haltung="beugt", **R)] + [P(10 + i * 14, x, y=hang(x), haltung="beugt", **R) for i, x in enumerate(range(2, 40, 4))]
bahn += [P(OBEN, 40, y=6, haltung="schaut", **R), P(OBEN + 20, 40, y=6, haltung="jubelt", **R), P(240, 40, y=6, haltung="jubelt", **R)]
bilder = szene("kammer", [fig("wanderer", *bahn)],
               [eff("ausruf", OBEN + 4, 16, 40, 0), eff("herz", OBEN + 30, 30, 46, 0), eff("stern", OBEN + 50, 30, 34, 1)],
               ende=240, hinten=hinten)

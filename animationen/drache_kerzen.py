"""Ein kleiner Drache zündet mit seinem Feueratem die Adventskerzen an, eine nach der anderen. Bei der vierten pustet er zu kräftig – es qualmt, aber alle vier brennen."""
from szene import L, P, R, eff, fig, flamme, szene

NAME = "drache_kerzen"
TITEL = "Feuer frei im Advent"
MODELL = "Opus 5.5"

KERZEN = (30, 35, 40, 45)
ZUENDEN = (50, 80, 110, 150)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(26, 13, 24, 1, (0, 90, 20))          # Kranz
        b.rechteck(28, 12, 20, 1, (0, 130, 30))
        for x in KERZEN:
            b.rechteck(x, 7, 2, 5, (200, 0, 20))


def extra(bild, f, leer):
    for x, t in zip(KERZEN, ZUENDEN):
        if f >= t:
            flamme(bild, f, x, 7)
    for t in ZUENDEN:                                   # Feuerstoß aus dem Maul
        stark = t == ZUENDEN[-1]
        if t - 8 <= f < t:
            for k in range(8 if stark else 5):
                x = 22 + k + (f - t + 8) // 2 - 3
                bild.setze(x, 6 + (k % 2), (255, 210, 0) if k % 2 else (255, 90, 0))
                if stark:
                    bild.setze(x, 5 + (k % 3), (255, 60, 0))


def weg():
    p = [P(0, -6, y=9, **R)]
    for x, t in zip(KERZEN, ZUENDEN):
        p += [P(t - 14, x - 12, y=9, **R), P(t, x - 12, y=9, **R)]
    p += [P(ZUENDEN[-1] + 6, 33, y=9, bewegung="wackeln", **R), P(ZUENDEN[-1] + 30, 18, y=13, **L), P(200, 16, y=13, bewegung="huepfen", **R), P(240, 16, y=13, **R)]
    return p


bilder = szene("kammer", [fig("drache", *weg())],
               [eff("rauch", ZUENDEN[-1], 40, 38, 3), eff("rauch", ZUENDEN[-1] + 6, 34, 44, 3), eff("ausruf", ZUENDEN[-1] + 2, 18, 33, 0),
                eff("herz", 200, 30, 16, 1)],
               ende=240, hinten=hinten, extra=extra)

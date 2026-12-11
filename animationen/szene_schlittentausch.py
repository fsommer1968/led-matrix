"""Ein Kind zieht seinen Hund auf dem Schlitten. Dann tauschen sie, und der Hund zieht das Kind."""
from szene import L, P, R, fig, szene, zwischen

NAME = "szene_schlittentausch"
TITEL = "Jetzt zieht der Hund"
MODELL = "Opus 5.5"


def extra(bild, f, leer):
    if f < 112:
        a = round(zwischen(f, 0, 112, -2, 92))
        bild.linie(a - 9, 10, a - 3, 9, (170, 110, 40))
    elif f >= 122:
        a = round(zwischen(f, 122, 250, 72, -30))
        bild.linie(a + 6, 9, a + 13, 10, (170, 110, 40))

bilder = szene("berge", [
    fig("hund", P(0, -16, y=10, haltung="sitzt", **R), P(112, 78, y=10)),
    fig("schlitten", P(0, -16, **R), P(112, 78)),
    fig("kind_rot", P(0, -2, haltung="geht", **R), P(112, 92)),
    fig("hund", P(122, 72, haltung="geht", **L), P(250, -30)),
    fig("kind_rot", P(122, 91, y=10, haltung="jubelt", **L), P(250, -11, y=10)),
    fig("schlitten", P(122, 91, **L), P(250, -11))], extra=extra)

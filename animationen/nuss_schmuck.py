"""Am geschmückten Baum vor dem Haus hängen drei Walnüsse. Ein Eichhörnchen holt sich eine nach der anderen – als das Kind kommt, sind alle weg."""
from szene import L, P, R, eff, fig, szene
from _winterbild import winterhimmel

NAME = "nuss_schmuck"
TITEL = "Der Nussdieb"
MODELL = "Opus 5.5"

NUESSE = (((28, 5), 50), ((37, 8), 100), ((27, 10), 150))


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)


def extra(bild, f, leer):
    for (x, y), t in NUESSE:
        if f < t:
            bild.rechteck(x, y, 2, 2, (150, 100, 50))
            bild.setze(x, y - 1, (200, 200, 200))


bahn = [P(0, -8, **R)]
for (x, y), t in NUESSE:
    seite = R if x < 32 else L
    bahn += [P(t - 30, -8, **R), P(t - 12, x - 4 if seite is R else x + 6, **seite), P(t - 2, x - 4 if seite is R else x + 6, y=y + 4, **seite), P(t + 4, x - 4 if seite is R else x + 6, **L), P(t + 22, -8, **L)]
bilder = szene("kammer", [
    fig("tannenbaum", P(0, 32), P(240, 32)),
    fig("eichhoernchen", *bahn, P(200, -8, **R), P(214, 6, **R), P(240, 6, **R)),
    fig("kind_gelb", P(170, 70, **L), P(190, 42, **L), P(240, 42, **L))],
    [eff("frage", 194, 40, 42, 0), eff("herz", 220, 20, 6, 3)],
    wetter="schnee", ende=240, hinten=hinten, extra=extra)

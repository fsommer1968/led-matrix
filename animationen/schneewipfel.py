"""Das Eichhörnchen hüpft von Tanne zu Tanne. Bei jedem Sprung rutscht der Schnee von den Ästen – mitten auf den Fuchs, der unten herumschnüffelt."""
from szene import P, R, L, eff, fig, szene
from _winterbild import winterhimmel

NAME = "schneewipfel"
TITEL = "Schnee von oben"
MODELL = "Opus 5.5"

TANNEN = (12, 32, 52)
SPRUENGE = ((60, 12, 32), (130, 32, 52))


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        for x in TANNEN:
            for y in range(2, 13):
                w = (y - 1) // 2
                b.rechteck(x - w, y, 2 * w + 1, 1, (0, 110, 40))
            b.rechteck(x, 13, 1, 1, (90, 50, 20))
    for x in TANNEN:
        if not any(von == x and f >= t for t, von, _ in SPRUENGE):
            bild.rechteck(x - 1, 2, 3, 2, (230, 235, 250))
            bild.rechteck(x - 4, 7, 9, 1, (230, 235, 250))


def extra(bild, f, leer):
    for t, von, _ in SPRUENGE:
        u = f - t
        if 0 <= u < 18:
            for k in range(8):
                bild.setze(von - 4 + k, 3 + u // 2 + k % 3, (230, 235, 250))


bahn = [P(0, 12, y=5, **R)]
for t, von, nach in SPRUENGE:
    bahn += [P(t - 2, von, y=5, **R), P(t + 10, nach, y=5, bogen=4, **R)]
bahn[-1] = P(SPRUENGE[-1][0] + 10, 52, y=5, **R)
bilder = szene("kammer", [
    fig("eichhoernchen", *bahn, P(240, 52, y=5, **L)),
    fig("fuchs", P(40, -10, **R), P(62, 12, haltung="lauscht", **R), P(70, 12, haltung="schuettelt", **R), P(100, 30, **R), P(132, 32, haltung="lauscht", **R), P(140, 32, haltung="schuettelt", **R), P(175, 32, haltung="traurig", **R), P(240, 32, haltung="traurig", **R))],
    [eff("frage", 150, 30, 32, 4)], ende=240, hinten=hinten, extra=extra)

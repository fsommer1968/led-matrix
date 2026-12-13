"""Opa schaltet das Radio ein, und der Christbaum hüpft im Takt mit. Schaltet er aus, steht der Baum still, als wäre nichts gewesen – beim nächsten Lied tanzen beide."""
from szene import L, P, R, eff, fig, szene

NAME = "baum_tanzt"
TITEL = "Der tanzende Christbaum"
MODELL = "Opus 5.5"

AN1, AUS, AN2 = 40, 110, 150


def musik(f):
    return AN1 <= f < AUS or f >= AN2


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(3, 11, 10, 3, (120, 80, 50))         # Tischchen
        b.rechteck(4, 7, 8, 4, (170, 40, 40))           # Radio
        b.rechteck(5, 8, 3, 2, (230, 220, 180))
        b.linie(11, 6, 13, 3, (180, 180, 180))
    bild.setze(10, 8, (0, 255, 0) if musik(f) else (60, 60, 60))


T = dict(bewegung="huepfen")
bilder = szene("kammer", [
    fig("tannenbaum", P(0, 36), P(AN1, 36, **T), P(AUS, 36), P(AN2, 36, **T), P(240, 36, **T)),
    fig("opa", P(0, -4, **R), P(AN1 - 4, 15, **R), P(AN1 + 20, 15, **R), P(AUS - 4, 15, **L), P(AUS + 20, 15, **R), P(AN2 - 4, 15, **L), P(AN2 + 4, 20, **R), P(AN2 + 20, 22, **R, **T), P(240, 22, **R, **T)),
    fig("katze", P(0, 56, haltung="sitzt", **L), P(240, 56, haltung="sitzt", **L))],
    [eff("note", t, 30, 9, 1) for t in range(AN1, AUS, 20)] + [eff("note", t, 30, 9, 1) for t in range(AN2, 230, 20)] +
    [eff("frage", AN1 + 20, 30, 56, 0), eff("frage", AUS + 6, 30, 15, 0), eff("herz", 200, 30, 50, 1)],
    ende=240, hinten=hinten)

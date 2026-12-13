"""Der Orgelbauer stimmt in seiner Werkstatt Pfeife für Pfeife, jeder Ton klingt ein wenig höher. Beim allerhöchsten Ton heult der Hund begeistert mit."""
from szene import P, R, L, eff, fig, szene

NAME = "orgelbauer"
TITEL = "Der Orgelbauer"
MODELL = "Opus 5.5"

PFEIFEN = [(26 + i * 4, 12 - i) for i in range(7)]      # (x, Höhe)
STIMMEN = [40 + i * 22 for i in range(7)]
SILBER, HELL = (170, 170, 185), (240, 240, 255)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(24, 13, 28, 1, (120, 70, 30))
    for (x, h), t in zip(PFEIFEN, STIMMEN):
        farbe = HELL if t <= f < t + 10 else SILBER
        bild.rechteck(x, 13 - h + 4, 2, h - 4, farbe)
        bild.setze(x, 12, (40, 40, 50))


bahn = [P(0, -4, **R)]
for (x, _), t in zip(PFEIFEN, STIMMEN):
    bahn += [P(t - 8, x - 3, **R), P(t + 6, x - 3, **R)]
bilder = szene("kammer", [
    fig("opa", *bahn, P(240, 46, **R)),
    fig("jaulhund", P(0, 58, **L), P(STIMMEN[-1], 58, **L), P(STIMMEN[-1] + 2, 58, haltung="heult", **L), P(STIMMEN[-1] + 40, 58, haltung="heult", **L), P(240, 58, **L))],
    [eff("note", t, 14, x, 13 - h + 1) for (x, h), t in zip(PFEIFEN, STIMMEN)] + [eff("note", STIMMEN[-1] + 5, 30, 56, 2), eff("frage", STIMMEN[-1] + 45, 25, 44, 0)],
    ende=240, hinten=hinten)

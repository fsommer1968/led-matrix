"""Der Baum ist fertig geschmückt, nur die Spitze fehlt – sie ist nirgends zu finden. Da kommt ein kleiner echter Engel angeflogen und setzt sich selbst ganz oben auf den Baum."""
from szene import P, R, L, eff, fig, szene
from _baum_klein import baum, kugeln

NAME = "baumspitze_engel"
TITEL = "Die Baumspitze"
MODELL = "Opus 5.5"

X, OBEN = 32, 7
LANDET = 140


def hinten(bild, f, leer):
    for b in (bild, leer):
        baum(b, X, OBEN)
        kugeln(b, X, OBEN)


bilder = szene("stube", [
    fig("mama", P(0, 70, **L), P(30, 44, **L), P(LANDET, 44, **L), P(240, 44, **L)),
    fig("kind_rot", P(0, -4, **R), P(30, 20, **R), P(LANDET + 5, 20, **R), P(LANDET + 8, 20, haltung="jubelt", **R), P(240, 20, haltung="jubelt", **R)),
    fig("engel", P(85, -6, y=3, **R), P(110, 14, y=2, bewegung="schweben", **R), P(LANDET, X, y=OBEN - 1, bogen=2, **R), P(LANDET + 10, X, y=OBEN - 1, haltung="singt", **R), P(240, X, y=OBEN - 1, haltung="singt", **R))],
    [eff("frage", 40, 30, 44, 0), eff("frage", 70, 25, 20, 0), eff("ausruf", 100, 15, 44, 0), eff("stern", LANDET, 12, X, 0), eff("herz", 190, 40, 44, 0)],
    ende=240, hinten=hinten)

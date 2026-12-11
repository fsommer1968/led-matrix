"""Ein Kind trifft den Weihnachtsmann mit einem Schneeball. Der schüttelt sich, lacht und wirft ein Geschenk zurück."""
from szene import L, P, R, ball, eff, fig, szene

NAME = "szene_treffer"
TITEL = "Ein Schneeball trifft den Weihnachtsmann"
MODELL = "Opus 5.5"


def extra(bild, f, leer):
    ball(bild, f, 70, 16, 18, 8, 42, 5)

bilder = szene("schneefeld", [
    fig("kind_rot", P(0, 14, **R), P(58, 14, haltung="winkt", **R), P(76, 14, **R), P(165, 14, haltung="jubelt", bewegung="huepfen", **R), P(254, 14)),
    fig("weihnachtsmann", P(0, 76), P(50, 46, **L), P(86, 46, bewegung="wackeln", **L), P(114, 46, **L), P(126, 46, haltung="jubelt", **L), P(254, 46)),
    fig("paket", P(128, 39, y=8, bogen=6), P(160, 24, y=13), P(254, 24, y=13))],
    [eff("ausruf", 88, 24, 55, 1), eff("herz", 180, 50, 31, 4)], extra=extra)

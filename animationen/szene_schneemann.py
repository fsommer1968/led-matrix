"""Ein Kind stapelt drei Schneekugeln. Es funkelt, und daraus wird ein Schneemann."""
from szene import P, R, eff, fig, szene

NAME = "szene_schneemann"
TITEL = "Aus drei Kugeln wird ein Schneemann"
MODELL = "Opus 5.5"


bilder = szene("schneefeld", [
    fig("schneeball", P(0, 22), P(35, 38), P(125, 38)),
    fig("schneeball", P(50, 21), P(60, 21, bogen=5), P(78, 38, y=9), P(125, 38, y=9)),
    fig("schneeball", P(85, 21), P(95, 21, bogen=6), P(114, 38, y=5), P(125, 38, y=5)),
    fig("kind_rot", P(0, 14), P(35, 30), P(48, 14, **R), P(58, 14, haltung="jubelt", **R), P(70, 14, **R), P(93, 14, haltung="jubelt", **R), P(105, 14, **R), P(135, 14, haltung="jubelt", bewegung="huepfen", **R), P(254, 14)),
    fig("schneemann", P(126, 38), P(175, 38, bewegung="wackeln"), P(200, 38), P(254, 38))],
    [eff("funken", 116, 30, 38, 6), eff("herz", 150, 45, 25, 4), eff("herz", 205, 45, 25, 4)])

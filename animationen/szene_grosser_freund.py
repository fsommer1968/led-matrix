"""Ein Kater will die Maus fangen. Sie versteckt sich hinter dem Teddy; der hüpft plötzlich, und der Kater flieht mit einem Buckel."""
from szene import L, P, R, eff, fig, szene

NAME = "szene_grosser_freund"
TITEL = "Der Teddy beschützt die Maus"
MODELL = "Opus 5.5"


bilder = szene("stube", [
    fig("maeuschen", P(0, 25, haltung="sitzt", **R), P(48, 25, haltung="schreck"), P(62, 25, haltung="geht", bewegung="huepfen"), P(84, 41), P(184, 41, haltung="geht", bewegung="huepfen"), P(206, 25, haltung="sitzt", **R), P(254, 25)),
    fig("teddy", P(0, 41), P(128, 41, bewegung="huepfen"), P(166, 41), P(212, 41, bewegung="wackeln"), P(254, 41)),
    fig("kater", P(12, -10, haltung="geht"), P(40, 6, haltung="lauert", **R), P(70, 6, haltung="springt", bogen=4, **R), P(84, 22, haltung="sitzt", **R), P(104, 25, haltung="tatze", **R), P(128, 23, haltung="buckel", **R), P(148, 22, haltung="rennt", **L), P(172, -12))],
    [eff("ausruf", 48, 16, 25, 2), eff("frage", 86, 20, 29, 1), eff("ausruf", 129, 20, 29, 1), eff("herz", 212, 40, 31, 4)])

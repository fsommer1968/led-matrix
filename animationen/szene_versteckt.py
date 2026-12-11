"""Ein Hase versteckt sich hinter dem Schneemann. Der Fuchs lauscht, sucht und schleicht vorbei – dann kommt der Hase wieder hervor."""
from szene import L, P, R, eff, fig, szene

NAME = "szene_versteckt"
TITEL = "Der Hase versteckt sich vor dem Fuchs"
MODELL = "Opus 5.5"


bilder = szene("schneefeld", [
    fig("hase", P(0, -8, haltung="geht"), P(38, 34, haltung="maennchen", **L), P(188, 34, haltung="geht", **L), P(205, 18, haltung="maennchen", bewegung="huepfen", **R), P(254, 18)),
    fig("schneemann", P(0, 35), P(254, 35)),
    fig("fuchs", P(50, -10), P(88, 14, haltung="lauscht", **R), P(112, 14, haltung="sitzt", **R), P(136, 14, haltung="schleicht", **R), P(190, 78))],
    [eff("frage", 94, 40, 23, 1), eff("herz", 212, 40, 26, 3)])

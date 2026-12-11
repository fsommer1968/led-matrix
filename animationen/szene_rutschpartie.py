"""Ein Pinguin rutscht auf dem Bauch übers Eis. Der Eisbär staunt, legt sich hin und rutscht hinterher."""
from szene import L, P, R, eff, fig, szene

NAME = "szene_rutschpartie"
TITEL = "Pinguin und Eisbär rutschen übers Eis"
MODELL = "Opus 5.5"


bilder = szene("eis", [
    fig("pinguin", P(0, 8, haltung="jubelt", **R), P(25, 8, haltung="rutscht"), P(48, 28, **R), P(56, 28, haltung="jubelt", bewegung="huepfen"), P(85, 28, haltung="rutscht"), P(112, -10)),
    fig("eisbaer", P(0, 50, **L), P(112, 50, haltung="liegt", **L), P(125, 50, haltung="liegt"), P(155, -14)),
    fig("pinguin", P(158, -10, haltung="rutscht"), P(186, 52, haltung="jubelt", bewegung="huepfen", **L), P(254, 52)),
    fig("eisbaer", P(168, -14, haltung="liegt"), P(198, 26, haltung="liegt", **R), P(254, 26))],
    [eff("frage", 60, 34, 41, 1), eff("ausruf", 98, 20, 41, 1), eff("herz", 202, 48, 39, 4)])

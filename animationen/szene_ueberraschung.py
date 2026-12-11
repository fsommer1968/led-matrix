"""Ein Geschenk hüpft auf der Stelle. Heraus springen zwei Huskywelpen, die sich im Schnee balgen."""
from szene import L, P, R, eff, fig, szene

NAME = "szene_ueberraschung"
TITEL = "Das bellende Geschenk"
MODELL = "Opus 5.5"


bilder = szene("schneefeld", [
    fig("geschenk", P(0, 36), P(30, 36, bewegung="wackeln"), P(50, 36), P(66, 36, bewegung="huepfen"), P(92, 36)),
    fig("knirps_rot", P(0, 10, **R), P(94, 10, haltung="jubelt", **R), P(120, 10, **R), P(188, 10, haltung="jubelt", bewegung="huepfen", **R), P(254, 10)),
    fig("husky", P(92, 36, y=10, bogen=4, **R), P(108, 54, haltung="sitzt", **L), P(122, 54, haltung="geht", **L), P(140, 44, **L)),
    fig("husky_dunkel", P(92, 36, y=10, bogen=4, **L), P(108, 22, haltung="sitzt", **R), P(122, 22, haltung="geht", **R), P(140, 36, **R)),
    fig("huskyknaeuel", P(141, 40), P(156, 54), P(176, 30), P(188, 40)),
    fig("husky", P(189, 40, haltung="geht", **R), P(204, 52, haltung="sitzt", **L), P(254, 52)),
    fig("husky_dunkel", P(189, 40, haltung="geht", **L), P(204, 23, haltung="sitzt", **L), P(254, 23))],
    [eff("ausruf", 66, 26, 24, 1), eff("konfetti", 90, 30, 36, 1), eff("herz", 208, 44, 17, 4)])

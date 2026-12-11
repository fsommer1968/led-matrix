"""Ein Geschenk wackelt, und die Katze macht vor Schreck einen Satz rückwärts. Das Paket platzt auf, ein Teddy sitzt darin, und die Katze setzt sich zu ihm."""
from szene import P, R, eff, fig, szene

NAME = "szene_teddy"
TITEL = "Was wackelt da im Geschenk?"
MODELL = "Opus 5.5"


bilder = szene("stube", [
    fig("geschenk", P(0, 34), P(40, 34, bewegung="wackeln"), P(68, 34), P(90, 34, bewegung="wackeln"), P(120, 34)),
    fig("teddy", P(121, 34), P(254, 34)),
    fig("katze", P(0, 20, haltung="sitzt", **R), P(46, 20, haltung="springt", bogen=4, **R), P(58, 9, haltung="lauert", **R), P(165, 9, haltung="geht"), P(188, 22, haltung="sitzt", **R), P(254, 22))],
    [eff("ausruf", 46, 30, 20, 1), eff("konfetti", 118, 48, 34, 2), eff("herz", 192, 50, 27, 4)])

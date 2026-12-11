"""Im Gänsemarsch der Pinguine läuft ein Hase mit. Als sie es merken, dürfen alle hüpfen wie er."""
from szene import L, P, R, eff, fig, szene

NAME = "szene_falscher_pinguin"
TITEL = "Einer gehört nicht dazu"
MODELL = "Opus 5.5"


def pinguin(name, k):
    x, t = 55 - 13 * k, 88 - 9 * k              # der letzte merkt es zuerst
    return fig(name, P(0, x - 66, **R), P(60, x, **R), P(t, x, **L), P(132, x, haltung="jubelt", bewegung="huepfen", **L),
               P(160, x, bewegung="huepfen", **R), P(246, x + 66))


bilder = szene("eis", [
    pinguin("pinguin", 0), pinguin("pinguin_blau", 1), pinguin("pinguin", 2),
    fig("hase", P(0, 12 - 66, haltung="maennchen", bewegung="huepfen", **R), P(60, 12, haltung="maennchen", **R), P(96, 12, haltung="maennchen", bewegung="wackeln", **R), P(116, 12, haltung="maennchen", **R), P(160, 12, haltung="maennchen", bewegung="huepfen", **R), P(246, 78))],
    [eff("frage", 72, 24, 35, 0), eff("ausruf", 96, 20, 17, 1), eff("herz", 128, 30, 20, 4)])

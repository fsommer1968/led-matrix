"""Ein Hund springt nach den Schneebällen, aber sie zerplatzen ihm im Maul. Verdutzt sucht er den Ball."""
from szene import L, P, R, ball, eff, fig, szene

NAME = "hund_schneeball"
TITEL = "Wo ist der Schneeball?"
MODELL = "Opus 5.5"


def extra(bild, f, leer):
    ball(bild, f, 28, 20, 16, 7, 41, 5)
    ball(bild, f, 92, 20, 16, 7, 41, 5)
    ball(bild, f, 152, 20, 16, 7, 41, 10, 4)


bilder = szene("schneefeld", [
    fig("kind_pink", P(0, 12, **R), P(20, 12, haltung="winkt", **R), P(34, 12, **R), P(84, 12, haltung="winkt", **R), P(98, 12, **R), P(144, 12, haltung="winkt", **R), P(158, 12, **R), P(172, 12, haltung="jubelt", bewegung="wackeln", **R), P(254, 12)),
    fig("hund", P(0, 48, haltung="sitzt", **L), P(36, 48, haltung="geht", bogen=5, **L), P(54, 46, haltung="sitzt", **L), P(62, 46, haltung="geht", **R), P(72, 54, **R), P(80, 48, haltung="sitzt", **L), P(100, 48, haltung="geht", bogen=5, **L), P(118, 46, haltung="sitzt", **L), P(124, 46, haltung="geht", **R), P(132, 52, **L), P(142, 48, haltung="sitzt", **L), P(172, 48, haltung="sitzt", bewegung="wackeln", **L), P(188, 48, haltung="geht", **L), P(214, 24, haltung="sitzt", **L), P(254, 24))],
    [eff("frage", 56, 22, 52, 1), eff("frage", 120, 20, 52, 1), eff("ausruf", 172, 14, 52, 1), eff("herz", 216, 32, 18, 3)], extra=extra)

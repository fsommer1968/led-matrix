"""Das Kind schleicht zu den Geschenken, hebt eins nach dem anderen hoch, schüttelt und lauscht. Beim dritten steht plötzlich Mama in der Tür – schnell zurückgestellt und unschuldig gepfiffen."""
from szene import L, P, R, eff, fig, szene

NAME = "geschenk_schuetteln"
TITEL = "Nur mal schütteln"
MODELL = "Opus 5.5"

W = dict(bewegung="wackeln")


def g(x, t):
    """Geschenk bei x, ab t angehoben und geschüttelt."""
    return fig("paket", P(0, x), P(t, x), P(t + 6, x, y=8, **W), P(t + 24, x, y=8), P(t + 30, x), P(240, x))


bilder = szene("kammer", [
    fig("tannenbaum", P(0, 32), P(240, 32)),
    g(24, 40), g(40, 90),
    fig("geschenk", P(0, 50), P(140, 50), P(146, 50, y=10, **W), P(158, 50, y=10), P(162, 50), P(240, 50)),
    fig("kind_rot", P(0, -6), P(30, 20), P(46, 20), P(50, 20, haltung="jubelt"), P(66, 20), P(80, 36), P(96, 36), P(100, 36, haltung="jubelt"), P(116, 36),
        P(134, 45), P(146, 45, haltung="jubelt"), P(160, 45), P(162, 44, **L), P(178, 44, **L), P(184, 44, haltung="winkt", **L), P(240, 44, haltung="winkt", **L)),
    fig("mama", P(150, 70, **L), P(160, 59, **L), P(240, 59, **L))],
    [eff("frage", 66, 18, 20, 0), eff("frage", 114, 18, 36, 0), eff("ausruf", 158, 14, 45, 0),
     eff("note", 172, 26, 41, 1), eff("note", 196, 26, 41, 1), eff("frage", 190, 30, 59, 0)],
    ende=240)

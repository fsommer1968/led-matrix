"""Der Hund zieht den leeren Schlitten brav den ganzen Hang hinauf, während das Kind unten wartet. Oben springt er aber selbst hinein und saust allein an dem verdutzten Kind vorbei hinunter."""
from szene import P, R, L, eff, fig, szene

NAME = "hund_rodelt"
TITEL = "Der rodelnde Hund"
MODELL = "Opus 5.5"

HANG, KANTE = (60, 75, 130), (200, 215, 240)
LOS, OBEN, SPRUNG, UNTEN, KX = 20, 110, 124, 150, 60


def hoehe(x):
    """Oberkante des Hangs an Spalte x: oben links, unten rechts flach."""
    return 13 if x >= 40 else round(5 + 8 * x / 40)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, (4, 6, 30))
        for sx, sy in ((30, 2), (44, 1), (20, 0)):
            b.setze(sx, sy, (150, 150, 190))
        for x in range(64):
            y = hoehe(x)
            b.rechteck(x, y, 1, 16 - y, HANG)
            b.setze(x, y, KANTE)


def weg(t0, t1, x0, x1, n=5, **k):
    """Punkte entlang des Hangs, y folgt der Oberkante."""
    return [P(round(t0 + (t1 - t0) * i / n), round(x0 + (x1 - x0) * i / n),
              y=hoehe(round(x0 + (x1 - x0) * i / n)), **k) for i in range(n + 1)]


bilder = szene("kammer", [
    fig("schlitten", *weg(0, LOS, 55, 46, 2, **L), *weg(LOS + 1, OBEN, 46, 18, **L),
        *weg(SPRUNG, UNTEN, 14, 46, **R), P(240, 46, y=13, **R)),
    fig("hund", *weg(0, LOS, 44, 35, 2, **L), *weg(LOS + 1, OBEN, 35, 8, **L), P(OBEN + 6, 8, y=hoehe(8), haltung="sitzt", **R),
        P(SPRUNG - 6, 8, y=hoehe(8), haltung="sitzt", bogen=3, **R), *weg(SPRUNG, UNTEN, 14, 46, haltung="sitzt", **R),
        P(240, 46, y=10, haltung="sitzt", **R)),
    fig("kind_gelb", P(0, KX, **L), P(UNTEN, KX, **L), P(UNTEN + 30, KX, haltung="winkt", **L), P(240, KX, haltung="winkt", **L))],
    [eff("ausruf", OBEN + 2, 14, 10, 0), eff("frage", UNTEN + 2, 26, KX, 0), eff("herz", UNTEN + 36, 40, 46, 0)],
    ende=240, hinten=hinten)

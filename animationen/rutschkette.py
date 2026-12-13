"""Der Eisbär rutscht vergnügt auf dem Bauch den verschneiten Hang hinunter. Zwei Pinguine machen es ihm nach, landen einer nach dem anderen auf seinem Rücken und bilden einen wackeligen Turm."""
from szene import P, R, L, eff, fig, szene

NAME = "rutschkette"
TITEL = "Die Rutschpartie"
MODELL = "Opus 5.5"

HANG, KANTE = (60, 75, 130), (200, 215, 240)
BAER, P1, P2, STEHT = 30, 90, 130, 186


def hoehe(x):
    """Oberkante des Hangs an Spalte x: oben links, unten rechts flach."""
    return 13 if x >= 40 else round(4 + 9 * x / 40)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, (4, 6, 30))
        for sx, sy in ((30, 2), (44, 5), (58, 2)):
            b.setze(sx, sy, (150, 150, 190))
        for x in range(64):
            y = hoehe(x)
            b.rechteck(x, y, 1, 16 - y, HANG)
            b.setze(x, y, KANTE)


def rutsch(t0, x0, x1, y_ende, haltung, name):
    """Vom Hangkopf hinunter bis x1; unterwegs folgt y dem Hang."""
    p = [P(t0 - 20, -10, y=hoehe(0), **R), P(t0, 4, y=hoehe(4) + 1, haltung=haltung, **R)]
    for k, x in enumerate((14, 26, 38)):
        p.append(P(t0 + 6 * (k + 1), x, y=hoehe(x) + 1, haltung=haltung, **R))
    p.append(P(t0 + 24, x1, y=y_ende, haltung=haltung, **R))
    return p


bilder = szene("kammer", [
    fig("eisbaer", *rutsch(BAER, 4, 48, 13, "liegt", "eisbaer"), P(STEHT - 30, 48, y=13, haltung="liegt", **R),
        P(STEHT, 48, y=13, haltung="liegt", bewegung="wackeln", **R), P(STEHT + 10, 48, y=13, haltung="liegt", **R),
        P(240, 48, y=13, haltung="liegt", **R)),
    fig("pinguin", *rutsch(P1, 4, 49, 9, "rutscht", "pinguin"), P(STEHT, 49, y=9, haltung="rutscht", **R),
        P(STEHT + 10, 49, y=9, haltung="rutscht", bewegung="wackeln", **R), P(240, 49, y=9, haltung="rutscht", **R)),
    fig("pinguin", *rutsch(P2, 4, 49, 5, "rutscht", "pinguin"), P(STEHT, 49, y=5, haltung="rutscht", **R),
        P(STEHT + 10, 49, y=5, haltung="rutscht", bewegung="wackeln", **R), P(240, 49, y=5, haltung="rutscht", **R))],
    [eff("ausruf", P1 + 24, 14, 58, 6), eff("frage", P2 + 26, 22, 58, 6), eff("note", STEHT, 26, 40, 2),
     eff("herz", 200, 34, 58, 0)],
    ende=240, hinten=hinten)

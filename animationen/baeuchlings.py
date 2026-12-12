"""Ein Eisbär legt sich oben am Hang auf den Bauch und rutscht hinunter. Die Pinguine schauen zu – und rutschen einer nach dem anderen hinterher."""
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "baeuchlings"
TITEL = "Bäuchlings"
MODELL = "Opus 5.5"

BAER, PING = 30, 110


def hang(x):
    return 6 + round(7 * min(max(x, 0), 54) / 54)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, (110, 150, 210))
        for x in range(64):
            y = hang(x)
            b.rechteck(x, y, 1, 16 - y, (200, 215, 240))
            b.setze(x, y, (240, 245, 255))


def rutsch(t0, name, haltung, x0=4):
    bahn = [P(t, round(zwischen(t, t0, t0 + 50, x0, 50)), y=hang(round(zwischen(t, t0, t0 + 50, x0, 50))) + 1, haltung=haltung, **R) for t in range(t0, t0 + 51, 10)]
    return bahn


bilder = szene("kammer", [
    fig("eisbaer", P(0, -18, y=hang(0), **R), P(BAER - 10, 2, y=hang(2), **R), *rutsch(BAER, "eisbaer", "liegt", 2), P(BAER + 60, 48, y=hang(48), **R), P(240, 48, y=hang(48), **L)),
    *[fig("pinguin", P(0, 4 + 7 * k, y=hang(4 + 7 * k), **R), P(PING + 24 * k - 1, 4 + 7 * k, y=hang(4 + 7 * k), haltung="jubelt"), *rutsch(PING + 24 * k, "pinguin", "rutscht", 4 + 7 * k), P(PING + 24 * k + 60, 40 - 8 * k, y=hang(40 - 8 * k), haltung="jubelt"), P(240, 40 - 8 * k, y=hang(40 - 8 * k), haltung="jubelt")) for k in range(3)]],
    [eff("frage", BAER + 20, 30, 14, 0), eff("stern", PING + 50, 20, 50, 4), eff("herz", 200, 30, 48, 0)],
    ende=240, hinten=hinten)

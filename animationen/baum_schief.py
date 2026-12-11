"""Der Christbaum steht schief. Opa drückt, der Baum kippt zur anderen Seite, dann wieder zurück – am Ende hält ihn eine Schnur an der Wand."""
import math

from szene import L, P, R, eff, fig, gestalt, szene, zwischen

NAME = "baum_schief"
TITEL = "Der Baum steht schief"
MODELL = "Opus 5.5"

PUNKTE = [(0, -5), (58, -5), (70, 6), (128, 6), (140, -5), (186, -5), (198, 1), (206, -1), (212, 0), (254, 0)]
ZEILEN, FARBEN = gestalt("tannenbaum")


def neigung(f):
    i = max(k for k, p in enumerate(PUNKTE) if p[0] <= f)
    a, b = PUNKTE[i], PUNKTE[min(i + 1, len(PUNKTE) - 1)]
    return zwischen(f, a[0], b[0], a[1], b[1]) if b[0] > a[0] else a[1]


def schief(r, f):
    return round(neigung(f) * (11 - r) / 11 * 1.4)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(30, 13, 5, 1, (150, 20, 20))
        for r, zeile in enumerate(ZEILEN):
            b.figur(27 + schief(r, f), 1 + r, [zeile], FARBEN)
        for k, (r, dx) in enumerate(((4, 5), (6, 3), (7, 7), (9, 2), (9, 6))):
            b.setze(27 + dx + schief(r, f), 1 + r, ((255, 0, 0), (255, 210, 0), (0, 120, 255), (255, 0, 200))[(f // 4 + k) % 4])
        if f >= 176:                            # die Schnur
            b.linie(33 + schief(0, f), 2, 63, 1, (190, 190, 205))
            b.rechteck(62, 0, 2, 3, (130, 130, 145))


bilder = szene("kammer", [
    fig("opa", P(0, 14, **R), P(28, 14, **L), P(46, 22, **R), P(58, 22, **R), P(70, 28, **R), P(84, 28, **R), P(112, 52, **R), P(118, 45, **L), P(128, 45, **L), P(140, 37, **L), P(152, 37, **R), P(164, 56, **R), P(176, 56, bewegung="wackeln", **R), P(200, 56, **L), P(254, 56)),
    fig("kind_pink", P(0, 6, **R), P(60, 6, **R), P(204, 8, **R), P(208, 8, haltung="jubelt", bewegung="huepfen", **R), P(254, 8)),
    fig("kind_rot", P(206, -6, **R), P(222, 17, haltung="jubelt", bewegung="huepfen", **R), P(254, 17))],
    [eff("frage", 8, 24, 17, 1), eff("ausruf", 78, 18, 10, 2), eff("ausruf", 144, 18, 10, 2), eff("funken", 214, 34, 32, 3), eff("herz", 224, 28, 48, 4)], hinten=hinten)

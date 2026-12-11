"""Nachts ist im Puppenhaus der Mäuse in jedem Zimmer Licht. Schleicht der Kater vorbei, wird es auf einen Schlag dunkel."""
from szene import L, P, R, eff, fig, szene

NAME = "puppenhaus"
TITEL = "Das Puppenhaus"
MODELL = "Opus 5.5"

ZIMMER = [(12, 6), (21, 6), (12, 11), (21, 11)]
AN = [14, 26, 38, 50]
DUNKEL, HELL = 84, 190
AUGEN = (112, 178)


def hinten(bild, f, leer):
    for b in (bild, leer):
        for k in range(4):                      # Dach
            b.rechteck(9 + 2 * (3 - k) - 2, 1 + k, 18 - 4 * (3 - k) + 4 + 4, 1, (200, 30, 90))
        b.rechteck(9, 5, 22, 9, (90, 50, 110))
    for n, (x, y) in enumerate(ZIMMER):
        an = (AN[n] <= f < DUNKEL) or f >= HELL + n * 4
        bild.rechteck(x, y, 7, 3, (255, 205, 90) if an else (14, 6, 20))
        if an:                                  # eine Maus im Zimmer
            t = f // 8 + n
            dx = (0, 1, 2, 3, 4, 3, 2, 1)[t % 8] if n in (0, 3) else 2
            dy = t % 2 if n == 1 else 0
            bild.rechteck(x + dx, y + 1 - dy, 3, 2, (105, 105, 120))
            bild.setze(x + dx, y + 1 - dy, (255, 120, 160))
            bild.setze(x + dx + 2, y + 1 - dy, (40, 40, 50))
        elif AUGEN[0] <= f < AUGEN[1] and f % 40 > 4:
            bild.setze(x + 2, y + 1, (255, 255, 160))
            bild.setze(x + 4, y + 1, (255, 255, 160))


bilder = szene("kammer", [
    fig("kater", P(DUNKEL - 24, 72, **L), P(DUNKEL + 8, 50, **L), P(DUNKEL + 20, 40, **L), P(124, 40, haltung="sitzt", **L), P(156, 40, **R), P(HELL - 4, 74, **R)),
    fig("kater", P(216, 72, **L), P(232, 58, haltung="sitzt", **L), P(250, 58))],
    [eff("note", 56, 24, 34, 1), eff("ausruf", DUNKEL - 8, 14, 20, 0), eff("frage", 128, 22, 44, 1), eff("note", HELL + 16, 26, 34, 1), eff("ausruf", 234, 16, 58, 1)], ende=250, hinten=hinten)

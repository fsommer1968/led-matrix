"""Ein Kind wartet am Fenster aufs Christkind und schläft dabei ein. Genau da fliegt der Schlitten vorbei."""
from basis import WEISS
from szene import L, P, R, eff, fig, gestalt, schnarchen, szene, zwischen

NAME = "warten_aufs_christkind"
TITEL = "Warten am Fenster"
MODELL = "Opus 5.5"

RAHMEN, NACHT = (140, 70, 18), (0, 4, 40)
X0, X1, Y0, Y1 = 14, 44, 0, 8


def fenster(b):
    b.rechteck(X0 - 1, Y0, X1 - X0 + 3, Y1 + 1, RAHMEN)
    b.rechteck(X0, Y0, X1 - X0 + 1, Y1, NACHT)
    for x, y in ((17, 2), (23, 5), (31, 1), (38, 4), (42, 2), (27, 6)):
        b.setze(x, y, (200, 200, 170))


def hinten(bild, f, leer):
    for b in (bild, leer):
        fenster(b)
    if 138 <= f < 206:                          # der Schlitten draußen
        z, farben = gestalt("weihnachtsschlitten")
        x0 = round(zwischen(f, 138, 206, X0 - 24, X1 + 6))
        y0 = -2 + (f // 8 % 2)
        for dy, zeile in enumerate(z):
            for dx, c in enumerate(zeile):
                if c != "." and X0 <= x0 + dx <= X1 and Y0 <= y0 + dy < Y1:
                    bild.setze(x0 + dx, y0 + dy, farben[c])
        for k in range(5):
            gx = x0 - 2 - k * 3
            if X0 <= gx <= X1 and (f // 2 + k) % 3 == 0:
                bild.setze(gx, 3 + (k * 2 + f // 4) % 4, (255, 210, 80))
    for b in (bild, leer):
        b.rechteck(X0, 4, 0, 0, RAHMEN)
        b.rechteck((X0 + X1) // 2, Y0, 1, Y1, RAHMEN)
        b.rechteck(X0 - 3, Y1, X1 - X0 + 7, 1, (200, 110, 40))


def extra(bild, f, leer):
    if 112 <= f < 216:                          # schläft auf dem Fensterbrett
        z, farben = gestalt("kind_rot", liegend=True)
        bild.figur(34, Y1 - len(z), z, farben)
        schnarchen(bild, f, 48, 5)


bilder = szene("kammer", [
    fig("kind_rot", P(2, 70, **L), P(26, 44, **L), P(46, 44, **L), P(56, 52, **R), P(64, 52, **R), P(74, 40, **L), P(96, 40, **L), P(108, 40, y=11, **L), P(112, 40, y=8, **L)),
    fig("kind_rot", P(216, 48, y=13, **L), P(226, 48, **R), P(232, 50, haltung="jubelt", bewegung="huepfen", **R), P(254, 50)),
    fig("geschenk", P(204, 57), P(254, 57))],
    [eff("frage", 30, 16, 44, 0), eff("frage", 78, 18, 40, 0), eff("funken", 200, 20, 57, 6), eff("ausruf", 218, 14, 48, 1), eff("herz", 232, 20, 44, 5)], hinten=hinten, extra=extra)

"""Das Kind bastelt mit Glitzer, und es staubt ordentlich. Danach glitzern die Katze, der Hund und am Ende sogar Opa."""
from basis import BUNT
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "glitzer"
TITEL = "Glitzer überall"
MODELL = "Opus 5.5"

KATZE, HUND, OPA = 60, 110, 160
TISCH = (120, 72, 36)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(4, 10, 18, 1, TISCH)
        b.rechteck(5, 11, 1, 3, TISCH)
        b.rechteck(20, 11, 1, 3, TISCH)
        b.rechteck(10, 8, 7, 2, (240, 240, 245))


def funkeln(bild, f, x, y0, n=6):
    for k in range(n):
        if (f // 3 + k) % 3:
            bild.setze(x - 4 + (k * 5) % 9, y0 + (k * 3) % 6, BUNT[(k + f // 4) % len(BUNT)])


def extra(bild, f, leer):
    funkeln(bild, f, 13, 4, 8)
    if f >= KATZE + 10:
        funkeln(bild, f, round(zwischen(f, KATZE, KATZE + 30, 30, 34)), 7)
    if f >= HUND + 10:
        funkeln(bild, f, round(zwischen(f, HUND, HUND + 30, 26, 46)), 7)
    if f >= OPA + 10:
        funkeln(bild, f, round(zwischen(f, OPA, OPA + 30, 20, 56)), 4)


bilder = szene("kammer", [
    fig("kind_pink", P(0, 22, **L), P(OPA + 40, 22, **L), P(OPA + 44, 22, haltung="jubelt"), P(240, 22, haltung="jubelt")),
    fig("katze", P(KATZE - 30, 10, **R), P(KATZE, 30, **R), P(KATZE + 30, 34, **R), P(KATZE + 34, 34, haltung="sitzt", **R), P(240, 34, haltung="sitzt", **R)),
    fig("hund", P(HUND - 10, 18, **R), P(HUND, 26, **R), P(HUND + 30, 46, **R), P(HUND + 34, 46, haltung="sitzt", **R), P(240, 46, haltung="sitzt", **R)),
    fig("opa", P(OPA - 10, 14, **R), P(OPA, 20, **R), P(OPA + 30, 56, **R), P(OPA + 34, 56, bewegung="wackeln", **L), P(240, 56, **L))],
    [eff("funken", 10, 40, 13, 4), eff("frage", KATZE + 32, 24, 34, 3), eff("frage", HUND + 32, 24, 46, 3), eff("ausruf", OPA + 34, 16, 56, 0), eff("herz", OPA + 50, 30, 22, 0)],
    ende=240, hinten=hinten, extra=extra)

"""Zwei Engel warten an der Haltestelle auf einer Wolke und schauen immer wieder in die Ferne. Endlich kommt der Wolkenbus angeschwebt, sie steigen ein, und er gleitet davon."""
from szene import P, R, L, eff, fig, szene
from _winterbild import winterhimmel

NAME = "wolkenbus"
TITEL = "Der Wolkenbus"
MODELL = "Opus 5.5"

HAELT, FAEHRT = 110, 150
WOLKE, FENSTER = (240, 242, 250), (255, 210, 90)


def bus_x(f):
    if f < HAELT:
        return 70 - (f - 40) * 0.6 if f >= 40 else 99
    if f < FAEHRT:
        return 28
    return 28 - (f - FAEHRT) * 0.7


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=16)
        b.rechteck(4, 11, 20, 2, WOLKE)                 # Haltestellen-Wolke
        b.rechteck(6, 10, 14, 1, WOLKE)
        b.rechteck(5, 3, 1, 8, (160, 160, 170))         # Schild
        b.rechteck(3, 1, 5, 3, (255, 210, 0))
        b.rechteck(5, 2, 1, 1, (40, 120, 60))


def extra(bild, f, leer):
    x = round(bus_x(f))
    if x > 66:
        return
    bild.rechteck(x, 4, 22, 6, WOLKE)
    bild.rechteck(x + 2, 3, 18, 1, WOLKE)
    bild.rechteck(x + 1, 10, 20, 1, WOLKE)
    for k in range(4):
        bild.rechteck(x + 3 + k * 5, 5, 3, 2, FENSTER)


bilder = szene("kammer", [
    fig("engel", P(0, 12, y=9, **R), P(60, 12, y=9, **R), P(62, 12, y=9, haltung="singt", **R), P(90, 12, y=9, **R), P(HAELT + 10, 12, y=9, **R), P(HAELT + 20, 30, y=7, **R)),
    fig("engel", P(0, 19, y=9, **R), P(HAELT + 15, 19, y=9, **R), P(HAELT + 25, 34, y=7, **R))],
    [eff("frage", 30, 25, 15, 1), eff("ausruf", 70, 15, 19, 1), eff("herz", FAEHRT + 10, 40, 14, 2)],
    ende=240, hinten=hinten, extra=extra)

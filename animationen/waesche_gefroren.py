"""Die Wäsche auf der Leine ist steif gefroren. Mama stellt Hose und Hemd in den Schnee, sie bleiben stehen wie ein kleiner Mann – und der Hund bellt ihn an."""
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "waesche_gefroren"
TITEL = "Die gefrorene Wäsche"
MODELL = "Opus 5.5"

HEMD_AB, HOSE_AB, HUND = 50, 90, 140
HEMD = ["hh.hh", "hhhhh", "h.h.h", "..h..", "..h.."]
HEMD = ["hhhhhhh", "hhhhhhh", ".hhhhh.", ".hhhhh.", ".hhhhh."]
HOSE = ["ppppp", "ppppp", "pp.pp", "pp.pp", "pp.pp"]
FARBEN = {"h": (60, 130, 230), "p": (70, 70, 100), "r": (230, 240, 255)}


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.linie(2, 2, 61, 2, (170, 170, 185))
        b.rechteck(1, 1, 1, 13, (110, 70, 34))
        b.rechteck(62, 1, 1, 13, (110, 70, 34))
        b.rechteck(46, 3, 3, 4, (220, 30, 40))          # Socke bleibt hängen
        b.rechteck(48, 6, 2, 1, (220, 30, 40))


def reif(bild, x, y, zeilen):
    bild.figur(x, y, zeilen, FARBEN)
    for k in range(3):
        bild.setze(x + 1 + 2 * k, y + k % 2, FARBEN["r"])


def extra(bild, f, leer):
    if f < HEMD_AB:
        reif(bild, 12, 3, HEMD)
    else:
        p = zwischen(f, HEMD_AB, HEMD_AB + 16, 0, 1)
        reif(bild, round(12 + 16 * p), round(3 + (4 if f >= HOSE_AB + 16 else 1) * p + (3 if f >= HOSE_AB + 16 else 0) * 0), HEMD)
    if f < HOSE_AB:
        reif(bild, 30, 3, HOSE)
    else:
        p = zwischen(f, HOSE_AB, HOSE_AB + 16, 0, 1)
        reif(bild, 30 - round(1 * p), round(3 + 6 * p), HOSE)
    if HUND + 30 <= f and f % 12 < 6:                   # Wuff!
        bild.setze(43, 7, (255, 255, 255))
        bild.setze(44, 6, (255, 255, 255))


bilder = szene("schneefeld", [
    fig("mama", P(0, -6, **R), P(HEMD_AB - 6, 14, **R), P(HEMD_AB + 16, 24, **R), P(HOSE_AB - 6, 30, **R), P(HOSE_AB + 20, 22, **L), P(HUND, 20, **L), P(HUND + 40, 20, bewegung="wackeln", **R), P(240, 20, **R)),
    fig("hund", P(HUND, 72, **L), P(HUND + 24, 50, **L), P(HUND + 28, 50, haltung="steht", bewegung="huepfen", **L), P(HUND + 70, 50, **L), P(HUND + 74, 50, haltung="sitzt", **L), P(240, 50, haltung="sitzt", **L))],
    [eff("frage", HEMD_AB + 20, 30, 28, 0), eff("ausruf", HUND + 26, 14, 50, 0), eff("frage", HUND + 60, 30, 50, 0), eff("herz", HUND + 80, 30, 20, 0)],
    ende=240, hinten=hinten, extra=extra)

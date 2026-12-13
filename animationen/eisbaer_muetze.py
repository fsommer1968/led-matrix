"""Auf dem Eis liegt eine rote Weihnachtsmannmütze. Der Eisbär schnuppert daran, setzt sie auf und stolziert stolz davon – das Eisbärkind will auch eine."""
from basis import WEISS
from szene import L, P, R, eff, fig, szene
from _pfad import pfad

NAME = "eisbaer_muetze"
TITEL = "Der Eisbär mit Mütze"
MODELL = "Opus 5.5"

FUND, AUF = 60, 96
BAER = [(0, -12, 0), (FUND - 10, 24, 0), (AUF, 24, 0), (AUF + 30, 24, 0), (200, 58, 0), (240, 80, 0)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 12, (120, 170, 225))
        b.rechteck(0, 12, 64, 4, (225, 235, 250))
        b.rechteck(0, 12, 64, 1, WEISS)


def muetze(bild, x, y):
    bild.rechteck(x, y + 2, 5, 1, WEISS)
    bild.rechteck(x, y + 1, 4, 1, (220, 20, 30))
    bild.rechteck(x + 1, y, 2, 1, (220, 20, 30))
    bild.setze(x + 3, y - 1, (220, 20, 30))
    bild.setze(x + 4, y - 1, WEISS)


def extra(bild, f, leer):
    if f < AUF:
        muetze(bild, 34, 9)
    else:
        x, _ = pfad(f, BAER)
        muetze(bild, round(x) + 2, 3)


bilder = szene("kammer", [
    fig("eisbaer_gross", *[P(t, x, y=12, **R) for t, x, _ in BAER[:2]], P(FUND, 24, y=12, haltung="schnuppert", **R), P(AUF - 6, 24, y=12, haltung="duckt", **R),
        *[P(t, x, y=12, **R) for t, x, _ in BAER[2:]]),
    fig("baerchen", P(AUF + 20, -8, y=12, **R), P(AUF + 60, 10, y=12, **R), P(AUF + 70, 10, y=12, haltung="sitzt", **R), P(200, 14, y=12, **R), P(240, 40, y=12, **R))],
    [eff("frage", FUND + 4, 24, 28, 0), eff("stern", AUF + 4, 20, 30, 1), eff("herz", AUF + 20, 30, 24, 0), eff("frage", AUF + 74, 30, 10, 3)],
    ende=240, hinten=hinten, extra=extra)

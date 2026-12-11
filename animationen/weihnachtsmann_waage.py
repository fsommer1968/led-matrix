"""Der Weihnachtsmann steigt auf die Waage und erschrickt. Dabei steht hinter ihm ein Wichtel mit drauf – da darf es doch noch ein Keks sein."""
import math

from basis import ROT, WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "weihnachtsmann_waage"
TITEL = "Auf der Waage"
MODELL = "Opus 5.5"


def zeiger(f):
    """0 = leer … 1 = ganz am Anschlag."""
    if f < 46:
        return 0
    if f < 64:
        return zwischen(f, 46, 54, 0, 0.45)
    if f < 112:
        return 0.95 + 0.05 * math.sin(f * 2)
    if f < 172:
        return 0.16
    return zwischen(f, 172, 178, 0.16, 0)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(30, 13, 17, 1, (150, 160, 185))
        b.rechteck(47, 10, 1, 4, (110, 118, 140))
        b.rechteck(3, 10, 12, 1, (160, 80, 20))
        b.rechteck(4, 11, 1, 3, (120, 58, 12))
        b.rechteck(13, 11, 1, 3, (120, 58, 12))
    z = zeiger(f)
    for b in (bild, leer):
        b.kreis(54, 6, 5, (235, 238, 245))
        for k in (1, 4, 7):                     # Skala: grün bis rot
            w = math.pi * (1 - k / 8)
            b.setze(54 + 4.4 * math.cos(w), 6 - 4.4 * math.sin(w), (0, 170, 60) if k < 4 else (255, 170, 0) if k < 6 else ROT)
    w = math.pi * (1 - z)
    for s in range(5):
        bild.setze(54 + s * 0.9 * math.cos(w), 6 - s * 0.9 * math.sin(w), (10, 10, 30))
    for k in range(4 if f < 196 else 3):        # Kekse
        bild.rechteck(5 + 2 * k, 9, 1, 1, (255, 140, 40))
    if f >= 196:
        bild.rechteck(26, 4, 3, 3, (255, 140, 40)) if f < 226 else bild.rechteck(26, 5, 2, 2, (255, 140, 40))


bilder = szene("kammer", [
    fig("wichtel", P(52, 72, **L), P(62, 46, y=13, **L), P(64, 43, y=12, **L), P(112, 43, y=12, haltung="jubelt", bewegung="huepfen", **L), P(152, 43, y=12, **L), P(168, 43, y=12, **R), P(188, 72, **R)),
    fig("weihnachtsmann", P(4, -8, **R), P(38, 24, **R), P(46, 36, y=12, **R), P(112, 36, y=12, **L), P(132, 21, y=13, **L), P(152, 21, **R), P(204, 21, haltung="jubelt", **R), P(228, 21, **R), P(244, 21))],
    [eff("ausruf", 66, 20, 28, 1), eff("frage", 90, 18, 28, 0), eff("ausruf", 156, 16, 30, 0), eff("herz", 206, 30, 34, 4), eff("note", 120, 24, 43, 1)], ende=244, hinten=hinten)

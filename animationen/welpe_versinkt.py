"""Der Welpe nimmt Anlauf und springt mitten in den großen Schneehaufen. Er verschwindet ganz – nur der Schwanz wedelt noch heraus, bis er prustend wieder auftaucht."""
from szene import P, R, L, eff, fig, szene
from _winterbild import winterhimmel

NAME = "welpe_versinkt"
TITEL = "Der Welpe im Schneehaufen"
MODELL = "Opus 5.5"

SPRUNG, RAUS = 80, 170


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
        for x0, y0, w in ((28, 9, 16), (31, 7, 10), (34, 6, 4)):
            b.rechteck(x0, y0, w, 13 - y0, (240, 245, 255))


def extra(bild, f, leer):
    if SPRUNG + 6 <= f < RAUS:
        w = (f // 4) % 2
        bild.setze(36 + w, 5, (235, 200, 150))          # Schwanz wedelt
        bild.setze(36, 6, (235, 200, 150))
    if SPRUNG <= f < SPRUNG + 12:
        for k in range(6):
            bild.setze(30 + k * 2, 6 - (f - SPRUNG) // 3 + k % 2, (240, 245, 255))


bilder = szene("kammer", [
    fig("welpe", P(0, -6, **R), P(SPRUNG - 15, 18, **R), P(SPRUNG, 35, y=8, bogen=4, **R), P(SPRUNG + 1, 35, y=8, **R)),
    fig("welpe", P(RAUS, 38, y=8, **R), P(RAUS + 15, 50, bogen=3, **R), P(RAUS + 20, 50, haltung="hechelt", **R), P(240, 50, haltung="hechelt", **R)),
    fig("kind_rot", P(0, 70, **L), P(60, 56, **L), P(RAUS + 20, 56, **L), P(RAUS + 25, 56, haltung="jubelt", **L), P(240, 56, haltung="jubelt", **L))],
    [eff("frage", SPRUNG + 20, 40, 52, 0), eff("stern", RAUS, 10, 38, 4), eff("herz", 205, 30, 53, 2)],
    ende=240, hinten=hinten, extra=extra)

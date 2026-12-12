"""Beim Eisangeln biegt sich die Rute: Etwas Großes hat angebissen! Der Opa zieht und zieht – heraus kommt ein alter Stiefel, und darin zappelt ein Fisch."""
from szene import L, P, R, eff, fig, szene, zwischen
from _winterbild import winterhimmel

NAME = "angel_stiefel"
TITEL = "Der große Fang"
MODELL = "Opus 5.5"

BISS, RAUS = 60, 130
LOCH = 34


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False)
        b.rechteck(LOCH - 2, 13, 5, 1, (30, 60, 110))


def extra(bild, f, leer):
    zug = BISS <= f < RAUS
    spitze = (LOCH, 4 + (2 if zug and f % 8 < 4 else 1 if zug else 0))
    bild.linie(25, 8, spitze[0], spitze[1], (150, 100, 50))
    if f < RAUS:
        bild.linie(spitze[0], spitze[1], LOCH, 13, (200, 200, 210))
    else:
        y = round(zwischen(f, RAUS, RAUS + 12, 13, 6))
        bild.linie(spitze[0], spitze[1], LOCH, y, (200, 200, 210))
        bild.rechteck(LOCH - 1, y, 3, 4, (90, 60, 30))     # der Stiefel
        bild.rechteck(LOCH - 1, y + 3, 5, 2, (90, 60, 30))
        if f >= RAUS + 20:
            dy = (f // 4) % 2
            bild.rechteck(LOCH - 1, y - 2 + dy, 3, 2, (230, 140, 40))  # Fisch schaut heraus
            bild.setze(LOCH, y - 2 + dy, (0, 0, 0))


bilder = szene("kammer", [
    fig("opa", P(0, -4, **R), P(30, 22, **R), P(BISS, 22, **R), P(BISS + 4, 22, bewegung="wackeln", **R), P(RAUS, 20, bewegung="wackeln", **R), P(RAUS + 10, 22, **R), P(240, 22, **R)),
    fig("kind_rot", P(0, -14, **R), P(BISS + 10, 10, **R), P(BISS + 14, 10, haltung="jubelt", bewegung="huepfen"), P(RAUS + 16, 10, haltung="jubelt"), P(RAUS + 40, 10, **R), P(240, 10, haltung="jubelt"))],
    [eff("ausruf", BISS + 2, 16, 22, 0), eff("frage", RAUS + 14, 20, 22, 0), eff("stern", RAUS + 22, 20, 36, 2), eff("herz", RAUS + 50, 30, 10, 0)],
    ende=240, hinten=hinten, extra=extra)

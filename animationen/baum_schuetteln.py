"""Das Kind entdeckt einen schwer verschneiten Baum und schüttelt am Stamm. Der ganze Schnee fällt herunter – genau auf Papa, der darunter steht."""
from szene import P, R, L, eff, fig, szene
from _winterbild import winterhimmel

NAME = "baum_schuetteln"
TITEL = "Der verschneite Baum"
MODELL = "Opus 5.5"

RUETTELN, FALL = 90, 105


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
        b.rechteck(31, 4, 2, 9, (100, 60, 30))          # Stamm
        b.linie(32, 6, 25, 2, (100, 60, 30))
        b.linie(32, 6, 40, 1, (100, 60, 30))
    if f < FALL:
        s = (f // 2) % 2 if f >= RUETTELN else 0
        for x0, y0, w in ((22 + s, 1, 9), (34 - s, 0, 9), (27, 3, 10)):
            bild.rechteck(x0, y0, w, 2, (240, 245, 255))


def extra(bild, f, leer):
    u = f - FALL
    if 0 <= u < 16:
        for k in range(14):
            bild.setze(22 + (k * 5) % 20, 2 + u // 2 + k % 4, (240, 245, 255))


bilder = szene("kammer", [
    fig("schneekind", P(0, 70, **L), P(40, 38, **L), P(80, 38, haltung="schaut", **L), P(FALL + 15, 38, haltung="schaut", **L), P(240, 38, haltung="schaut", **L)),
    fig("opa", P(0, -4, **R), P(50, 30, **R), P(FALL + 2, 30, **R)),
    fig("schneekind", P(FALL + 2, 30, haltung="verschneit", **R), P(FALL + 50, 30, haltung="verschneit", **R), P(FALL + 70, 20, haltung="verschneit_geht", **L), P(240, 20, haltung="verschneit", **R))],
    [eff("ausruf", FALL, 20, 30, 0), eff("frage", FALL + 30, 30, 30, 0)], ende=240, hinten=hinten, extra=extra)

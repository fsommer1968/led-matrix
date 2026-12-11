"""Ein Glücksschwein findet ein Kleeblatt. Es hüpft vor Freude, und dann regnet es Kleeblätter."""
from szene import P, R, eff, fig, szene

NAME = "szene_glueckskleeblatt"
TITEL = "Es regnet Glücksklee"
MODELL = "Opus 5.5"


KLEE = ["x.x", ".x.", "x.x"]


def extra(bild, f, leer):
    if f >= 120:
        for k in range(9):
            t0 = 120 + k * 9
            u = f - t0
            if u >= 0:
                y = min(u // 2 - 3, 11)
                xx = (k * 23 + 5) % 58 + 2
                for dy, z in enumerate(KLEE):
                    for dx, c in enumerate(z):
                        if c == "x" and bild.hole(xx + dx, y + dy) == leer.hole(xx + dx, y + dy):
                            bild.setze(xx + dx, y + dy, (0, 220, 60))

bilder = szene("schneefeld", [
    fig("kleeblatt", P(0, 42), P(254, 42)),
    fig("schwein", P(0, -10), P(45, 14, **R), P(75, 14), P(100, 30, **R), P(118, 30, bewegung="huepfen", **R), P(254, 30))],
    [eff("funken", 20, 40, 42, 8), eff("ausruf", 46, 26, 24, 1), eff("herz", 104, 40, 40, 4)], wetter="sternschnuppen", extra=extra)

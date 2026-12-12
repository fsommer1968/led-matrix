"""Ein Kind lernt Schlittschuhlaufen und schiebt dabei eine Pinguin-Laufhilfe vor sich her. Die Großen flitzen vorbei – doch am Ende überholt das Kind alle."""
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "laufhilfe_pinguin"
TITEL = "Der Laufpinguin"
MODELL = "Opus 5.5"

MUTIG = 150
PINGU = [".kk.", "kwwk", "kwwk", "kwwo", "kwwk", ".kk.", "o..o"]
FP = {"k": (30, 30, 40), "w": (240, 240, 240), "o": (255, 140, 0)}


def kx(f):
    if f < MUTIG:
        return round(zwischen(f, 0, MUTIG, -4, 22)) + (1 if (f // 10) % 2 else 0)
    return round(zwischen(f, MUTIG, MUTIG + 40, 22, 78))


def extra(bild, f, leer):
    x = kx(f)
    bild.figur(x + 4, 5, PINGU, FP)
    bild.linie(x + 2, 8, x + 4, 7, (214, 173, 143))
    if f >= MUTIG:                                      # Tempostriche
        for k in range(3):
            bild.linie(x - 6 - 2 * k, 7 + 2 * k, x - 4 - 2 * k, 7 + 2 * k, (200, 220, 255))


BAHN = [P(t, kx(t), y=12, **R) for t in range(0, MUTIG + 41, 10)] + [P(244, 78, y=12, **R)]
bilder = szene("eis", [
    fig("kind_pink", *BAHN),
    fig("laeufer", P(0, 70, y=12, **L), P(40, -10, y=12, **L), P(90, -10, y=12, **R), P(110, 30, y=12, **R), P(MUTIG + 10, 40, y=12, **R), P(MUTIG + 34, 46, y=12, **R), P(MUTIG + 38, 46, y=12, haltung="steht", bewegung="wackeln", **R), P(244, 46, y=12, haltung="jubelt")),
    fig("laeuferin", P(0, 80, y=12, **L), P(60, -10, y=12, **L), P(100, -12, y=12, **R), P(124, 20, y=12, **R), P(MUTIG + 10, 30, y=12, **R), P(MUTIG + 30, 34, y=12, **R), P(MUTIG + 34, 34, y=12, haltung="steht", bewegung="wackeln", **R), P(244, 34, y=12, haltung="jubelt"))],
    [eff("frage", 60, 24, 10, 0), eff("ausruf", MUTIG, 14, 24, 0), eff("stern", MUTIG + 30, 24, 46, 0), eff("herz", MUTIG + 50, 30, 40, 0)],
    ende=244, extra=extra)

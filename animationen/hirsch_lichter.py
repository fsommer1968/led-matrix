"""Im nächtlichen Wald hängt eine Lichterkette zwischen zwei Tannen. Ein Reh läuft hindurch, verheddert sich – und trägt die bunten Lichter nun stolz im Geweih davon."""
from basis import BUNT
from szene import L, P, R, eff, fig, szene

NAME = "hirsch_lichter"
TITEL = "Das festliche Reh"
MODELL = "Opus 5.5"

DURCH = 90


def rehx(f):
    if f < 40:
        return -14 + f
    if f < DURCH:
        return 26
    return 26 + (f - DURCH) // 4


def extra(bild, f, leer):
    if f < DURCH:
        for k in range(9):                              # Kette zwischen den Tannen
            x = 20 + k * 3
            y = 6 + (1 if k in (3, 4, 5) else 0)
            bild.setze(x, y, BUNT[(k + f // 6) % len(BUNT)])
    else:
        x = rehx(f)
        for k, (dx, dy) in enumerate(((1, 0), (3, -1), (5, 0), (7, 1), (9, 0))):
            bild.setze(x + dx, 1 + dy, BUNT[(k + f // 6) % len(BUNT)])


bilder = szene("wald", [
    fig("tanne", P(0, 16), P(240, 16)), fig("tanne", P(0, 48), P(240, 48)),
    fig("reh", P(0, -14, **R), P(40, 26, **R), P(44, 26, haltung="frisst", **R), P(DURCH - 20, 26, **R), P(DURCH - 16, 26, bewegung="wackeln", **R), P(DURCH, 26, **R), *[P(t, rehx(t), **R) for t in range(DURCH + 20, 241, 30)])],
    [eff("frage", DURCH - 14, 20, 30, 0), eff("stern", DURCH + 4, 24, 32, 1), eff("herz", 150, 30, rehx(150) + 6, 0)],
    ende=240, extra=extra)

"""Ein Husky und ein Dackel ziehen je einen Schlitten um die Wette. Der Husky lässt sich von einem Schneeball ablenken, der Dackel rennt mit wirbelnden Beinchen als Erster durchs Ziel."""
from basis import WEISS
from szene import P, R, eff, fig, szene, zwischen

NAME = "dackelschlitten"
TITEL = "Das Schlittenrennen"
MODELL = "Opus 5.5"

PAUSE, ZIEL = 90, 172
DACKEL = ["k.......", "bbbbbbbk", ".bbbbbbb", ".b.b.b.b"]
FD = {"b": (130, 70, 25), "k": (90, 45, 15)}
HAUT = (214, 173, 143)


def dx(f):
    return round(zwischen(f, 20, ZIEL, -14, 60)) if f < ZIEL + 30 else 60


def schlitten(bild, x, y, muetze):
    bild.rechteck(x, y, 8, 1, (220, 20, 40))
    bild.linie(x, y + 1, x + 8, y + 1, (200, 160, 90))
    bild.rechteck(x + 3, y - 3, 2, 2, HAUT)
    bild.rechteck(x + 3, y - 4, 2, 1, muetze)
    bild.rechteck(x + 2, y - 1, 4, 1, muetze)


def extra(bild, f, leer):
    for y in range(4, 14, 2):                           # die Ziellinie
        bild.setze(58, y, WEISS)
        bild.setze(59, y + 1, WEISS)
    x = dx(f)
    lauf = f < ZIEL and (f // 2) % 2
    zeilen = DACKEL[:3] + ([".b.b.b.b"] if lauf else ["b.b.b.b."])
    bild.figur(x + 10, 10, zeilen, FD)
    bild.linie(x + 8, 11, x + 10, 11, (200, 160, 90))
    schlitten(bild, x, 11, (0, 150, 70))


def hx(f):
    if f < PAUSE:
        return round(zwischen(f, 20, PAUSE, -14, 28))
    if f < PAUSE + 50:
        return 28
    return round(zwischen(f, PAUSE + 50, 240, 28, 50))


bilder = szene("schneefeld", [
    fig("husky", *[P(t, hx(t) + 13, y=9, **R) for t in range(0, PAUSE, 10)], P(PAUSE, 41, y=9, haltung="sitzt", **R), P(PAUSE + 50, 41, y=9, haltung="sitzt", **R), P(PAUSE + 52, 41, y=9, **R), P(240, 63, y=9, **R))],
    [eff("stern", PAUSE - 6, 14, 46, 2), eff("frage", PAUSE + 4, 30, 41, 0), eff("ausruf", ZIEL - 2, 14, 66, 0), eff("konfetti", ZIEL, 40, 58, 0), eff("herz", ZIEL + 10, 30, 64, 4)],
    ende=240, extra=lambda bild, f, leer: (extra(bild, f, leer), schlitten(bild, hx(f), 8, (220, 20, 40))))

"""Statt der Rentiere bringt eine Lieferdrohne die Geschenke, die Rentiere schauen beleidigt weg. Beim vierten Flug ist ihr Akku leer, sie plumpst in den Schnee, und die Rentiere lachen."""
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "paketdrohne"
TITEL = "Die Paketdrohne"
MODELL = "Opus 5.5"

FLUEGE = [16, 56, 96]
LEER = 140
PLATZ = [(42, 10), (47, 10), (44, 7)]
FARBEN = [(220, 30, 40), (40, 90, 255), (255, 200, 0), (0, 180, 80)]


def drohne(bild, f, x, y, led):
    rot = (f // 2) % 2
    for d in ((-4, -3, -2) if rot else (-3,)):
        bild.setze(x + d, y, (170, 170, 185))
    for d in ((2, 3, 4) if rot else (3,)):
        bild.setze(x + d, y, (170, 170, 185))
    bild.rechteck(x - 2, y + 1, 5, 1, (70, 70, 85))
    bild.setze(x, y + 1, led)
    bild.setze(x - 2, y + 2, (70, 70, 85))
    bild.setze(x + 2, y + 2, (70, 70, 85))


def extra(bild, f, leer):
    for i, t in enumerate(FLUEGE):
        u = f - t
        px, py = PLATZ[i]
        if u >= 22:
            bild.rechteck(px, py, 4, 3, FARBEN[i])
            bild.setze(px + 1, py, (255, 230, 120))
        if 0 <= u < 40:
            if u < 22:
                x, y = round(zwischen(u, 0, 22, 70, px + 2)), round(zwischen(u, 0, 22, 1, py - 4))
                bild.linie(x, y + 2, x, y + 3, (200, 200, 200))
                bild.rechteck(x - 1, y + 4, 4, 3, FARBEN[i])
            else:
                x, y = round(zwischen(u, 22, 40, px + 2, 72)), round(zwischen(u, 22, 40, py - 4, -2))
            drohne(bild, f, x, y, (0, 255, 0))
    u = f - LEER                                        # der vierte Flug
    if u >= 0:
        if u < 30:
            x, y = round(zwischen(u, 0, 30, 70, 30)), 2 + (u // 3) % 2
        else:
            x, y = 30, round(zwischen(u, 30, 40, 2, 10))
        drohne(bild, f if u < 36 else 0, x, y, (255, 0, 0) if f % 6 < 3 else (60, 0, 0))
        if u < 36:
            bild.rechteck(x - 1, y + 4, 4, 3, FARBEN[3])
        else:
            bild.rechteck(x + 3, 10, 4, 3, FARBEN[3])


bilder = szene("schneefeld", [
    fig("rentier", P(0, 8, **R), P(60, 8, **R), P(66, 8, **L), P(LEER + 20, 8, **L), P(LEER + 26, 8, **R), P(LEER + 44, 8, bewegung="wackeln", **R), P(LEER + 80, 8, **R), P(240, 18, **R)),
    fig("rentier", P(0, 20, **R), P(62, 20, **R), P(68, 20, **L), P(LEER + 22, 20, **L), P(LEER + 28, 20, **R), P(LEER + 44, 20, bewegung="wackeln", **R), P(LEER + 80, 20, **R), P(240, 20, **R))],
    [eff("frage", 40, 20, 14, 0), eff("frage", LEER + 6, 20, 30, 0), eff("ausruf", LEER + 30, 12, 30, 0), eff("note", LEER + 46, 30, 10, 0), eff("note", LEER + 50, 30, 22, 0), eff("herz", LEER + 84, 30, 24, 0)],
    ende=240, extra=extra)

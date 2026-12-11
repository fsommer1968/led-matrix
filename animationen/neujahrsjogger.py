"""Guter Vorsatz am Neujahrsmorgen: Der Läufer rennt los, wird immer langsamer – und biegt dann in die Bäckerei ab."""
from basis import GELB, WEISS
from szene import L, P, R, eff, fig, gestalt, szene

NAME = "neujahrsjogger"
TITEL = "Guter Vorsatz"
MODELL = "Opus 5.5"

BREZEL = [".bbb.bbb.", "b...b...b", "b..b.b..b", ".bb...bb.", "..bbbbb.."]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 11, (14, 22, 62))   # Morgenhimmel
        b.rechteck(0, 8, 64, 3, (90, 30, 60))
        b.rechteck(44, 2, 20, 12, (105, 45, 14))
        b.rechteck(42, 0, 22, 2, (220, 230, 255))
        b.rechteck(57, 6, 6, 5, (255, 190, 60))
        b.rechteck(46, 5, 6, 9, (40, 16, 4))
        if 150 <= f < 186:                      # drinnen brennt Licht
            b.rechteck(47, 6, 4, 8, (255, 200, 80))
        b.rechteck(44, 2, 20, 1, (70, 28, 8))


def extra(bild, f, leer):
    if 96 <= f < 148:                           # der Duft zieht herüber
        for k in range(3):
            u = (f + k * 11) % 33
            x = 45 - u // 3
            for i in range(3):
                bild.setze(x + i, 4 + k * 2 + (u // 4 + i) % 2, (255, 190, 110))
    if 60 <= f < 122:                           # er schnauft
        for k in range(2):
            u = (f + k * 8) % 16
            if u < 9:
                bild.setze(26 + u // 2, 6 - u // 4, (170, 180, 210))
    if f >= 190:                                # mit Riesenbrezel
        z = BREZEL if f < 226 else [r[:6] + "..." for r in BREZEL]
        bild.figur(22, 5, z, {"b": (255, 140, 30)})


bilder = szene("schneefeld", [
    fig("laeufer", P(4, -8, **R), P(38, 16, **R), P(84, 24, **R), P(112, 25, haltung="steht", **R), P(126, 25, haltung="jubelt", bewegung="huepfen", **R), P(136, 25, **R), P(152, 49, **R)),
    fig("laeufer", P(178, 49, **L), P(192, 34, haltung="steht", **L), P(250, 34))],
    [eff("rauch", 60, 60, 24, 4), eff("ausruf", 112, 16, 26, 0), eff("herz", 128, 20, 33, 2), eff("herz", 206, 28, 38, 2), eff("herz", 230, 22, 38, 2)], ende=250, hinten=hinten, extra=extra)

"""Im warmen Kerzenschein formt das Kind mit den Händen Figuren, deren Schatten über die Wand tanzen. Erst hoppelt ein Hase, dann flattert ein Vogel, und zum Schluss bellt ein Hund."""
from szene import P, R, eff, fig, flamme, szene

NAME = "schattenspiel"
TITEL = "Das Schattenspiel"
MODELL = "Opus 5.5"

WAND, SCHATTEN = (120, 80, 45), (35, 22, 15)
HASE = ["x..x....", "x..x....", ".xxxx...", "xxxxxxx.", "xxxxxxxx", ".xxxxxx."]
VOGEL = [["x.......x", ".xx...xx.", "...xxx...", "....x...."], ["...xxx...", ".xx.x.xx.", "x.......x", "........."]]
HUND = [[".......x..", "......xxx.", "......xxxx", "x....xxx..", ".x.xxxxx..", "..xxxxxx..", "..xxxxxx..", "..x.x.x.x."],
        ["x......x..", ".x....xxx.", "......xxxx", ".....xxx..", "...xxxxx..", "..xxxxxx..", "..xxxxxx..", "..x.x.x.x."]]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, (25, 15, 10))
        b.rechteck(24, 1, 38, 11, WAND)                 # angestrahlte Wand
        b.rechteck(3, 11, 8, 1, (120, 70, 30))
        b.rechteck(6, 8, 2, 3, (240, 240, 230))         # Kerze
    flamme(bild, f, 6, 7)


def form(bild, zeilen, x0, y0):
    for dy, z in enumerate(zeilen):
        for dx, c in enumerate(z):
            if c == "x":
                bild.setze(x0 + dx, y0 + dy, SCHATTEN)


def extra(bild, f, leer):
    if f < 75:
        form(bild, HASE, 30 + (f // 10) * 2 % 20, 4 - (f // 5) % 2)
    elif f < 155:
        form(bild, VOGEL[(f // 4) % 2], 30 + (f - 75) // 4, 3 + ((f // 8) % 2))
    else:
        form(bild, HUND[(f // 6) % 2], 40, 3)


bilder = szene("kammer", [fig("kind_gelb", P(0, 16, haltung="jubelt", **R), P(240, 16, haltung="jubelt", **R))],
               [eff("herz", 60, 20, 16, 0), eff("note", 170, 30, 52, 3), eff("note", 205, 25, 52, 3)],
               ende=240, hinten=hinten, extra=extra)

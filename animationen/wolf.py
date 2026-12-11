"""Ein Wolf heult auf dem Hügel vor dem Vollmond. Von ferne antwortet ein zweiter, kommt dazu, und sie heulen gemeinsam."""
from szene import szene, zwischen

NAME = "wolf"
TITEL = "Der Wolf und der Mond"
MODELL = "Opus 5.5"

HEULT = [".......gg", "....g.gg.", "....gggg.", "....ggg..", "...gggg..", "..ggggg..", ".gggggg..", "ggggg.g..", "g.gggggg."]
SITZT = [".........", ".....g.g.", "....ggegg", "....gggg.", "...gggg..", "..ggggg..", ".gggggg..", "ggggg.g..", "g.gggggg."]
GEHT = [["..........g.g", "g........ggeg", ".g.....gggggg", "..gggggggg...", "..ggggggg....", "..g.g..g.g...", ".g..g..g..g.."],
        ["..........g.g", "gg.......ggeg", "..g....gggggg", "..gggggggg...", "..ggggggg....", "...gg...gg...", "...gg...gg..."]]
MOND, GRAU = (235, 220, 150), (120, 130, 165)


def hang(x):
    return 14 if abs(x - 32) > 30 else round(14 - 2 * (1 - abs(x - 32) / 30))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.kreis(26, 5, 6, MOND)
        for x in range(2, 63):
            y = hang(x)
            b.rechteck(x, y, 1, 14 - y, (70, 85, 140))


def laut(bild, f, x, y):
    for k in range(3):                          # Schallbögen steigen auf
        u = (f + k * 10) % 30
        if u < 22:
            r = 1 + u // 6
            for d in range(-r, r + 1):
                bild.setze(x + u // 3 + (r - abs(d)) // 2, y - u // 4 + d, (150, 190, 255))


def extra(bild, f, leer):
    h1 = 30 <= f < 80 or 186 <= f < 240
    farbe = {"g": (10, 10, 40), "e": (255, 120, 0)}
    bild.figur(21, hang(26) - 9, HEULT if h1 else SITZT, farbe)
    if h1:
        laut(bild, f, 31, 2)
    if 92 <= f < 122:                           # Antwort aus der Ferne
        for k in range(3):
            u = (f + k * 10) % 30
            for d in range(-1 - u // 8, 2 + u // 8):
                bild.setze(62 - u // 2, 7 + d, (90, 110, 170))
    grau = {"g": GRAU, "e": (255, 200, 0)}
    if 120 <= f < 176:
        x = round(zwischen(f, 120, 176, 66, 40))
        bild.figur(x, hang(x + 6) - 7, GEHT[f // 5 % 2], grau, spiegeln=True)
    elif f >= 176:
        h2 = 194 <= f < 246
        bild.figur(40, hang(44) - 9, HEULT if h2 else SITZT, grau, spiegeln=not h2)
        if h2:
            laut(bild, f + 7, 50, 2)


bilder = szene("schneefeld", [], hinten=hinten, extra=extra)

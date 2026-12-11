"""Alle wollen in den Skiurlaub, und nichts geht mehr. Da zieht gemütlich die Schnecke an allen vorbei."""
from szene import eff, szene, zwischen

NAME = "skiurlaub_stau"
TITEL = "Stau"
MODELL = "Opus 5.5"

AUTO = ["...rrrrrr...", "..rffrfffr..", "rrrrrrrrrrrl", "rrrrrrrrrrrr", "rrrrrrrrrrrr", "..oo....oo.."]
FARBEN = [(230, 20, 30), (255, 200, 0), (0, 120, 240)]
SKI = [(0, 220, 255), (255, 60, 160), (255, 220, 0)]
SCHNECKE = ["k.k......", "ss..ccc..", "ss.cbbbc.", ".s.cbcbc.", ".sscccccs", "..sssssss"]
SF = {"k": (255, 230, 150), "s": (235, 190, 110), "c": (190, 90, 30), "b": (255, 160, 70)}


def hinten(bild, f, leer):
    for b in (bild, leer):
        for k in range(3):
            x = 3 + k * 21
            b.figur(x, 8, AUTO, {"r": FARBEN[k], "f": (110, 200, 255), "o": (90, 90, 110), "l": (255, 245, 170)})
            b.rechteck(x + 1, 7, 10, 1, SKI[k])


def extra(bild, f, leer):
    if f >= 50:                                # die Schnecke überholt
        x = round(zwischen(f, 50, 216, -10, 66))
        bild.figur(x, 9, [z[::-1] for z in SCHNECKE], SF)


bilder = szene("schneefeld", [],
    [eff("ausruf", 14, 18, 9, 0), eff("ausruf", 26, 18, 51, 0), eff("frage", 84, 20, 9, 0), eff("frage", 132, 20, 30, 0), eff("frage", 182, 20, 51, 0)], ende=218, hinten=hinten, extra=extra)

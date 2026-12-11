"""Wildgänse ziehen im Keil vor dem großen Mond über den Winterwald. Die letzte flattert aufgeregt hinterher und holt sie ein."""
import baukasten as bk
from szene import eff, szene, zwischen

NAME = "wildgaense"
TITEL = "Die Wildgänse"
MODELL = "Opus 5.5"

AUF = ["..g....", "..gg...", "ggggggo"]
MITTE = [".......", "..gg...", "ggggggo"]
AB = [".......", ".......", "ggggggo", "..gg...", "..g...."]
MOND = (240, 225, 160)
KEIL = [(0, 0), (8, -2), (8, 2), (16, -4), (16, 3), (24, -5)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.kreis(44, 6, 5, MOND)
        for x, y in ((42, 4), (47, 8)):
            b.setze(x, y, (205, 185, 120))
        for x, h in ((4, 5), (12, 4), (58, 5)):
            bk._tanne(b, x, h)


def gans(bild, x, y, f, tempo):
    zeilen = (AUF, MITTE, AB, MITTE)[f // tempo % 4]
    for dy, zeile in enumerate(zeilen):
        for dx, c in enumerate(zeile):
            if c == ".":
                continue
            px, py = round(x) + dx - 3, round(y) + dy - 2
            vor_mond = bild.hole(px, py) == MOND
            hell = (255, 130, 0) if c == "o" else (190, 200, 225)
            bild.setze(px, py, (30, 25, 60) if vor_mond else hell)


def extra(bild, f, leer):
    f -= f % 2
    if f < 150:
        x = zwischen(f, 6, 150, -8, 46)
    else:
        x = zwischen(f, 150, 246, 46, 100)
    for k, (zurueck, hoch) in enumerate(KEIL):
        gx = x - zurueck
        if k == 5:
            gx = zwischen(f, 78, 158, -12, 22) if f < 158 else x - zurueck
        gans(bild, gx, 7 + hoch, f + k * 3, 2 if k == 5 and f < 162 else 6)


bilder = szene("schneefeld", [], [eff("ausruf", 92, 20, 8, 5), eff("herz", 164, 26, 30, 6)], hinten=hinten, extra=extra)

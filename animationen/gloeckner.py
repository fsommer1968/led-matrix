"""Im Glockenturm hängt ein Wichtel als Klöppel an der großen Glocke. Sie schwingt hin und her, es läutet – und hinterher ist ihm ein bisschen schwindelig."""
import math
from szene import L, P, R, eff, fig, gestalt, szene
from _winterbild import winterhimmel

NAME = "gloeckner"
TITEL = "Der Wichtel-Klöppel"
MODELL = "Opus 5.5"

AB, BIS = 30, 170
GLOCKE, GF = gestalt("glocke")
WICHTEL, WF = gestalt("wichtel", "jubelt")


def ausschlag(f):
    if f < AB:
        return 0
    staerke = min(1, (f - AB) / 30) * (1 if f < BIS else max(0, 1 - (f - BIS) / 30))
    return 4 * staerke * math.sin((f - AB) / 6)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=15)
        b.rechteck(16, 2, 4, 14, (120, 110, 130))           # Turmpfeiler
        b.rechteck(44, 2, 4, 14, (120, 110, 130))
        b.rechteck(14, 0, 36, 2, (150, 60, 50))             # Dach
        b.rechteck(20, 2, 24, 1, (90, 80, 100))             # Balken


def extra(bild, f, leer):
    a = ausschlag(f)
    gx = 27 + round(a)
    bild.figur(gx, 3, GLOCKE, GF)
    wx = 29 + round(a * 1.6)
    bild.figur(wx, 8, WICHTEL[:7], WF)


noten = [eff("note", t, 20, 10 if k % 2 else 54, 2) for k, t in enumerate(range(AB + 30, BIS, 19))]
bilder = szene("kammer", [], noten + [eff("stern", BIS + 34, 40, 32, 2), eff("frage", BIS + 40, 30, 38, 1)],
               ende=240, hinten=hinten, extra=extra)

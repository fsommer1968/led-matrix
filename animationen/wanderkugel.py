"""Die Maus hängt Kugeln an den Christbaum, doch die schönste sitzt jedes Mal, wenn sie sich umdreht, ein Stück höher. Ganz oben an der Spitze streckt sie zwei Fühler aus, denn es ist eine Schnecke, und ihr Haus leuchtet als Stern."""
import math

from szene import eff, szene
from _buehne import scheibe, weich
from _form import glanz, tannenbaum
from _pfad import pfad
from _stell import stell, weg, zimmer

NAME = "wanderkugel"
TITEL = "Die wandernde Kugel"
MODELL = "Opus 5.6"

WAND = (74, 30, 92)
BX = 42                                                 # Mitte des Christbaums
GEHAEUSE = [".ppp.", "pyyyp", "ypppy", "pypyp", ".yyp."]
HF = {"p": (255, 60, 150), "y": (255, 225, 80)}
HAUT = (255, 235, 170)
KUGELN = [(46, 11, (60, 150, 255), 0), (37, 11, (90, 225, 255), 92), (44, 8, (255, 130, 40), 160)]
# die Maus: zur Kiste, zum Baum und wieder zurück
GANG = [(0, 27), (20, 27), (36, 13), (52, 13), (70, 27), (94, 27), (108, 13), (124, 13), (140, 27), (164, 27), (178, 16), (300, 16)]
# die Schneckenkugel: kriecht nur, wenn die Maus nicht hinschaut
KRIECHT = [(26, 37, 11), (62, 40, 9), (98, 40, 9), (134, 41, 6), (166, 41, 6), (196, 42, 2)]
OBEN, ENDE = 200, 242


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (165, 95, 45), (105, 55, 28))


def kriecht(f):
    return 26 <= f < 62 or 98 <= f < 134 or 166 <= f < 196


def kiste(bild, f):
    bild.rechteck(3, 10, 8, 4, (235, 60, 60))
    bild.rechteck(6, 10, 2, 4, (255, 225, 90))
    bild.rechteck(2, 9, 10, 1, (255, 225, 90))
    for x, c in ((4, (60, 150, 255)), (7, (255, 200, 40)), (9, (90, 230, 120))):
        bild.rechteck(x, 8, 2, 1, c)


def schnecke(bild, f):
    x, y = pfad(f, KRIECHT)
    x, y = round(x), round(y)
    los = kriecht(f) or f >= OBEN - 4
    if f >= OBEN:                                       # sie leuchtet wie ein Stern
        lang = 2 + (f // 8) % 2
        for k in range(lang):
            for px, py in ((x - 5 - k, y), (x + 8 + k, y), (x - 5 - k, y + 2 + k), (x + 8 + k, y + 2 + k), (x - 5 - k, y - 2 - k), (x + 8 + k, y - 2 - k)):
                bild.setze(px, py, (255, 235, 120))
    if los:
        bild.rechteck(x - 3, y + 3, 7, 1, HAUT)         # Fuß, Kopf, zwei Fühler
        bild.rechteck(x + 3, y + 1, 2, 3, HAUT)
        bild.setze(x + 3 - (f // 12) % 2, y - 1, HAUT)
        bild.setze(x + 5, y - 1, HAUT)
        bild.setze(x + 3, y, HAUT)
        bild.setze(x + 5, y, HAUT)
        bild.setze(x + 4, y + 1, (30, 10, 40))
    else:
        bild.setze(x, y - 3, (255, 245, 190))
    bild.figur(x - 2, y - 2, GEHAEUSE, HF)


def maus(bild, f):
    x, laeuft, links = weg(f, GANG)
    if not laeuft:
        links = 36 <= f < 52 or 108 <= f < 124
    hoch = 1 if laeuft and (f // 4) % 2 else 0
    if f >= OBEN + 6:
        hoch = round(2.4 * abs(math.sin((f - OBEN) * 0.3)))
    stell(bild, "maeuschen", x, 13 - hoch, "geht" if laeuft else "steht", f // 4, links)
    for k, (kx, ky, c, t) in enumerate(KUGELN[1:]):     # sie trägt die nächste Kugel
        if t - 36 <= f < t:
            s = -1 if links else 1
            hebt = weich(f, t - 8, t)
            gx = x + 5 * s + (kx - x - 5 * s) * hebt
            scheibe(bild, round(gx), round(9 + (ky - 9) * hebt), 1, c)


def extra(bild, f, leer):
    tannenbaum(bild, BX, 4, 13, stamm=False)
    for x, y, c, t in KUGELN:
        if f >= t:
            scheibe(bild, x, y, 1, c)
            bild.setze(x - 1, y - 1, (255, 255, 255))
    kiste(bild, f)
    schnecke(bild, f)
    maus(bild, f)
    if f >= OBEN + 10:
        for x, y in ((38, 13), (47, 13)):
            glanz(bild, f, x, y, (255, 250, 200))


bilder = szene("kammer", [], [eff("frage", 70, 14, 27, 2), eff("frage", 140, 14, 27, 2), eff("ausruf", OBEN + 2, 16, 24, 1), eff("herz", OBEN + 18, 28, 28, 3)], ende=ENDE, hinten=hinten, extra=extra)

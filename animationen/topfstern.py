"""Auf dem Fensterbrett steht der rote Weihnachtsstern in seinem Topf und schaut sehnsüchtig zu den goldenen Sternen hinauf, da dreht er seine roten Blätter immer schneller wie einen Propeller, hebt ab und fliegt hinaus in den Himmel. Nun hängt er als einziger roter Stern zwischen den anderen, und eine kleine Wolke kommt vorbei und gießt ihn."""
import math

from szene import szene
from _buehne import huepft, weich
from _form import mal
from _manege import herzen
from _pfad import pfad
from _raffen import gerafft
from _schwenk import Blick, flaeche
from _stell import zu

NAME = "topfstern"
TITEL = "Der Weihnachtsstern fliegt los"
MODELL = "Opus 5.6"

NACHT, BRETT, BRETT_D = (14, 18, 78), (226, 170, 110), (150, 96, 60)
ROT, ROT_H, GELB, GRUEN = (240, 30, 60), (255, 110, 120), (255, 225, 80), (50, 190, 90)
BLUETE = ["....r....", ".rr.r.rr.", ".rrrrrrr.", "..ryyyr..", "rryyyyyrr", "..ryyyr..", ".rrrrrrr.", ".rr.r.rr.", "....r...."]
STERN = ["...y...", "..yyy..", "yyyyyyy", ".yyyyy.", ".yy.yy."]
OBEN = -20                                              # um so viele Zeilen liegt der Himmel über dem Fensterbrett
UNTEN_STERNE = ((30, 4), (44, 7), (58, 3))              # so sieht er sie vom Fensterbrett aus
OBEN_STERNE = ((8, 11), (20, 4), (56, 9))
DREHT, HEBT, DA, WOLKE, GIESST, ENDE = 48, 78, 126, 140, 166, 254
PX, ZIEL = 11, (38, 10)


def gesicht(b, x, y, f, k=(70, 20, 50), versatz=0, weit=1):
    if zu(f, 50, 8 + versatz):
        return
    b.setze(x - weit, y, k)
    b.setze(x + weit, y, k)


def hinten(bild, f, leer):
    flaeche(leer, NACHT)
    b = Blick(bild, 0, OBEN * weich(f, HEBT + 6, DA - 10))
    b.rechteck(0, -24, 64, 40, NACHT)
    for x, y in ((3, 2), (20, 8), (37, 1), (51, 10), (17, -8), (46, -19), (62, -9), (3, -17), (30, -18)):
        b.setze(x, y, (130, 140, 220))
    b.rechteck(0, 14, 64, 1, BRETT)
    b.rechteck(0, 15, 64, 1, BRETT_D)
    for k, (x, y) in enumerate(UNTEN_STERNE):           # klein und weit weg
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, -1), (0, 1)):
            b.setze(x + dx, y + dy, (255, 220, 70) if (f // 12 + k) % 4 or dx == dy == 0 else (190, 150, 50))
    # oben sind sie groß und freuen sich
    for k, (x, y) in enumerate(OBEN_STERNE):
        h = huepft(f + 5 * k, 2, 9) if f >= DA - 6 else 0
        mal(b, x + 0.5, y + 2 + OBEN - h, STERN, {"y": (255, 215, 60)})
        gesicht(b, x, y + OBEN - h, f, versatz=9 * k)
    # der Topf
    b.rechteck(PX - 3, 11, 7, 1, (255, 150, 90))
    b.rechteck(PX - 2, 12, 5, 2, (220, 100, 50))
    # der rote Stern
    zx, zy = ZIEL[0], ZIEL[1] + OBEN
    x, y = pfad(f, ((HEBT, PX, 5), (HEBT + 14, PX, 3), (DA - 12, zx - 4, zy + 2), (DA, zx, zy)))
    if DREHT <= f < HEBT:
        x += (f // 2) % 2 * 0.6
    x, y = round(x), round(y)
    if f < DA + 4:                                      # Stängel und Blätter
        b.rechteck(x, y + 4, 1, 3, GRUEN)
        b.rechteck(x - 3, y + 5, 3, 1, GRUEN)
        b.rechteck(x + 1, y + 5, 3, 1, GRUEN)
    if DREHT <= f < DA + 4:
        tempo = 0.1 + 0.5 * weich(f, DREHT, HEBT)
        w = (f - DREHT) * tempo
        for k in range(5):
            for r in range(2, 6):
                for s in (-0.18, 0.18):
                    q = w + k * 2 * math.pi / 5 + s
                    b.setze(x + r * math.cos(q), y + r * math.sin(q) * 0.85, ROT if r < 5 else ROT_H)
        mal(b, x + 0.5, y + 1, [".yyy.", "yyyyy", ".yyy."], {"y": GELB})
    else:
        mal(b, x + 0.5, y + 4, BLUETE, {"r": ROT, "y": GELB})
        if f >= GIESST + 30 and (f // 8) % 2:           # er strahlt
            for dx, dy in ((-6, -3), (6, -3), (-6, 3), (6, 3)):
                b.setze(x + dx, y + dy, (255, 150, 150))
    gesicht(b, x, y, f)
    if 12 <= f < DREHT:                                 # er träumt vom Himmel
        herzen(b, f, 12, ((PX + 7, 5),), takt=38)
    # die Wolke gießt ihn
    if f >= WOLKE:
        wx = 74 - (74 - zx) * weich(f, WOLKE, GIESST)
        mal(b, wx + 0.5, 3 + OBEN, ["..wwwww..", "wwwwwwwww", "wwwwwwwww", ".ggggggg."], {"w": (240, 246, 255), "g": (170, 190, 236)})
        gesicht(b, round(wx), 2 + OBEN, f, k=(50, 60, 120))
        if GIESST <= f < GIESST + 30:
            for k in range(3):
                b.setze(zx - 3 + 3 * k, 4 + OBEN + (f // 2 + k) % 3, (120, 210, 255))
    if f >= GIESST + 34:
        herzen(b, f, GIESST + 34, ((47, 6 + OBEN),))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten), 208)

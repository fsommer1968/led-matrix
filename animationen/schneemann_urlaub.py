"""Ein Schneemann steigt in einen Kühlwagen und fährt in den Süden. Am Strand setzt er die Sonnenbrille auf und schmilzt vor Glück."""
from basis import GELB, WEISS
from szene import eff, gestalt, szene, zwischen

NAME = "schneemann_urlaub"
TITEL = "Der Schneemann macht Urlaub"
MODELL = "Opus 5.5"

EIN, WEG, STRAND, AUS, SCHMILZT = 52, 64, 110, 138, 170
WAGEN = [".....................", "wwwwwwwwwwwwwww.ccc..", "wwwwwwbwbwwwwww.cfcc.", "wwwwwwwbwwwwwww.ccccc", "wwwwwwbwbwwwwww.ccccc", "wwwwwwwwwwwwwwwcccccc", ".kk.........kk...kk.."]
FW = {"w": (230, 235, 245), "b": (60, 140, 255), "c": (220, 30, 40), "f": (150, 200, 255), "k": (30, 30, 40)}


def hinten(bild, f, leer):
    for b in (bild, leer):
        if f < STRAND:
            b.rechteck(0, 0, 64, 13, (4, 6, 30))
            b.rechteck(0, 13, 64, 1, (215, 225, 250))
            b.rechteck(0, 14, 64, 2, (120, 130, 175))
            for x, y in ((40, 1), (52, 4), (60, 2), (30, 3)):
                b.setze(x, y, (150, 150, 190))
        else:
            b.rechteck(0, 0, 64, 9, (60, 150, 240))
            b.rechteck(0, 9, 64, 3, (20, 90, 200))
            b.rechteck(0, 12, 64, 4, (230, 200, 110))
            b.kreis(56, 2, 2, GELB)
            b.rechteck(8, 3, 1, 9, (130, 80, 30))       # die Palme
            for dx, dy in ((-3, 3), (-2, 2), (-1, 2), (1, 2), (2, 2), (3, 3), (0, 1)):
                b.setze(8 + dx, 1 + dy, (0, 170, 50))


def schneemann(bild, f, x, unten=0, brille=False):
    z, farben = gestalt("schneemann")
    z = list(z)
    if brille:
        z[3] = "...kkkk..."
    for dy, zeile in enumerate(z):
        y = 1 + dy + unten
        if y <= 13:
            bild.figur(x, y, [zeile], farben)


def extra(bild, f, leer):
    if f < STRAND:
        wx = round(zwischen(f, 10, EIN - 6, -22, 20)) if f < WEG else round(zwischen(f, WEG, STRAND - 4, 20, 66))
        if f < EIN:
            schneemann(bild, f, 8 + (round(zwischen(f, EIN - 8, EIN, 0, 8))))
        bild.figur(wx, 7, WAGEN, FW)
    else:
        wx = round(zwischen(f, STRAND, AUS - 6, -22, 30)) if f < AUS + 10 else round(zwischen(f, AUS + 10, AUS + 40, 30, 66))
        bild.figur(wx, 6, WAGEN, FW)
        if f >= AUS:
            sx = round(zwischen(f, AUS, AUS + 8, 34, 26))
            unten = round(zwischen(f, SCHMILZT, SCHMILZT + 60, 0, 10))
            schneemann(bild, f, sx, unten, brille=f >= AUS + 16)
            if f >= SCHMILZT:                           # die Pfütze
                breit = round(zwischen(f, SCHMILZT, SCHMILZT + 60, 4, 14))
                bild.rechteck(sx + 5 - breit // 2, 13, breit, 1, (150, 200, 255))


bilder = szene("kammer", [], [eff("herz", SCHMILZT + 10, 24, 31, 0), eff("herz", SCHMILZT + 40, 24, 34, 2), eff("stern", AUS + 18, 18, 31, 1)], ende=246, hinten=hinten, extra=extra)

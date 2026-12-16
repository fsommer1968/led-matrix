"""Ein Schwan setzt elegant zur Landung auf seinem Teich an, doch der Teich ist über Nacht zugefroren. Mit hochgerissenen Flügeln schlittert er übers glatte Eis bis in den Schneehaufen am Ufer, rappelt sich benommen auf und watschelt vorsichtig zurück."""
import math

from szene import P, R, L, eff, fig, gestalt, szene
from _pfad import pfad

NAME = "schwan_schlittert"
TITEL = "Glatte Landung"
MODELL = "Opus 5.5"

HIMMEL, EIS, GLANZ = (110, 160, 220), (150, 205, 240), (235, 245, 255)
SCHNEE, KANTE = (205, 220, 245), (245, 248, 255)
LANDET, PRALL, RAUS, GEHT = 60, 118, 150, 186
# (Bild, linke Kante, Fußzeile)
WEG = [(0, -16, 4), (LANDET, 2, 13), (90, 22, 13), (PRALL, 41, 13), (RAUS, 41, 13), (RAUS + 6, 31, 13), (GEHT, 31, 13), (240, 12, 13)]


def haufen(b):
    for x in range(46, 64):
        h = min(6, (x - 45) // 2 + 1)
        b.rechteck(x, 14 - h, 1, h + 2, SCHNEE)
        b.setze(x, 14 - h, KANTE)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        b.rechteck(0, 13, 46, 3, EIS)
        for gx in (6, 19, 33):
            b.rechteck(gx, 14, 3, 1, GLANZ)


def extra(bild, f, leer):
    x, y = pfad(f, WEG)
    x, y = round(x), round(y)
    if f < LANDET - 6:
        zeilen, farben = gestalt("schwan", "fliegt", (f // 6) % len(__import__("baukasten").FIGUREN["schwan"]["haltungen"]["fliegt"]))
    elif f < PRALL:
        zeilen, farben = gestalt("schwan", "rutscht")
    elif f < RAUS:
        zeilen, farben = gestalt("schwan", "rutscht")
    elif f < GEHT:
        zeilen, farben = gestalt("schwan", "steht")
    else:
        zeilen, farben = gestalt("schwan", "geht", (f // 6) % 2)
    links = f >= RAUS + 6
    bild.figur(x, y + 1 - len(zeilen), zeilen, farben, spiegeln=links and f >= GEHT)
    if LANDET <= f < PRALL and f % 6 < 3:               # Eisspäne hinter dem Schwan
        bild.setze(x + 3, 13, GLANZ)
        bild.setze(x + 1, 12, GLANZ)
    haufen(bild)
    if PRALL <= f < PRALL + 12:                         # Schnee stiebt auf
        for k in range(6):
            r = 1 + (f - PRALL) // 2
            bild.setze(round(50 + r * math.cos(k + 0.5)), round(8 - r * abs(math.sin(k + 0.5))), KANTE)
    if RAUS + 6 <= f < GEHT:                            # benommen: kreisende Sternchen
        for k in range(2):
            w = f / 5 + k * math.pi
            bild.setze(round(x + 8 + 3 * math.cos(w)), round(y - 9 + math.sin(w)), (255, 220, 0))


bilder = szene("kammer", [],
    [eff("ausruf", LANDET + 4, 12, 12, 0), eff("frage", GEHT - 2, 20, 40, 0), eff("herz", 214, 24, 18, 1)],
    ende=240, extra=extra, hinten=hinten)

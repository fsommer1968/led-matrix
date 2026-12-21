"""Nach der letzten Rakete lassen Fuchs und Hase enttäuscht die Köpfe hängen und wenden sich ab. Da tanzt plötzlich das grüne Nordlicht über den Himmel, und beide drehen sich staunend wieder um."""
import math

from szene import blume, eff, gestalt, szene
from _winterbild import winterhimmel
from basis import mischen

NAME = "nordlicht_zugabe"
TITEL = "Die Zugabe"
MODELL = "Opus 5.5"

GRUEN, TUERKIS = (0, 200, 90), (0, 150, 150)
FUCHS, FF = gestalt("fuchs", "sitzt")
TRAURIG, _ = gestalt("fuchs", "traurig")
HASE, HF = gestalt("hase", "steht")
MAENNCHEN, _ = gestalt("hase", "maennchen")
FEUER = ((10, 31, 2, (255, 0, 160)), (40, 56, 2, (0, 200, 255)), (70, 5, 2, (255, 200, 0)))
ENTTAEUSCHT, LICHT, STAUNEN = 100, 128, 150


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def nordlicht(bild, f):
    """Ein grünes Band, das sich wellt und langsam heller wird."""
    hell = min(1, (f - LICHT) / 20)
    for x in range(64):
        y = 3 + 1.6 * math.sin(x / 6 + f / 9)
        bild.setze(x, round(y), mischen((0, 0, 0), GRUEN, hell))
        bild.setze(x, round(y) + 1, mischen((0, 0, 0), TUERKIS, hell * 0.5))
        if x % 5 == (f // 4) % 5:                   # Strahlen nach oben
            bild.setze(x, round(y) - 1, mischen((0, 0, 0), GRUEN, hell * 0.5))


def extra(bild, f, leer):
    for t, x, y, c in FEUER:
        blume(bild, f, t, x, y, c, 3)
    if f >= LICHT:
        nordlicht(bild, f)
    staunt = f >= STAUNEN
    if ENTTAEUSCHT <= f < STAUNEN:                  # Köpfe hängen, sie schauen weg
        bild.figur(14, 7, TRAURIG, FF, spiegeln=True)
        bild.figur(40, 5, HASE, HF)
    elif staunt:
        bild.figur(14, 5, FUCHS, FF)
        bild.figur(40, 3, MAENNCHEN, HF, spiegeln=True)
    else:
        bild.figur(14, 5, FUCHS, FF)
        bild.figur(40, 5, HASE, HF, spiegeln=True)


bilder = szene("kammer", [],
    [eff("frage", ENTTAEUSCHT + 6, 20, 30, 6), eff("ausruf", STAUNEN + 2, 16, 18, 6), eff("ausruf", STAUNEN + 4, 16, 44, 6),
     eff("herz", STAUNEN + 30, 40, 30, 7)],
    ende=240, hinten=hinten, extra=extra)

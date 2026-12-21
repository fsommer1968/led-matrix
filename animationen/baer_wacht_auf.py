"""Beim ersten Knall tappt der Bär verschlafen aus seiner Winterhöhle und schaut mit offenem Maul dem ganzen Feuerwerk zu. Bei der letzten Rakete gähnt er herzhaft und schläft gleich auf der Schwelle wieder ein."""
from szene import blume, eff, gestalt, schnarchen, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "baer_wacht_auf"
TITEL = "Der Bär und das Feuerwerk"
MODELL = "Opus 5.5"

FELS, FELS_H, HOEHLE, SCHNEE = (55, 55, 75), (90, 90, 115), (0, 0, 0), (240, 245, 255)
STEHT, BF = gestalt("eisbaer_gross", "steht")
GEHT = [gestalt("eisbaer_gross", "geht", k)[0] for k in range(3)]
LIEGT, _ = gestalt("eisbaer_gross", "liegt")
# mit offenem Maul: unter der Schnauze klafft eine dunkle Lücke
STAUNT = STEHT[:3] + ["aaaaaaaaaaaaa.cc"] + STEHT[4:]
GAEHNT = [STEHT[0], STEHT[1], "aaaaaaaaaaaab.cc", "aaaaaaaaaaaa..aa"] + STEHT[4:]
BF = dict(BF, c=(150, 30, 40))
KNALLE = ((34, 44, 4, (255, 0, 160)), (74, 56, 3, (0, 200, 255)), (104, 38, 3, (255, 200, 0)),
          (134, 52, 4, (0, 230, 80)), (164, 44, 3, (190, 90, 255)))
WEG = [(0, 3, 0), (44, 3, 0), (76, 22, 0), (240, 22, 0)]
GAEHNEN, SCHLAEFT = 176, 196


def hoehle(b):
    for y in range(2, 13):                          # Felshügel mit Schneekappe
        w = min(13, 4 + (y - 2) * 2)
        b.rechteck(11 - w, y, 2 * w, 1, FELS)
    b.rechteck(3, 2, 12, 1, SCHNEE)
    b.rechteck(1, 3, 3, 1, FELS_H)
    b.rechteck(2, 7, 18, 6, HOEHLE)
    b.rechteck(3, 6, 16, 1, HOEHLE)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        hoehle(b)


def extra(bild, f, leer):
    for t, x, y, c in KNALLE:
        blume(bild, f, t, x, y, c, 4)
    x = round(pfad(f, WEG)[0])
    if f < 36:                                      # schläft in der Höhle
        bild.figur(x, 8, LIEGT, BF)
        schnarchen(bild, f, x + 14, 3)
    elif f < 44:                                    # schreckt auf
        bild.figur(x, 6 - (f // 3) % 2, STEHT, BF)
    elif f < 76:                                    # tappt verschlafen heraus
        bild.figur(x, 6, GEHT[(f // 6) % 3], BF)
    elif f < GAEHNEN:
        bild.figur(x, 6, STAUNT, BF)
    elif f < SCHLAEFT:
        bild.figur(x, 6, GAEHNT, BF)
    else:                                           # schläft auf der Schwelle wieder ein
        bild.figur(x, 8, LIEGT, BF)
        schnarchen(bild, f, x + 14, 3)


bilder = szene("kammer", [],
    [eff("ausruf", 36, 12, 12, 0)],
    ende=240, hinten=hinten, extra=extra)

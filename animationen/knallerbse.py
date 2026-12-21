"""Der Eisbär schläft seelenruhig durch das ganze große Feuerwerk. Erst als die Maus eine winzige Knallerbse neben ihn wirft, schreckt er mit einem Satz hoch."""
from szene import blume, eff, gestalt, schnarchen, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "knallerbse"
TITEL = "Die Knallerbse"
MODELL = "Opus 5.5"

ERBSE = (255, 255, 255)
LIEGT, BF = gestalt("eisbaer_gross", "liegt")
STEHT, _ = gestalt("eisbaer_gross", "steht")
MAUS, MF = gestalt("maeuschen", "steht")
BX = 26
FEUER = ((10, 10, 3, (255, 0, 160)), (34, 52, 3, (0, 200, 255)), (58, 30, 3, (255, 200, 0)), (82, 14, 3, (0, 230, 80)),
         (100, 48, 3, (190, 90, 255)), (118, 34, 3, (255, 60, 0)))
WIRFT, PLOPP = 150, 164
MWEG = [(0, 70, 0), (134, 70, 0), (146, 54, 0), (168, 54, 0), (182, 70, 0), (240, 70, 0)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def extra(bild, f, leer):
    for t, x, y, c in FEUER:
        blume(bild, f, t, x, y, c, 4)
    if f < PLOPP:                                   # schläft, ganz gleich was knallt
        bild.figur(BX, 8, LIEGT, BF)
        schnarchen(bild, f, BX + 14, 3)
    else:                                           # ein Satz in die Höhe, dann steht er hellwach
        u = f - PLOPP
        hoch = 3 if u < 6 else 1 if u < 10 else 0
        bild.figur(BX, 6 - hoch, STEHT, BF)
    # die Maus kommt von rechts, wirft die Erbse und flitzt davon
    mx = round(pfad(f, MWEG)[0])
    weg = f >= 168
    bild.figur(mx, 7, MAUS, MF, spiegeln=not weg)
    if WIRFT <= f < PLOPP:
        p = (f - WIRFT) / (PLOPP - WIRFT)
        bild.setze(round(54 + (BX + 18 - 54) * p), round(9 - 5 * 4 * p * (1 - p) + 3 * p), ERBSE)
    if PLOPP <= f < PLOPP + 6:                      # das winzige Plopp
        for dx, dy in ((0, 0), (-1, -1), (1, -1), (-1, 1), (1, 1)):
            bild.setze(BX + 18 + dx, 12 + dy, (255, 240, 150))


bilder = szene("kammer", [],
    [eff("ausruf", PLOPP + 2, 20, BX + 12, 0), eff("frage", PLOPP + 30, 30, BX + 12, 0)],
    ende=240, hinten=hinten, extra=extra)

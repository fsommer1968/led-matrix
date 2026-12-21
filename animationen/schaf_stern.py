"""Ein leuchtender Stern erscheint über dem grasenden Schaf und schwebt immer ein Stück voraus, und das Schaf läuft ihm neugierig hinterher. Über dem Stall bleibt der Stern stehen, und das Schaf staunt davor."""
from szene import eff, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "schaf_stern"
TITEL = "Das Schaf und der Stern"
MODELL = "Opus 5.5"

HOLZ, DACH, TOR, LICHT = (49, 19, 0), (240, 245, 255), (20, 8, 0), (255, 170, 40)
STERN, SCHEIN = (255, 220, 60), (120, 100, 30)
SCHAF, SF = gestalt("schaf", "steht")
GEHT = [gestalt("schaf", "geht", k)[0] for k in range(2)]
FRISST, _ = gestalt("schaf", "frisst")
# Stern (Bild, x, y) und Schaf (Bild, x linke Kante): der Stern zieht voraus, das Schaf holt auf
STERN_WEG = [(0, 12, 3), (40, 12, 3), (64, 26, 4), (100, 26, 4), (124, 40, 3), (150, 40, 3), (178, 53, 1), (240, 53, 1)]
SCHAF_WEG = [(0, 4, 0), (52, 4, 0), (80, 18, 0), (112, 18, 0), (138, 31, 0), (160, 31, 0), (190, 40, 0), (240, 40, 0)]
DA = 20                                             # ab hier leuchtet der Stern


def stall(b):
    b.rechteck(48, 7, 14, 6, HOLZ)
    for i in range(3):
        b.rechteck(47 + 2 * i, 6 - i, 16 - 4 * i, 1, DACH)
    b.rechteck(53, 9, 4, 4, TOR)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        stall(b)
    if f >= 190:                                    # im Stall wird es warm hell
        bild.rechteck(53, 9, 4, 4, LICHT)


def extra(bild, f, leer):
    if f >= DA:
        sx, sy = pfad(f, STERN_WEG)
        sx, sy = round(sx), round(sy)
        gross = (f // 6) % 3 != 0
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            bild.setze(sx + dx, sy + dy, STERN)
        if gross:
            for dx, dy in ((2, 0), (-2, 0), (0, 2), (0, -2)):
                bild.setze(sx + dx, sy + dy, SCHEIN)
    x = round(pfad(f, SCHAF_WEG)[0])
    laeuft = pfad(f + 1, SCHAF_WEG)[0] != pfad(f, SCHAF_WEG)[0]
    if f < 44:
        bild.figur(x, 8, FRISST, SF)
    elif laeuft:
        bild.figur(x, 8 - (f // 4) % 2, GEHT[(f // 4) % 2], SF)
    else:
        bild.figur(x, 8, SCHAF, SF)


bilder = szene("kammer", [],
    [eff("ausruf", 30, 14, 7, 0), eff("frage", 104, 14, 21, 0), eff("herz", 196, 34, 43, 0)],
    ende=240, hinten=hinten, extra=extra)

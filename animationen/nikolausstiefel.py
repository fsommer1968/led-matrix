"""Der Nikolaus wirft seine Gaben im Bogen in die Stiefel vor der Tür, einen nach dem anderen. Im letzten Stiefel sitzt schon der Welpe und schaut heraus, und der Nikolaus wirft ihm lachend einen Keks zu."""
from szene import eff, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "nikolausstiefel"
TITEL = "Der Welpe im Stiefel"
MODELL = "Opus 5.5"

WAND, TUER, KLINKE, KEKS = (60, 25, 30), (33, 11, 0), (255, 200, 0), (230, 150, 40)
NIKO, NF = gestalt("nikolaus", "steht")
STIEFEL, SF = gestalt("stiefel")
WELPE, WF = gestalt("welpe", "steht")
STIEFEL_X = (30, 40, 50)
# Würfe: (Bild, Stiefel, Farbe); der letzte ist der Keks für den Welpen
WUERFE = ((44, 0, (255, 0, 0)), (74, 1, (255, 200, 0)), (150, 2, KEKS))
FLUG = 14
WEG = [(0, -10, 0), (30, 14, 0), (240, 14, 0)]
SCHAUT = 100


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        b.rechteck(27, 0, 37, 13, WAND)
        b.rechteck(57, 3, 6, 10, TUER)
        b.setze(58, 8, KLINKE)


def extra(bild, f, leer):
    x = round(pfad(f, WEG)[0])
    laeuft = pfad(f + 1, WEG)[0] != pfad(f, WEG)[0]
    wirft = any(t - 6 <= f < t for t, *_ in WUERFE)
    bild.figur(x, 0 - (1 if laeuft and (f // 6) % 2 else 0) + (1 if wirft else 0), NIKO, NF, spiegeln=True)
    # der Welpe im dritten Stiefel
    if f >= SCHAUT:
        hoch = min(4, 1 + (f - SCHAUT) // 3)
        bild.figur(STIEFEL_X[2], 10 - hoch, WELPE[:hoch], WF)
    for i, sx in enumerate(STIEFEL_X):
        bild.figur(sx, 6, STIEFEL, SF)
    for t, i, farbe in WUERFE:
        u = f - t
        ziel = STIEFEL_X[i] + (5 if i == 2 else 1)
        if 0 <= u < FLUG:                           # fliegt im Bogen in den Stiefel
            p = u / FLUG
            gx = x + 9 + (ziel - x - 9) * p
            gy = 6 + (4 - 6) * p - 10 * p * (1 - p)
            bild.rechteck(round(gx), round(gy), 2, 2, farbe)
        elif u >= FLUG:                             # schaut oben heraus
            bild.rechteck(ziel, 4 if i == 2 else 5, 2, 2 if i == 2 else 1, farbe)


bilder = szene("kammer", [],
    [eff("ausruf", SCHAUT + 10, 16, 52, 0), eff("frage", SCHAUT + 26, 18, 20, 0),
     eff("herz", 168, 30, 50, 0)],
    ende=240, hinten=hinten, extra=extra)

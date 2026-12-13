"""Ein Wunschzettel in einer Flasche treibt durch das winterliche Eismeer. Eine Robbe entdeckt ihn, balanciert die Flasche auf der Nase und bringt sie bis zum Nordpol."""
from szene import P, R, eff, fig, szene
from _winterbild import winterhimmel

NAME = "flaschenpost"
TITEL = "Die Flaschenpost"
MODELL = "Opus 5.5"

ROBBE, POL = 90, 185
WASSER, EIS, GLAS = (20, 50, 110), (230, 238, 250), (80, 180, 110)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=16)
        b.rechteck(0, 11, 64, 5, WASSER)
        b.rechteck(50, 10, 14, 2, EIS)
        for y in range(3, 10):                          # Nordpol-Stange
            b.setze(58, y, (230, 30, 40) if y % 2 else (255, 255, 255))
        b.setze(58, 2, (255, 210, 0))


def flasche(bild, x, y):
    bild.rechteck(x, y, 3, 1, GLAS)
    bild.setze(x + 3, y, (150, 100, 50))
    bild.setze(x + 1, y, (255, 255, 240))


def extra(bild, f, leer):
    if f < ROBBE:
        flasche(bild, round(-3 + f * 0.3), 11 + (f // 8) % 2 - 1)
    elif f < POL:
        x = round(24 + (f - ROBBE) * 0.26)
        flasche(bild, x, 6 + (f // 5) % 2)
    else:
        flasche(bild, 54, 9)


bilder = szene("kammer", [fig("robbe", P(ROBBE - 20, 10, y=16, **R), P(ROBBE, 22, y=12, **R), P(POL, 47, y=12, **R), P(POL + 10, 52, y=11, **R), P(240, 50, y=11, **R))],
               [eff("frage", ROBBE - 5, 20, 24, 2), eff("stern", POL, 15, 56, 5), eff("herz", POL + 20, 40, 48, 2)],
               ende=240, hinten=hinten, extra=extra)

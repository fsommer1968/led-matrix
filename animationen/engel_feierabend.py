"""Nach der Heiligen Nacht schweben drei müde Engel auf eine Wolke und legen sich schlafen. Einer schnarcht – und bei jedem Schnarcher steigt ein Sternchen auf."""
from szene import P, R, L, fig, schnarchen, sternchen, szene
from _winterbild import winterhimmel

NAME = "engel_feierabend"
TITEL = "Feierabend der Engel"
MODELL = "Opus 5.5"

LIEGEN = 110
LIEGEND = ([".fff...", "ghwwwww", "ghwwwww", ".fff..."], {"f": (110, 185, 255), "g": (255, 210, 0), "h": (214, 173, 143), "w": (255, 255, 255)})


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=16)
        for x0, y0, w, h in ((10, 11, 44, 3), (14, 9, 14, 2), (32, 8, 16, 3), (8, 12, 48, 2)):
            b.rechteck(x0, y0, w, h, (215, 220, 240))
        b.rechteck(10, 14, 44, 1, (170, 175, 205))


def extra(bild, f, leer):
    if f < LIEGEN:
        return
    zeilen, farben = LIEGEND
    for x in (14, 28, 42):
        bild.figur(x, 5, zeilen, farben, x == 42)
    schnarchen(bild, f, 18, 1)
    schnarchen(bild, f + 9, 46, 1)
    u = (f - LIEGEN) % 40
    if u < 30:
        sternchen(bild, 31 + (u // 8) % 2, 5 - u // 6, gross=u < 15)


S = dict(bewegung="schweben")
bilder = szene("kammer", [
    fig("engel", P(0, 17, y=-2, **S, **R), P(60, 17, y=8, **S, **R), P(LIEGEN, 17, y=8, **R)),
    fig("engel", P(10, 31, y=-3, **S, **L), P(75, 31, y=7, **S, **L), P(LIEGEN, 31, y=7, **L)),
    fig("engel", P(20, 70, y=1, **S, **L), P(90, 45, y=7, **S, **L), P(LIEGEN, 45, y=7, **L))],
    [], ende=240, hinten=hinten, extra=extra)

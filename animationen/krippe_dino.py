"""Die kleine Krippe steht auf der Kommode, Maria, Josef, Ochs und Esel um das Kind. Da stellt ein Kind seinen Dinosaurier dazu, und der Esel rückt höflich zur Seite."""
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "krippe_dino"
TITEL = "Der Dino in der Krippe"
MODELL = "Opus 5.5"

STELLT, RUECK = 64, 90
HOLZ, DACH, STALL = (120, 72, 36), (90, 50, 20), (70, 42, 18)
FIG = {"h": (214, 173, 143), "b": (40, 90, 220), "n": (140, 90, 40), "g": (150, 150, 160), "y": (255, 210, 0),
       "o": (110, 70, 40), "w": (230, 230, 230), "d": (40, 190, 60), "z": (255, 255, 255), "s": (230, 180, 0)}
MARIA = [".h.", "bbb", "bbb", "bbb"]
JOSEF = [".h.", "nnn", "nnn", "nnn"]
KRIPPE = [".y.", "nnn"]
OCHS = ["w...", "oooo", "oooo", "o..o"]
ESEL = ["g.g.", ".ggg", "gggg", "g..g"]
DINO = ["...dd.", "...ddz", "d.ddd.", ".dddd.", ".d..d."]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(16, 9, 30, 1, HOLZ)
        b.rechteck(17, 10, 28, 4, (90, 55, 28))
        for k in range(4):
            b.rechteck(23 - 2 * k, 1 + k, 18 + 4 * k, 1, DACH)
        b.rechteck(18, 5, 1, 4, STALL)
        b.rechteck(43, 5, 1, 4, STALL)
        b.setze(31, 0, (255, 220, 60))


def extra(bild, f, leer):
    bild.figur(22, 5, OCHS, FIG)
    bild.figur(27, 5, MARIA, FIG)
    bild.figur(30, 7, KRIPPE, FIG)
    bild.figur(34, 5, JOSEF, FIG)
    ex = round(zwischen(f, RUECK, RUECK + 10, 38, 36))
    bild.figur(ex, 5, ESEL, FIG, spiegeln=True)
    if f < STELLT:                                      # das Kind trägt den Dino
        kx = round(zwischen(f, 0, 40, -6, 12))
        bild.figur(kx + 3, 4, DINO, FIG)
    else:
        p = zwischen(f, STELLT, STELLT + 12, 0, 1)
        dx = round(15 + (40 - 15) * p)
        dy = round(4 + 0 * p - 4 * p * (1 - p) * 3)
        if f >= RUECK + 12:
            dx = round(zwischen(f, RUECK + 10, RUECK + 16, 40, 39))
        nick = 1 if f > RUECK + 30 and (f // 10) % 3 == 0 else 0
        bild.figur(dx, dy + nick, DINO, FIG)


bilder = szene("kammer", [
    fig("kind_gelb", P(0, -6, **R), P(40, 12, **R), P(STELLT + 14, 12, **R), P(RUECK + 16, 12, haltung="jubelt", bewegung="huepfen"), P(170, 12, **R), P(230, 12, **R)),
    fig("mama", P(140, 70, **L), P(162, 52, **L), P(230, 52, **L))],
    [eff("frage", RUECK - 4, 26, 38, 0), eff("stern", RUECK + 14, 16, 41, 0), eff("frage", 170, 24, 52, 0), eff("herz", 200, 34, 52, 0), eff("herz", 206, 30, 12, 0)],
    ende=230, hinten=hinten, extra=extra)

"""Im warmen Bau schlafen die Murmeltiere. Eines schaut nach, ob schon Frühling ist, und ist ganz schnell wieder unter der Decke."""
from basis import WEISS
from szene import L, P, R, eff, fig, schnarchen, szene, zwischen

NAME = "murmeltiere"
TITEL = "Die Murmeltiere"
MODELL = "Opus 5.5"

WACH, OBEN, ZURUECK, DRIN = 50, 112, 142, 176
SCHLAEFT = ["...bbbb..", ".bbbbbbb.", "bbbbbbbbb", "dbbbbblxb", "ddbbbblln"]
LAEUFT = [".....bb.", "bbbbbbxb", "bbbbbbln", "bbbbbbl.", ".d..d..."]
KOPF = [".bb.bb.", ".bbbbb.", "bxbbbxb", "bllnllb", ".bwwwb."]
F = {"b": (170, 110, 60), "d": (110, 65, 30), "l": (225, 185, 140), "x": (10, 10, 10), "n": (40, 15, 10), "w": WEISS}


def boden(b):
    b.rechteck(0, 0, 64, 16, (0, 0, 20))
    b.rechteck(0, 5, 64, 11, (70, 40, 22))      # die Erde
    b.rechteck(0, 4, 64, 2, (215, 225, 255))    # der Schnee
    b.rechteck(16, 9, 40, 6, (30, 15, 10))      # die Höhle
    b.rechteck(14, 10, 44, 4, (30, 15, 10))
    b.rechteck(5, 4, 5, 11, (30, 15, 10))       # der Gang nach oben
    b.rechteck(5, 11, 12, 4, (30, 15, 10))
    b.rechteck(16, 14, 40, 1, (190, 150, 60))   # Heu
    for x in range(17, 56, 3):
        b.setze(x, 13, (220, 180, 80))
    for x, y in ((14, 1), (30, 2), (47, 1), (58, 2)):
        b.setze(x, y, (200, 200, 220))


def hinten(bild, f, leer):
    boden(bild)
    boden(leer)


def extra(bild, f, leer):
    atmet = f // 16 % 2
    for n, x in enumerate((22, 46)):            # zwei schlafen immer
        bild.figur(x, 9 , SCHLAEFT, F)
        bild.rechteck(x, 11 + (atmet if n else 1 - atmet), 6, 3 - (atmet if n else 1 - atmet), (60, 90, 190))
    # das dritte
    if f < WACH or f >= DRIN:
        zittert = f // 2 % 2 if DRIN <= f < DRIN + 30 else 0
        bild.figur(34 + zittert, 9, SCHLAEFT, F)
        if f >= DRIN:
            bild.rechteck(33 + zittert, 10, 9, 4, (200, 40, 70))
        else:
            bild.rechteck(34, 11, 6, 3, (200, 40, 70))
    elif f < OBEN - 14:
        x = round(zwischen(f, WACH + 12, OBEN - 14, 33, 4))
        bild.figur(x, 9 - f // 4 % 2, LAEUFT, F, spiegeln=True)
        bild.rechteck(34, 12, 6, 2, (200, 40, 70))
    elif f < ZURUECK:
        y = round(zwischen(f, OBEN - 14, OBEN, 10, 1))
        bebt = f // 2 % 2 if f > OBEN + 14 else 0
        bild.figur(4 + bebt, y, KOPF, F)
        bild.rechteck(34, 12, 6, 2, (200, 40, 70))
    else:
        x = round(zwischen(f, ZURUECK + 6, DRIN, 4, 33))
        y = round(zwischen(f, ZURUECK, ZURUECK + 6, 1, 9))
        bild.figur(x, y, LAEUFT, F)
        bild.rechteck(34, 12, 6, 2, (200, 40, 70))
    for k in range(4):                          # oben schneit es
        yy = (f // 5 + k * 3) % 5
        bild.setze(20 + k * 13, yy, WEISS)
    if f < WACH - 4 or f > DRIN + 30:
        schnarchen(bild, f, 42, 5, WEISS)


bilder = szene("himmel", [], [eff("ausruf", OBEN + 8, 24, 14, 0)], ende=250, hinten=hinten, extra=extra)

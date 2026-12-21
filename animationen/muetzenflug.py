"""Beim Rodeln fliegt dem Kind die rote Mütze vom Kopf und segelt in hohem Bogen durch die Luft. Sie landet genau auf dem Kopf des Schneemanns, der nun viel fröhlicher aussieht."""
from szene import eff, gestalt, szene
from _winterbild import winterhimmel

NAME = "muetzenflug"
TITEL = "Die fliegende Mütze"
MODELL = "Opus 5.5"

SCHNEE, KANTE = (200, 215, 240), (240, 245, 255)
KIND, KF = gestalt("schneekind", "steht")
OHNE = [".ccc..", "ccccc."] + KIND[2:7]              # ohne Mütze: Haare statt Mütze
SITZT = KIND[:7]                                    # auf dem Schlitten sitzt nur der Oberkörper
SITZT_OHNE = OHNE[:7]
MUETZE = [".aaa.", "aaaaa"]
SCHLITTEN, SF = gestalt("schlitten")
MANN = ["...wwww...", "..wwwwww..", "..wawwaw..", "..wwwwwo..", "...wwww...", "..wwwwww..",
        ".wwwwwwww.", ".wwwkwwww.", ".wwwwwwww.", "..wwwwww.."]
MANN_F = {"w": (255, 255, 255), "a": (0, 0, 0), "o": (255, 150, 0), "k": (0, 0, 0)}
LACHT = [z for z in MANN[:4]] + ["...waaw..."] + MANN[5:]
HANG = 34
MX = 50                                             # Schneemann
LOS, VERLIERT, LANDET = 20, 60, 92


def hang_y(x):
    return 10 + max(0, min(HANG, x)) * 3 // HANG if x < HANG else 13


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
        for x in range(HANG):
            y = hang_y(x)
            b.rechteck(x, y, 1, 13 - y, SCHNEE)
            b.setze(x, y, KANTE)


def rodel_x(f):
    if f < LOS:
        return 0
    p = min(1, (f - LOS) / 70)
    return 0 + 34 * (1 - (1 - p) ** 2)


def extra(bild, f, leer):
    bild.figur(MX, 3, LACHT if f >= LANDET + 6 else MANN, MANN_F)
    # Schlitten mit Kind
    x = round(rodel_x(f))
    y = hang_y(x + 5)
    bild.figur(x + 2, y - 9, SITZT if f < VERLIERT else SITZT_OHNE, KF)
    bild.figur(x, y - 6, SCHLITTEN, SF)
    # die Mütze fliegt im Bogen zum Schneemann
    if VERLIERT <= f < LANDET:
        p = (f - VERLIERT) / (LANDET - VERLIERT)
        x0, y0 = round(rodel_x(VERLIERT)) + 2, hang_y(round(rodel_x(VERLIERT)) + 5) - 9
        mx = x0 + (MX + 3 - x0) * p
        my = y0 + (1 - y0) * p - 14 * p * (1 - p)
        bild.figur(round(mx), round(my), MUETZE, KF)
    elif f >= LANDET:
        bild.figur(MX + 3, 1, MUETZE, KF)


bilder = szene("kammer", [],
    [eff("ausruf", VERLIERT + 2, 14, 24, 0), eff("stern", LANDET, 14, MX + 5, 0), eff("herz", LANDET + 20, 40, MX - 4, 2)],
    ende=240, hinten=hinten, extra=extra)

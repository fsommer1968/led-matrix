"""Der Weihnachtsmann schnallt zum Ausliefern Ski an und rast mit dem Sack den Hang hinab. Er springt über die Schneekuppe und landet genau im Schornstein, nur der Sack bleibt oben auf dem Dach liegen."""
from szene import eff, szene
from _winterbild import winterhimmel

NAME = "weihnachtsmann_ski"
TITEL = "Mit Ski in den Schornstein"
MODELL = "Opus 5.5"

SCHNEE, KANTE = (200, 215, 240), (240, 245, 255)
WAND, DACH, STEIN, FENSTER = (60, 25, 30), (240, 245, 255), (120, 40, 30), (255, 190, 40)
# kleiner Weihnachtsmann auf Ski: Mütze mit Bommel, Gesicht mit Bart, roter Mantel, Ski
MANN = [".rrw..", ".rrr..", ".hhw..", "wrrrrh", ".rrr..", "kkkkkk"]
MF = {"r": (255, 0, 0), "w": (255, 255, 255), "h": (214, 173, 143), "k": (150, 150, 170)}
SACK = [".y.", "sss", "sss"]
SF = {"s": (150, 150, 175), "y": (255, 210, 0)}
SX = 53                                             # Schornstein (linke Kante, 3 breit)
LOS, KUPPE, LANDUNG = 30, 78, 106                   # Start, Absprung, im Schornstein


def hang_y(x):
    """Oberkante des Schnees: steiler Hang links, kleine Kuppe, dann flach."""
    if x < 26:
        return 6 + x * 6 // 26
    if x < 34:
        return 11 - (1 if 28 <= x < 32 else 0)
    return 13


def haus(b):
    b.rechteck(44, 9, 20, 4, WAND)
    for i in range(3):
        b.rechteck(43 + 2 * i, 8 - i, 22 - 4 * i, 1, DACH)
    b.rechteck(48, 10, 2, 2, FENSTER)
    b.rechteck(57, 10, 2, 2, FENSTER)


def schornstein(b):
    b.rechteck(SX, 5, 3, 3, STEIN)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        for x in range(34):
            y = hang_y(x)
            b.rechteck(x, y, 1, 13 - y, SCHNEE)
            b.setze(x, y, KANTE)
        haus(b)
        schornstein(b)


def bahn(f):
    """Untere Kante (Ski) des Weihnachtsmanns: (x, y)."""
    if f < LOS:
        return 1, hang_y(1)
    if f < KUPPE:                                   # den Hang hinab, immer schneller
        p = (f - LOS) / (KUPPE - LOS)
        x = 1 + 28 * p * p
        return x, hang_y(round(x)) + (1 if 28 <= x < 32 else 0) - (1 if 28 <= x < 32 else 0)
    p = min(1, (f - KUPPE) / (LANDUNG - KUPPE))     # Sprung im Bogen bis auf den Schornstein
    x = 29 + (SX - 2 - 29) * p
    y = 10 + (5 - 10) * p - 14 * p * (1 - p)
    return x, y


def extra(bild, f, leer):
    x, y = bahn(f)
    if f < LANDUNG:
        mx, my = round(x), round(y) - 5
        bild.figur(mx, my, MANN, MF)
        bild.figur(mx - 2, my + 1, SACK, SF)        # der Sack auf dem Rücken
        if f < LOS:                                 # schnallt die Ski an
            bild.setze(mx + (f // 5) % 6, my + 5, (255, 255, 255) if (f // 5) % 2 else MF["k"])
    else:
        u = f - LANDUNG
        if u < 14:                                  # rutscht in den Schornstein
            bild.figur(SX - 2, 0 + u // 2, MANN, MF)
            schornstein(bild)
        # der Sack bleibt oben auf dem Dach liegen
        p = min(1, u / 12)                          # kullert in kleinem Bogen nach links aufs Dach
        bild.figur(round(SX - 2 - 5 * p), round(2 + 2 * p - 4 * p * (1 - p)), SACK, SF)


bilder = szene("kammer", [],
    [eff("stern", KUPPE, 12, 32, 6), eff("rauch", LANDUNG + 12, 40, SX + 1, 4),
     eff("frage", LANDUNG + 30, 30, SX - 6, 0)],
    ende=240, hinten=hinten, extra=extra)

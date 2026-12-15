"""Gleich nach Mitternacht sausen zwei Kinder auf dem Schlitten unter dem bunten Feuerwerk den Hang hinunter. Unten nimmt der Schlitten eine Schneeschanze, fliegt mitten durch die Funken und landet im Schneehaufen, aus dem die Kinder jubelnd wieder auftauchen."""
from szene import P, R, blume, eff, fig, gestalt, szene, zwischen
from basis import WEISS

NAME = "rodeln_feuerwerk"
TITEL = "Rodeln unterm Feuerwerk"
MODELL = "Opus 5.5"

HANG, KANTE, HAUFEN = (60, 75, 130), (200, 215, 240), (190, 205, 235)
SCHLITTEN = gestalt("schlitten")
KIND_ROT, KIND_PINK = gestalt("kind_rot"), gestalt("kind_pink")      # oben aus dem Schlitten schauen nur Mütze, Gesicht, Jacke
LOS, SCHANZE, LANDUNG, AUFTAUCHEN = 40, 96, 120, 150
HX = 55                                             # Mitte des Schneehaufens


def hoehe(x):
    """Oberkante: Hang von links oben, kleine Schanze, dann flach."""
    if x < 30:
        return round(8 + 4 * x / 30)
    if x < 36:
        return round(12 - (x - 30) * 0.5)
    return 13


def haufen(b):
    for dx, oben in zip(range(-8, 9), (13, 12, 11, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 11, 12, 13)):
        b.rechteck(HX + dx, oben, 1, 16 - oben, HAUFEN)
        b.setze(HX + dx, oben, WEISS)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, (4, 6, 30))
        for sx, sy in ((30, 2), (8, 1), (20, 0)):
            b.setze(sx, sy, (150, 150, 190))
        for x in range(64):
            y = hoehe(x)
            b.rechteck(x, y, 1, 16 - y, HANG)
            b.setze(x, y, KANTE)


def fahrt(f):
    """Position (linke Kante, Unterkante) des Schlittens."""
    if f < LOS:
        x = 2
    elif f < SCHANZE:
        p = (f - LOS) / (SCHANZE - LOS)
        x = 2 + 28 * p * p                              # immer schneller
    else:
        p = min(1, (f - SCHANZE) / (LANDUNG - SCHANZE))
        x = 30 + (HX - 5 - 30) * p
        return round(x), round(10 - 3 * 4 * p * (1 - p) + p)
    return round(x), hoehe(round(x) + 5)


def extra(bild, f, leer):
    for t, x, y, farbe in ((10, 50, 3, (255, 0, 160)), (34, 40, 4, (0, 200, 255)), (60, 56, 3, (255, 220, 60)),
                           (84, 46, 3, (0, 220, 90)), (102, 44, 3, (255, 0, 160)), (160, 24, 4, (255, 220, 60)),
                           (180, 40, 3, (0, 200, 255)), (200, 12, 4, (255, 0, 160))):
        blume(bild, f, t, x, y, farbe, 4)
    if f < LANDUNG:
        x, y = fahrt(f)
        for k, (zeilen, farben) in ((7, KIND_PINK), (2, KIND_ROT)):
            bild.figur(x + k - 2, y - 7, zeilen[:5], farben)
        bild.figur(x, y - 5, *SCHLITTEN)
    haufen(bild)
    if LANDUNG <= f < LANDUNG + 14:                     # Schnee stiebt auf
        u = f - LANDUNG
        for k in range(7):
            bild.setze(HX - 6 + 2 * k, 8 - u // 2 - k % 2 + (u * u) // 40, WEISS)
    if LANDUNG + 6 <= f < AUFTAUCHEN:                   # nur noch die Schlittenkufe schaut heraus
        bild.setze(HX + 4, 9, (255, 170, 0))
        bild.setze(HX + 5, 8, (255, 170, 0))


bilder = szene("kammer", [
    fig("kind_rot", P(0, 52, y=20), P(AUFTAUCHEN, 52, y=20), P(AUFTAUCHEN + 10, 52, y=9, haltung="jubelt", **R),
        P(AUFTAUCHEN + 12, 52, y=9, haltung="jubelt", bewegung="huepfen", **R), P(240, 52, y=9, haltung="jubelt", **R)),
    fig("kind_pink", P(0, 59, y=21), P(AUFTAUCHEN + 6, 59, y=21), P(AUFTAUCHEN + 16, 59, y=9, haltung="jubelt", **R),
        P(AUFTAUCHEN + 18, 59, y=9, haltung="jubelt", bewegung="huepfen", **R), P(240, 59, y=9, haltung="jubelt", **R))],
    [eff("rauch", LANDUNG, 20, HX, 8), eff("herz", 200, 34, 45, 2)],
    ende=240, hinten=hinten, extra=extra)

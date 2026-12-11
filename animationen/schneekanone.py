"""Die Schneekanone lässt sich nicht mehr abstellen. Der Skilehrer verschwindet unter einem Berg und taucht als Schneemann wieder auf."""
import math

from basis import GELB, ROT, WEISS
from szene import L, P, R, eff, fig, gestalt, szene, zwischen

NAME = "schneekanone"
TITEL = "Die Schneekanone"
MODELL = "Opus 5.5"

AN, WILD, VOLL, RAUS = 36, 84, 150, 190
ZIEL = 18


def hoehe(x, f):
    """Höhe des Schneehaufens an der Stelle x."""
    gross = zwischen(f, AN + 14, VOLL, 0, 12)
    return max(0, round(gross - abs(x - ZIEL) ** 1.6 / 9))


def extra(bild, f, leer):
    laeuft = AN <= f < VOLL
    ruck = f // 2 % 2 if WILD < f < VOLL else 0
    x = 48 + ruck
    if laeuft:                                  # der Strahl
        dicht = 14 if f < WILD else 24
        for k in range(dicht):
            p = ((f * 2 + k * 17) % 50) / 50
            bx = 47 + (ZIEL - 47) * p + math.sin(k * 5) * 3 * p
            by = 6 - 6 * 4 * p * (1 - p) * 0.75 + (12 - hoehe(ZIEL, f) - 6) * p * p + math.cos(k * 3) * 1.5 * p
            bild.setze(bx, by, WEISS if k % 3 else (170, 190, 240))
    for px in range(0, 48):                     # der Haufen
        h = hoehe(px, f)
        if f >= RAUS:
            h = min(h, max(2, 13 - (f - RAUS) * 2))
        for k in range(h):
            bild.setze(px, 13 - k, WEISS if k == h - 1 else (185, 198, 235))
    # die Kanone
    bild.rechteck(x, 3, 3, 8, (0, 150, 200))
    bild.rechteck(x + 3, 4, 7, 6, (0, 110, 160))
    bild.rechteck(x, 3, 3, 1, (120, 220, 255))
    bild.rechteck(x + 1, 5, 1, 4, (10, 20, 40) if f // 2 % 2 and laeuft else (190, 200, 220))
    bild.rechteck(x + 2, 11, 2, 3, (90, 95, 115))
    bild.rechteck(x + 7, 10, 2, 4, (90, 95, 115))
    bild.setze(x + 8, 5, (0, 255, 90) if f < AN or f >= VOLL else (ROT if f // 4 % 2 else (90, 0, 0)))
    if f >= RAUS:                               # der Skilehrer als Schneemann
        z, farben = gestalt("schneemann")
        hopp = f // 6 % 2 if f > RAUS + 24 else 0
        bild.figur(ZIEL - 5, 14 - len(z) - hopp, z, farben)
        u = f - RAUS
        if u < 14:
            for k in range(8):
                bild.setze(ZIEL + (k - 3.5) * u * 0.6, 8 - u * 0.6 + u * u * 0.06, WEISS)


bilder = szene("schneefeld", [
    fig("skifahrer", P(0, ZIEL, **R), P(60, ZIEL, bewegung="huepfen", **R), P(WILD, ZIEL, bewegung="wackeln", **R), P(VOLL - 20, ZIEL)),
    fig("wichtel", P(0, 62, y=13, **L), P(WILD, 62, bewegung="wackeln", **L), P(VOLL, 62, **L), P(250, 62))],
    [eff("ausruf", WILD - 6, 16, 18, 2), eff("ausruf", WILD + 10, 20, 61, 0), eff("rauch", VOLL, 30, 52, 2), eff("frage", RAUS + 8, 24, 60, 0), eff("stern", RAUS + 6, 18, 28, 1)], ende=244, extra=extra)

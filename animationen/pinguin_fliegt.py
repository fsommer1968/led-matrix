"""Der Pinguin nimmt Anlauf, wirft sich auf den Bauch und rutscht über die verschneite Kuppe. Oben hebt er ab, flattert einen Augenblick wirklich durch die Luft und landet stolz jubelnd mitten auf dem Kopf des Eisbären."""
import math

from szene import P, R, L, eff, fig, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "pinguin_fliegt"
TITEL = "Der Pinguin fliegt"
MODELL = "Opus 5.5"

KUPPE, BX = 24, 44                                  # Mitte der Schneekuppe, linke Kante des Eisbären
SCHNEE, KANTE = (200, 215, 240), (240, 245, 255)
LOS, BAUCH, AB, LANDET, JUBEL = 46, 66, 86, 124, 140
FARBEN = gestalt("pinguin")[1]
STEHT = [".sssss..", ".sswksoo", ".swwws..", "sswwwss.", ".swwws..", ".ff.ff.."]
SCHRITT = STEHT[:5] + ["..f.ff.."]
OBEN = [".sssss..", "ssswksoo", "s.swws..", "..swws..", ".swwws..", ".ff.ff.."]    # Flügel hoch
UNTEN = [".sssss..", ".sswksoo", ".swwws..", ".swwws..", "sswwwss.", "s.ff.f.s"]   # Flügel runter
BAUCHLAGE = ["..sssssss...", "ffssssssskoo", ".fwwwwwwww.."]
LAUF = [(0, -9, 0), (34, 1, 0), (LOS, 1, 0), (BAUCH, 10, 0)]


def hoehe(x):
    return max(0, 5 - abs(x - KUPPE) // 2)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        for x in range(KUPPE - 9, KUPPE + 10):          # die Schneekuppe
            h = hoehe(x)
            if h:
                b.rechteck(x, 13 - h, 1, h, SCHNEE)
                b.setze(x, 13 - h, KANTE)
        zeilen, farben = gestalt("eisbaer")
        b.figur(BX, 7, zeilen, {**farben, "d": (150, 155, 185), "k": (90, 90, 110)}, spiegeln=True)   # schaut zum Pinguin


def extra(bild, f, leer):
    if f < BAUCH:                                       # watschelt heran, wartet, rennt los
        x = round(pfad(f, LAUF)[0])
        schnell = 2 if f >= LOS else 5
        zeilen = SCHRITT if (f // schnell) % 2 and not 34 <= f < LOS else STEHT
        bild.figur(x, 8, zeilen, FARBEN)
    elif f < AB:                                        # bäuchlings die Kuppe hinauf
        p = (f - BAUCH) / (AB - BAUCH)
        x = round(8 + (KUPPE - 6 - 8) * (1 - (1 - p) ** 2))
        bild.figur(x, 13 - hoehe(x + 6) - 2, BAUCHLAGE, FARBEN)
    elif f < LANDET:                                    # flattert durch die Luft
        p = (f - AB) / (LANDET - AB)
        x = KUPPE - 2 + (BX + 1 - KUPPE + 2) * p
        y = max(0, round(3 - p - 3.4 * math.sin(math.pi * p)))
        bild.figur(round(x), y, OBEN if (f // 3) % 2 else UNTEN, FARBEN)
    else:                                               # steht stolz auf dem Kopf des Bären
        zeilen = STEHT
        if f >= JUBEL and f < 214:
            zeilen = OBEN if (f // 5) % 2 else UNTEN
        bild.figur(BX + 1, 2, zeilen, FARBEN)


bilder = szene("kammer", [],
    [eff("ausruf", 104, 14, BX + 5, 1), eff("stern", LANDET, 8, BX - 2, 5), eff("herz", JUBEL + 6, 34, BX - 4, 4),
     eff("stern", JUBEL + 30, 10, BX + 10, 3), eff("herz", JUBEL + 44, 34, BX + 12, 4)],
    ende=240, extra=extra, hinten=hinten)

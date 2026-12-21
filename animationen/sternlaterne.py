"""Der Nachtwächter dreht um Mitternacht seine letzte Runde, da fällt eine Sternschnuppe genau in seine Laterne. Nun leuchtet sie bunt und sprüht kleine Sterne wie ein Feuerwerk."""
import math

from szene import eff, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "sternlaterne"
TITEL = "Die Sternlaterne"
MODELL = "Opus 5.5"

WACHE, WF = gestalt("nachtwaechter", "steht")
GEHT = [gestalt("nachtwaechter", "geht", k)[0] for k in range(2)]
# statt der Spitze trägt er oben am Stab eine Laterne
LATERNE = [".k.......", "lll......", "lll......"]
WACHE = LATERNE + WACHE[3:]
GEHT = [LATERNE + z[3:] for z in GEHT]
WF = dict(WF, k=(120, 120, 140), l=(200, 140, 30))
BUNT = ((255, 0, 0), (255, 200, 0), (0, 230, 80), (0, 200, 255), (190, 90, 255), (255, 0, 160))
WEG = [(0, -2, 0), (80, 24, 0), (176, 24, 0), (240, 46, 0)]
FALL, TREFFER = 62, 84                              # Sternschnuppe fällt in die Laterne
HAUS, DACH, FENSTER = (40, 20, 30), (220, 230, 250), (255, 190, 40)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        b.rechteck(46, 6, 14, 7, HAUS)
        for i in range(3):
            b.rechteck(45 + 2 * i, 5 - i, 16 - 4 * i, 1, DACH)
        b.rechteck(49, 8, 2, 2, FENSTER)
        b.rechteck(55, 8, 2, 2, FENSTER)


def extra(bild, f, leer):
    x = round(pfad(f, WEG)[0])
    lx, ly = x + 1, 2                               # Mitte der Laterne
    if FALL <= f < TREFFER:                         # Schnuppe mit Schweif, von rechts oben
        p = (f - FALL) / (TREFFER - FALL)
        sx, sy = 58 + (lx - 58) * p, -2 + (ly + 2) * p
        for k in range(5):
            bild.setze(sx + 2 * k, sy - k, mischen_grau(k))
            bild.setze(sx + 2 * k + 1, sy - k, mischen_grau(k + 1))
        bild.setze(sx, sy + 1, (255, 255, 230))
    bunt = f >= TREFFER
    farben = dict(WF, l=BUNT[(f // 5) % 6]) if bunt else WF
    laeuft = pfad(f + 1, WEG)[0] != pfad(f, WEG)[0]
    zeilen = GEHT[(f // 6) % 2] if laeuft else WACHE
    bild.figur(x, 0, zeilen, farben)
    if TREFFER <= f < TREFFER + 4:                  # Aufblitzen
        for dx, dy in ((-2, 0), (2, 0), (0, -2), (0, 2)):
            bild.setze(lx + dx, ly + dy, (255, 255, 255))
    if bunt:                                        # kleine Sterne sprühen im Bogen heraus
        for k in range(5):
            u = (f - TREFFER + k * 7) % 35
            w = k * 1.3 + (f - TREFFER) // 35
            dx, dy = u * 0.35 * math.cos(w), -u * 0.25 + u * u * 0.012
            if 0 < u < 32:
                bild.setze(lx + dx, ly + dy, BUNT[(k + f // 8) % 6])


def mischen_grau(k):
    return tuple(int(c * (1 - min(k, 4) * 0.2)) for c in (255, 255, 230))


bilder = szene("kammer", [],
    [eff("ausruf", TREFFER + 2, 16, 30, 3), eff("herz", 150, 24, 30, 3)],
    ende=240, hinten=hinten, extra=extra)

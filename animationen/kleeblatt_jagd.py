"""In der Silvesternacht weht ein Glücksklee über den verschneiten Hof, und der Hund und das Kind jagen ihm mit großen Sprüngen hinterher. Gerade als er vor ihnen zu Boden sinkt, schnappt ihn sich das Schwein, das die ganze Zeit ruhig dastand, und frisst ihn genüsslich auf."""
import math

from szene import P, R, L, eff, fig, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "kleeblatt_jagd"
TITEL = "Wer kriegt den Glücksklee?"
MODELL = "Opus 5.5"

KLEE = gestalt("kleeblatt")
LANDET, FRISST, WEG = 176, 188, 198
FLUG = [(0, -6, 1), (40, 10, 5), (50, 22, 1), (60, 24, 2), (80, 26, 6), (100, 24, 2), (120, 36, 5), (140, 30, 1), (160, 40, 4),
        (LANDET, 41, 8), (FRISST, 41, 8), (WEG, 45, 8)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def extra(bild, f, leer):
    if f < WEG:
        x, y = pfad(f, FLUG)
        if f < LANDET:                                  # flattert im Wind
            y += math.sin(f / 5)
        zeilen, farben = KLEE
        if f >= FRISST:                                 # wird ins Maul gezogen und immer kleiner
            k = (f - FRISST) * 4 // (WEG - FRISST)
            zeilen = [z[:5 - k] for z in zeilen[k // 2:5 - (k + 1) // 2]]
        bild.figur(round(x), round(y), zeilen, farben)


bilder = szene("kammer", [
    fig("hund", P(0, -14, **R), P(30, 0, **R), P(44, 8, bogen=7, **R), P(56, 16, **R), P(96, 18, **R), P(104, 18, bogen=8, **R),
        P(116, 26, **R), P(150, 28, **R), P(LANDET - 4, 32, **R), P(LANDET, 32, haltung="sitzt", **R), P(240, 32, haltung="sitzt", **R)),
    fig("kind_rot", P(0, -30, **R), P(40, -4, **R), P(60, 2, **R), P(70, 2, haltung="jubelt", bogen=6, **R), P(80, 6, **R),
        P(120, 10, **R), P(130, 10, haltung="jubelt", bogen=6, **R), P(140, 14, **R), P(LANDET, 18, **R), P(240, 18, **R)),
    fig("schwein", P(0, 54, **L), P(FRISST, 54, **L), P(FRISST + 2, 54, bewegung="wackeln", **L), P(WEG + 30, 54, bewegung="wackeln", **L),
        P(WEG + 32, 54, **L), P(240, 54, **L))],
    [eff("ausruf", FRISST - 2, 12, 54, 0), eff("frage", WEG, 34, 32, 1), eff("frage", WEG + 4, 30, 18, 1),
     eff("herz", WEG + 10, 36, 50, 0), eff("stern", WEG + 20, 30, 59, 1)],
    ende=240, hinten=hinten, extra=extra)

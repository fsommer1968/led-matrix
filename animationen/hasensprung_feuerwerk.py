"""Der Hase sitzt in der Silvesternacht im Schnee, und bei jeder Rakete, die über ihm platzt, hüpft er erschrocken in die Höhe. Die Raketen werden immer größer, und beim allergrößten Knall springt er so hoch wie noch nie, bevor ein goldener Funkenregen herabrieselt."""
import math

from szene import eff, gestalt, blume, szene
from _winterbild import winterhimmel

NAME = "hasensprung_feuerwerk"
TITEL = "Hasensprünge"
MODELL = "Opus 5.5"

HX, HY = 12, 6                                      # Hase (linke obere Ecke im Stehen)
# (Start, Spalte, Höhe des Knalls, Farbe, Radius, Sprunghöhe des Hasen)
RAKETEN = ((20, 46, 4, (255, 0, 160), 3, 2), (56, 38, 3, (0, 200, 255), 4, 3), (92, 52, 3, (120, 255, 80), 5, 4))
GROSS, KNALL = 146, 172                             # die große Rakete steigt langsam, dann der große Knall
SCHATTEN, GOLD = (150, 165, 205), (255, 190, 40)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def aufstieg(bild, f, t, dauer, x, y, dick=False):
    u = f - t
    if 0 <= u < dauer:
        yy = 12 - u * (12 - y) // dauer
        bild.setze(x, yy, (255, 230, 150))
        bild.setze(x, yy + 1, (255, 90, 0))
        if dick:
            bild.setze(x + 1, yy, (255, 230, 150))
            bild.setze(x + (u % 2), yy + 2 + u % 2, (255, 40, 20))


def extra(bild, f, leer):
    hoch, schreck = 0, False
    for t, x, y, farbe, r, h in RAKETEN:
        aufstieg(bild, f, t, 12, x, y)
        blume(bild, f, t + 12, x, y, farbe, r)
        u = f - t - 12
        if 0 <= u < 10:
            hoch, schreck = round(h * math.sin(math.pi * u / 10)), True
    aufstieg(bild, f, GROSS, KNALL - GROSS, 36, 5, dick=True)
    for k, (dx, dy, farbe, r) in enumerate(((0, -1, (255, 255, 230), 8), (-12, -1, (255, 40, 20), 6), (12, -2, (0, 200, 255), 6),
                                             (-6, -2, (255, 220, 0), 5), (18, 1, (255, 0, 160), 5))):
        blume(bild, f, KNALL + k * 3, 36 + dx, 5 + dy, farbe, r)
    u = f - KNALL
    gross = 0 <= u < 20
    if gross:                                           # der höchste Sprung von allen, lang gestreckt
        hoch = round(8 * math.sin(math.pi * u / 20))
    if 14 <= u < 60:                                    # goldener Funkenregen
        for k in range(10):
            v = (u - 14 - k * 2)
            if v >= 0 and 4 + v // 4 + k % 3 < 13:
                bild.setze(22 + k * 3 + (k % 2), 4 + v // 4 + k % 3, GOLD if (v // 2 + k) % 3 else (255, 255, 200))
    if hoch:
        bild.rechteck(HX + 1, 13, 6, 1, SCHATTEN)        # Schatten im Schnee
    if gross and hoch >= 2:
        bild.figur(HX - 1, 9 - hoch, *gestalt("hase", "satz"))
    elif schreck and hoch >= 2:
        zeilen, farben = gestalt("hase", "maennchen")    # gestreckt, die Ohren steil
        bild.figur(HX + 1, HY - 2 - hoch, zeilen, farben)
    elif 110 <= f < GROSS - 6 or f >= KNALL + 70:
        zeilen, farben = gestalt("hase", "frisst")      # zwischendurch knabbert er ruhig
        bild.figur(HX, HY, zeilen, farben)
    else:
        bild.figur(HX, HY - hoch, *gestalt("hase"))


bilder = szene("kammer", [],
    [eff("frage", GROSS + 4, 16, HX + 4, 0), eff("ausruf", KNALL + 21, 14, HX + 6, 0)],
    ende=240, hinten=hinten, extra=extra)

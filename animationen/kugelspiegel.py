"""Der Kater entdeckt sich in der großen roten Christbaumkugel und macht einen Buckel, und die Spiegelkatze macht auch einen. Vorsichtig stupst er die Kugel mit der Pfote an, sie schaukelt, und er flitzt davon."""
import math

from szene import eff, gestalt, szene
from _pfad import pfad

NAME = "kugelspiegel"
TITEL = "Die Spiegelkatze"
MODELL = "Opus 5.5"

WAND, LEISTE, BODEN = (45, 20, 55), (80, 40, 90), (33, 11, 0)
ZWEIG, NADEL, FADEN = (33, 11, 0), (0, 110, 25), (200, 200, 210)
ROT, GLANZ, KAPPE = (200, 0, 20), (255, 160, 160), (255, 200, 0)
KATER, KF = gestalt("kater", "steht")
GEHT = [gestalt("kater", "geht", k)[0] for k in range(2)]
BUCKEL, _ = gestalt("kater", "buckel")
TATZE, _ = gestalt("kater", "tatze", 1)
RENNT = [gestalt("kater", "rennt", k)[0] for k in range(2)]
AX, AY, R = 42, 0, 4                                # Aufhängung und Radius der Kugel
WEG = [(0, -12, 0), (40, 20, 0), (150, 20, 0), (152, 20, 0), (190, -14, 0), (240, -14, 0)]
SIEHT, BUCKEL_T, STUPST, FLIEHT = 44, 70, 120, 150
SPIEGEL = {"steht": ["o.oo", "oooo", "o..o"], "buckel": [".oo.", "oooo", "o..o"]}


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, WAND)
        b.rechteck(0, 11, 64, 2, LEISTE)
        b.rechteck(0, 13, 64, 3, BODEN)
        b.rechteck(32, 0, 22, 1, ZWEIG)             # Tannenzweig von oben
        for x in range(32, 54, 2):
            b.setze(x, 1, NADEL)


def kugel(bild, f):
    """Hängende Kugel; nach dem Stupser schaukelt sie langsam aus."""
    u = f - STUPST - 4
    w = 0.45 * math.sin(u / 5) * math.exp(-u / 50) if u > 0 else 0
    cx = AX + 9 * math.sin(w)
    cy = AY + 7 + 9 * (1 - math.cos(w))
    bild.linie(AX, 1, round(cx), round(cy) - R - 1, FADEN)
    bild.rechteck(round(cx) - 1, round(cy) - R - 1, 3, 1, KAPPE)
    bild.kreis(round(cx), round(cy), R, ROT)
    bild.setze(round(cx) + 2, round(cy) - 2, GLANZ)
    return round(cx), round(cy)


def extra(bild, f, leer):
    cx, cy = kugel(bild, f)
    x = round(pfad(f, WEG)[0])
    laeuft = pfad(f + 1, WEG)[0] != pfad(f, WEG)[0]
    if f >= 206:                                    # schaut vorsichtig noch einmal herein
        bild.figur(-8 + min(6, (f - 206) // 3), 6, KATER, KF)
    elif f >= FLIEHT:
        bild.figur(x, 8, RENNT[(f // 3) % 2], KF, spiegeln=True)
    elif laeuft:
        bild.figur(x, 6, GEHT[(f // 5) % 2], KF)
    elif BUCKEL_T <= f < STUPST:
        bild.figur(x, 6, BUCKEL, KF)
    elif STUPST <= f < STUPST + 10:
        bild.figur(x + 1, 6, TATZE, KF)
    else:
        bild.figur(x, 6, KATER, KF)
    # das Spiegelbild in der Kugel, solange er davorsteht
    if SIEHT <= f < FLIEHT:
        form = SPIEGEL["buckel" if BUCKEL_T <= f < STUPST else "steht"]
        for dy, z in enumerate(form):
            for dx, c in enumerate(z):
                if c == "o":
                    bild.setze(cx - 2 + dx, cy - 1 + dy, (255, 105, 0))


bilder = szene("kammer", [],
    [eff("frage", SIEHT + 4, 20, 26, 0), eff("ausruf", BUCKEL_T + 2, 14, 26, 0),
     eff("ausruf", FLIEHT - 4, 12, 24, 0), eff("frage", 214, 22, 3, 0)],
    ende=240, hinten=hinten, extra=extra)

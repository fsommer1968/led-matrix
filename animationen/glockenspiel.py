"""Auf dem Glockenspiel drehen sich die Figuren im Kreis. Nur der kleine Wichtel läuft vergnügt in die falsche Richtung."""
import math

from basis import GELB, ROT, WEISS
from szene import eff, gestalt, szene, P, R, fig

NAME = "glockenspiel"
TITEL = "Das Glockenspiel"
MODELL = "Opus 5.5"

FIGUREN = ["engel", "kind_rot", "kind_gelb", "schneemann", "wichtel"]
AB, BIS = 34, 222
GOLD, TIEF = (255, 190, 40), (170, 105, 10)


def hinten(bild, f, leer):
    for b in (bild, leer):                      # Turm mit Erker
        b.rechteck(14, 0, 36, 16, (92, 50, 40))
        b.rechteck(12, 14, 40, 2, (200, 120, 50))
        b.rechteck(16, 6, 32, 8, (12, 8, 22))
        b.rechteck(15, 5, 34, 1, (200, 120, 50))
        for x in (15, 48):
            b.rechteck(x, 6, 1, 8, (200, 120, 50))
        for x0 in (0, 52):                      # Dächer daneben
            b.rechteck(x0, 11, 12, 5, (60, 34, 34))
            b.rechteck(x0, 10, 12, 1, (205, 215, 240))


def extra(bild, f, leer):
    for k in range(5):                          # fünf Glocken
        x = 20 + k * 6
        laeutet = AB <= f < BIS and (f // 10) % 5 == (0, 2, 1, 4, 3)[k]
        dx = (1 if f // 5 % 2 else -1) if laeutet else 0
        bild.rechteck(x - 1 + dx, 1, 3, 2, GOLD)
        bild.rechteck(x - 2 + dx, 3, 5, 1, GOLD)
    if not AB <= f < BIS:
        return
    weg = (f - AB) * 0.44
    for k, name in enumerate(FIGUREN):
        if name == "wichtel":                   # er läuft den anderen entgegen
            x = 56 - (weg - 14) % 46 if weg >= 14 else 99
        else:
            x = 8 + (weg - k * 12) if weg - k * 12 < 48 else 99
        if not 8 <= x <= 56:
            continue
        z, farben = gestalt(name)
        z = z[-8:]
        links = round(x) - len(z[0]) // 2
        y = 14 - len(z) - (1 if name == "wichtel" and f // 6 % 2 else 0)
        for dy, zeile in enumerate(z):
            for q, c in enumerate(zeile if name != "wichtel" else zeile[::-1]):
                px = links + q
                if c != "." and 16 <= px < 48 and y + dy >= 6:
                    bild.setze(px, y + dy, farben[c])


bilder = szene("himmel", [
    fig("spatz", P(0, 57, y=9, **R), P(70, 57, y=9, bewegung="huepfen", **R), P(BIS, 57, y=9, **R), P(242, 57, y=9))],
    [eff("note", 50, 30, 8, 2), eff("note", 130, 30, 8, 2), eff("herz", 206, 24, 8, 2)], ende=242, hinten=hinten, extra=extra)

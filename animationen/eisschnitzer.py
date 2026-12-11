"""Aus dem Eisblock wird Stück für Stück ein Pinguin. Da kommt ein echter vorbei und hält die Figur für seinen Bruder."""
import math

from basis import WEISS
from szene import L, P, R, eff, fig, gestalt, szene, zwischen

NAME = "eisschnitzer"
TITEL = "Der Eisschnitzer"
MODELL = "Opus 5.5"

FERTIG = 130
EIS = {"b": (215, 245, 255), "f": (70, 160, 230), "k": (20, 70, 150), "m": (120, 200, 255), "o": (70, 160, 230), "p": (215, 245, 255), "s": (70, 160, 230), "w": (175, 225, 255)}


def extra(bild, f, leer):
    z, _ = gestalt("pinguin")
    x0, y0 = 31, 4
    weg = zwischen(f, 40, FERTIG, 0, 1)
    for dy in range(-1, 10):
        for dx in range(-3, 11):
            c = z[dy][dx] if 0 <= dy < len(z) and 0 <= dx < len(z[0]) else "."
            rang = ((dx * 37 + dy * 53) % 23) / 46 + (9 - dy) / 22   # von oben nach unten
            if c != "." and f >= FERTIG - 2:
                bild.setze(x0 + dx, y0 + dy, EIS[c])
            elif c != "." and weg > 0.5:
                bild.setze(x0 + dx, y0 + dy, EIS[c] if rang < weg else (90, 165, 225))
            elif c != "." or rang >= weg:
                hell = (dx + dy) % 7 == 0 or dy == -1 or dx == -3
                bild.setze(x0 + dx, y0 + dy, (165, 220, 255) if hell else (60, 130, 205))
    if 40 <= f < FERTIG and f % 12 < 8:         # Splitter
        u = f % 12
        for k in range(4):
            bild.setze(29 - u * (0.4 + k * 0.2), 8 - u * 0.5 + u * u * 0.09 + k % 2, (190, 235, 255))
    if FERTIG <= f < FERTIG + 60 and f // 4 % 3 == 0:
        px, py = ((33, 5), (37, 9), (34, 11))[f // 12 % 3]
        bild.setze(px, py, WEISS)


bilder = szene("schneefeld", [
    fig("kind_rot", P(4, -6, **R), P(30, 24, **R), P(38, 24, haltung="winkt", bewegung="wackeln", **R), P(FERTIG, 24, **R), P(FERTIG + 6, 18, haltung="jubelt", bewegung="huepfen", **R), P(FERTIG + 36, 14, **R), P(212, 14, haltung="jubelt", bewegung="huepfen", **R), P(254, 14)),
    fig("pinguin", P(150, 72, **L), P(182, 45, **L), P(190, 45, haltung="jubelt", bewegung="huepfen", **L), P(254, 45))],
    [eff("stern", FERTIG + 2, 24, 41, 3), eff("frage", 178, 16, 48, 0), eff("herz", 196, 24, 40, 1), eff("herz", 216, 24, 46, 1), eff("herz", 226, 22, 38, 1)], extra=extra)

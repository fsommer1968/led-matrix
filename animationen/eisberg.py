"""Ein Stück bricht vom Eisberg ab und macht eine große Welle. Der Pinguin surft auf seiner Scholle davon, und die Robbe gibt die Höchstnote."""
import math

from basis import WEISS, klein_text
from szene import eff, gestalt, szene, zwischen

NAME = "eisberg"
TITEL = "Der Surfer"
MODELL = "Opus 5.5"

MEER, KAMM = (0, 45, 120), (110, 180, 255)


def mitte(f):
    """Wo die Welle gerade ist."""
    return zwischen(f, 70, 190, 14, 88)


def wasser(f, x):
    y = 12 + 0.6 * math.sin((x * 2 + f) / 5)
    if 66 <= f < 190:
        hoch = zwischen(f, 66, 84, 0, 6) - zwischen(f, 150, 190, 0, 2)
        y -= hoch * math.exp(-((x - mitte(f)) / 6) ** 2)
    return round(y)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 8, 64, 8, (0, 0, 18))
        for y in range(2, 14):                  # Eisberg links
            breit = 4 + (y - 2) * 9 // 11
            b.rechteck(0, y, breit, 1, (215, 235, 255) if y < 6 else (140, 190, 240))
        for x, y in ((2, 5), (4, 8), (3, 11), (7, 9)):
            b.setze(x, y, (80, 140, 220))


def scholle(bild, x, y):
    bild.rechteck(x - 6, y, 13, 1, WEISS)
    bild.rechteck(x - 5, y + 1, 11, 1, (130, 180, 235))


def extra(bild, f, leer):
    if 36 <= f < 52:                            # es knackt
        for k in range(min(6, (f - 34) // 2)):
            bild.setze(6 + (k % 2), 4 + k, (0, 30, 90))
    if 44 <= f < 72:
        y = 3 + zwischen(f, 52, 66, 0, 12) ** 2 / 12
        bild.rechteck(9, round(y), 5, 6, (225, 240, 255))
        bild.rechteck(8, round(y) + 2, 1, 3, (170, 210, 250))
    b = [wasser(f, x) for x in range(64)]
    px = 34 if f < 92 else round(min(90, mitte(f) + 5 + zwischen(f, 92, 110, 34 - mitte(92) - 5, 0)))
    if f < 190:
        y = b[min(63, px)] - 1
        scholle(bild, px, y)
        faehrt = f >= 84
        z, farben = gestalt("pinguin", "jubelt" if faehrt else "steht", f // 4 % 2 if faehrt else 0)
        bild.figur(px - 4, y - len(z), z, farben, spiegeln=40 <= f < 84)
    for x in range(64):
        for y in range(b[x], 16):
            if not (f < 190 and abs(x - px) <= 6 and y == b[x] - 1):
                bild.setze(x, y, KAMM if y == b[x] else MEER)
    if 62 <= f < 84:                            # Platsch
        u = f - 62
        for k in range(8):
            bild.setze(12 + (k - 3.5) * u / 5, 11 - (6 + k % 3 * 2) * 4 * (u / 22) * (1 - u / 22) * 0.8, WEISS)
    if f >= 172:                                # die Robbe taucht auf und gibt die Note
        hoch = round(zwischen(f, 172, 184, 1, 6))
        z, farben = gestalt("robbe", "vorn")
        bild.figur(26, b[33] - hoch, z[:hoch], farben)
        if f >= 192:
            wipp = f // 8 % 2
            bild.rechteck(42, 1 + wipp, 11, 8, WEISS)
            bild.rechteck(47, 9 + wipp, 1, 4 - wipp, (150, 90, 30))
            klein_text(bild, 44, 2 + wipp, "10", (255, 0, 0))


bilder = szene("schneefeld", [], [eff("ausruf", 56, 18, 34, 0)], hinten=hinten, extra=extra)

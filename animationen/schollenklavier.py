"""Fünf Eisschollen schwimmen nebeneinander, der Pinguin hüpft darüber, und jede taucht wie eine Klaviertaste ein und klingt in ihrer Farbe. Er spielt immer schneller, und den tiefsten Ton am Schluss bläst der Wal."""
import math

from basis import mischen
from szene import eff, gestalt, szene
from _buehne import weich

NAME = "schollenklavier"
TITEL = "Das Schollenklavier"
MODELL = "Opus 5.6"

HIMMEL, WASSER, WASSER_D, EIS, EIS_D = (28, 42, 128), (20, 105, 185), (12, 72, 140), (235, 243, 255), (150, 185, 235)
FARBEN = [(255, 70, 80), (255, 175, 40), (90, 230, 100), (70, 200, 255), (225, 110, 255)]
NOTE = [".xx", ".x.", ".x.", "xx.", "xx."]
WAL, WAL_H, BAUCH, AUGE = (70, 95, 190), (110, 140, 230), (220, 230, 255), (12, 14, 36)
WALFORM = ["......wwwwwwwwww........", "...wwwwwwwwwwwwwwww.....", ".wwwwwwwwwwwwwwwwwwww..w", "wwwwwwwwwwwwwwwwwwwwwwww", "wbbbbbbbbbbwwwwwwwwwww..", ".bbbbbbbbbbbbbwwwww....."]
MITTE = [6, 19, 32, 45, 58]
TASTE = 11                                              # Oberkante der Schollen
TOENE = []                                              # (Bild der Landung, Scholle)
_t = 18
for _k, _dt in zip([0, 1, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 2], [14, 13, 12, 12, 11, 10, 10, 9, 9, 8, 8, 8, 8]):
    TOENE.append((_t, _k))
    _t += _dt
LETZT = TOENE[-1][0]
WALKOMMT, HOCH, BLAEST, ENDE = LETZT + 8, LETZT + 28, LETZT + 34, 248


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, HIMMEL)
        b.rechteck(0, 13, 64, 1, WASSER)
        b.rechteck(0, 14, 64, 2, WASSER_D)
        for x, y in ((8, 2), (27, 1), (52, 3)):
            b.setze(x, y, (240, 240, 210))


def gedrueckt(f, k):
    """0 bis 1: wie frisch die Taste k angeschlagen ist."""
    frisch = [1 - (f - t) / 16 for t, n in TOENE if n == k and 0 <= f - t < 16]
    return max(frisch, default=0)


def schollen(bild, f):
    for k, x in enumerate(MITTE):
        if k == 2 and f >= WALKOMMT:                    # die mittlere hebt gleich der Wal
            continue
        g = gedrueckt(f, k)
        y = TASTE + (1 if g > 0.45 else 0)
        weg = 0
        if f >= WALKOMMT and k in (1, 3):               # die Nachbarn weichen aus
            weg = round(3 * weich(f, WALKOMMT, HOCH)) * (-1 if k == 1 else 1)
        bild.rechteck(x - 5 + weg, y, 11, 1, FARBEN[k] if g > 0 else EIS)
        bild.rechteck(x - 4 + weg, y + 1, 9, 1, mischen(EIS_D, FARBEN[k], 0.7) if g > 0.45 else EIS_D)


def noten(bild, f):
    for t, k in TOENE:
        u = f - t
        if 0 <= u < 18:
            bild.figur(MITTE[k] + 5 if k < 4 else MITTE[k] - 9, max(0, 5 - u // 4), NOTE, {"x": FARBEN[k]})


def ort(f):
    """Mitte und Fußzeile des Pinguins."""
    if f < TOENE[0][0]:
        return MITTE[0], TASTE - 1
    for (t, a), (t2, b) in zip(TOENE, TOENE[1:]):
        if t <= f < t2:
            sprung = min(10, t2 - t)
            u = f - (t2 - sprung)
            if u < 0:
                return MITTE[a], TASTE - 1 + (1 if gedrueckt(f, a) > 0.45 else 0)
            p = u / sprung
            return MITTE[a] + (MITTE[b] - MITTE[a]) * p, TASTE - 1 - 6 * p * (1 - p)
    return MITTE[2], TASTE - 1


def wal_y(f):
    return round(15 - 6 * weich(f, WALKOMMT, HOCH))


def wal(bild, f):
    if f < WALKOMMT:
        return
    y = wal_y(f) + (1 if f > BLAEST and (f // 16) % 2 else 0)
    x = MITTE[2] - 12
    for dy, r in enumerate(WALFORM):
        if y + dy < 16:
            bild.figur(x, y + dy, [r], {"w": WAL, "b": BAUCH})
    if y + 3 < 16:
        bild.rechteck(x + 3, y + 3, 2, 1, AUGE)
        if f < BLAEST or (f // 20) % 2:
            bild.setze(x + 3, y + 3, (255, 255, 255))
    bild.rechteck(x + 6, y, 10, 1, WAL_H)
    for yy in range(14, 16):                            # Wasser davor
        bild.rechteck(x - 2, yy, 28, 1, WASSER_D if yy == 15 else WASSER)


def fontaene(bild, f):
    """Der tiefste Ton: eine Fontäne in allen Farben."""
    if f < BLAEST or f >= ENDE - 14:
        return
    x, y0, u = MITTE[2] - 6, wal_y(f) - 1, f - BLAEST
    for y in range(max(0, y0 - min(7, u)), y0 + 1):
        bild.setze(x, y, (225, 240, 255))
    for k, farbe in enumerate(FARBEN):                  # jede Farbe fällt in einem eigenen Bogen zurück
        for s in (-1, 1):
            for m in range(5):
                p = (u * 0.03 + m / 5) % 1
                if p <= u * 0.03:
                    weit = 2 + 2 * k
                    bild.setze(x + s * weit * p, y0 - 7 + (6 + k * 0.3) * p * p + 0.6 * k * (1 - p), farbe)


def extra(bild, f, leer):
    schollen(bild, f)
    noten(bild, f)
    wal(bild, f)
    fontaene(bild, f)
    x, y = ort(f)
    h = "steht"
    if f >= WALKOMMT:
        x, y = MITTE[2] + 3, min(y, wal_y(f) - 1 + (1 if f > BLAEST and (f // 16) % 2 else 0))
        h = "jubelt" if f >= HOCH else "steht"
    elif abs(x - MITTE[2]) < 1 and f >= LETZT:
        x = MITTE[2] + 3 * weich(f, LETZT, WALKOMMT)
    z, c = gestalt("pinguin_blau", h, (f // 6) % 2 if h == "jubelt" else 0)
    bild.figur(round(x) - 4, max(0, round(y) - len(z) + 1), z, c)


bilder = szene("kammer", [], [eff("ausruf", WALKOMMT + 2, 16, 44, 0)], ende=ENDE, hinten=hinten, extra=extra)

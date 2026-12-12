"""Draußen in der Kälte vereist die Wärmepumpe langsam. Dann taut sie ab, eine große Dampfwolke steigt auf, und die Nachbarskatze setzt sich genüsslich in die warme Luft."""
import math

from basis import WEISS
from szene import P, R, eff, fig, schnarchen, szene, zwischen

NAME = "waermepumpe"
TITEL = "Die Wärmepumpe taut ab"
MODELL = "Opus 5.5"

TAUEN, KATZE = 110, 130
EIS = [(36 + (k * 7) % 13, 4 + (k * 5) % 9) for k in range(24)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, (4, 6, 30))
        b.rechteck(0, 13, 64, 1, (215, 225, 250))
        b.rechteck(0, 14, 64, 2, (120, 130, 175))
        b.rechteck(50, 0, 14, 13, (130, 100, 90))       # die Hauswand
        b.rechteck(53, 3, 6, 5, (255, 200, 90))
        b.rechteck(35, 4, 14, 9, (200, 200, 210))       # die Wärmepumpe
        b.kreis(41, 8, 3, (60, 60, 70))
        b.rechteck(46, 6, 2, 1, (120, 120, 130))
        for sx, sy in ((5, 2), (20, 1), (28, 5), (12, 6)):
            b.setze(sx, sy, (150, 150, 190))


def extra(bild, f, leer):
    tempo = 0.35 if f < TAUEN or f > TAUEN + 40 else 0.05
    w = f * tempo
    for k in range(2):                                  # der Ventilator
        a = w + k * math.pi / 2
        bild.linie(round(41 - 2 * math.cos(a)), round(8 - 2 * math.sin(a)), round(41 + 2 * math.cos(a)), round(8 + 2 * math.sin(a)), (170, 170, 190))
    n = min(len(EIS), f // 4) if f < TAUEN else max(0, len(EIS) - (f - TAUEN) // 2)
    for x, y in EIS[:n]:                                # Reif und Eis
        bild.setze(x, y, (220, 240, 255))
    if f < TAUEN:
        for k in range(min(6, f // 16)):
            bild.setze(36 + 2 * k, 13, WEISS)
            bild.setze(36 + 2 * k, 12 - (k % 2), (220, 240, 255))
    if TAUEN <= f < TAUEN + 50:                         # die Dampfwolke
        u = f - TAUEN
        for k in range(14):
            r = 2 + u // 6 + k % 3
            x = 41 + round(r * math.cos(k)) - u // 10
            y = 4 - u // 8 + round(r * 0.6 * math.sin(k))
            bild.setze(x, y, (200, 200, 215))
    if f >= KATZE + 40 and f % 40 < 30:
        schnarchen(bild, f, 30, 4, (200, 200, 230))


bilder = szene("kammer", [
    fig("katze", P(KATZE - 30, -8, **R), P(KATZE, 26, **R), P(KATZE + 6, 26, haltung="sitzt", **R), P(244, 26, haltung="sitzt", **R))],
    [eff("frage", 80, 30, 41, 0), eff("rauch", TAUEN + 6, 40, 40, 2), eff("herz", KATZE + 12, 30, 26, 4), eff("stern", TAUEN + 50, 20, 41, 3)],
    ende=244, hinten=hinten, extra=extra)

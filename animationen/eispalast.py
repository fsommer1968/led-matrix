"""Kristall für Kristall wächst ein Eispalast aus dem Schnee. Da muss der kleine Drache niesen – und alles schmilzt dahin."""
import math

from basis import GELB, ORANGE, ROT, WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "eispalast"
TITEL = "Der Eispalast"
MODELL = "Opus 5.5"

# Türme: linke Kante, Breite, Höhe, Beginn
TUERME = [(34, 6, 7, 14), (52, 6, 7, 34), (40, 12, 6, 54), (38, 4, 10, 74), (50, 4, 10, 88), (43, 6, 13, 104)]
NIEST = 166
EIS, KANTE, TIEF = (95, 175, 240), (215, 245, 255), (40, 100, 190)


def extra(bild, f, leer):
    schmilzt = zwischen(f, NIEST + 8, NIEST + 34, 0, 1)
    for x, b, h, t in TUERME:
        hoch = h * zwischen(f, t, t + 18, 0, 1) * (1 - schmilzt)
        hoch = round(hoch)
        if hoch < 1:
            continue
        for y in range(hoch):
            schmal = max(0, (3 - y) // 1) if h >= 7 and hoch == h else 0
            schmal = min(schmal, b // 2 - (1 if b % 2 == 0 else 0))
            px, pb = x + schmal, b - 2 * schmal
            yy = 14 - hoch + y
            bild.rechteck(px, yy, pb, 1, EIS)
            bild.setze(px, yy, KANTE)
            bild.setze(px + pb - 1, yy, TIEF)
    if NIEST > f >= 124:                        # Tor und Fenster
        bild.rechteck(45, 10, 2, 4, (10, 20, 70))
        bild.setze(46, 6, GELB)
        for x in (36, 54):
            bild.setze(x, 10, GELB)
    if 124 <= f < NIEST:
        n = f // 8 % 5
        gx, gy = ((36, 8), (46, 3), (54, 8), (40, 6), (52, 6))[n]
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            bild.setze(gx + dx, gy + dy, WEISS)
    if NIEST <= f < NIEST + 16:                 # der Feuernieser
        lang = min(26, (f - NIEST) * 4)
        for k in range(lang):
            b = 1 + k // 6
            for dy in range(-b, b + 1):
                if (k + dy + f) % 3:
                    bild.setze(18 + k, 8 + dy, (GELB, ORANGE, ROT)[min(2, abs(dy) // 2 + (f + k) % 2)])
    if schmilzt > 0.5:                          # die Pfütze
        halb = round(13 * (schmilzt - 0.5) * 2)
        bild.rechteck(46 - halb, 14, 2 * halb, 1, (60, 140, 230))


bilder = szene("schneefeld", [
    fig("drache", P(112, -8, **R), P(138, 13, **R), P(150, 13, bewegung="wackeln", **R), P(NIEST - 2, 13, **R), P(NIEST, 13, bewegung="wackeln", **R), P(NIEST + 16, 12, **R), P(NIEST + 44, 12, **R), P(NIEST + 50, 12, **L), P(250, -8, **L))],
    [eff("stern", 122, 20, 46, 0), eff("ausruf", NIEST - 10, 10, 14, 0), eff("frage", NIEST + 36, 22, 14, 0)], ende=250, extra=extra)

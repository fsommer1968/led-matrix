"""Der Alphornbläser holt tief Luft. Der Ton ist so gewaltig, dass der ganze Schnee vom Dach rutscht."""
import math

from basis import GELB, WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "alphorn"
TITEL = "Das Alphorn"
MODELL = "Opus 5.5"

LUFT = [(20, 44), (84, 112)]
BLAST = [(44, 74), (112, 150)]
RUTSCHT = 128
MANN = ["..kkk..", ".kkkkk.", "..hha..", "..hhh..", ".rrwrr.", ".rrwrr.", ".rrwrh.", "..bbb..", "..b.b..", "..w.w..", "..k.k.."]
F = {"k": (70, 75, 100), "h": (235, 180, 140), "a": (20, 10, 10), "r": (220, 20, 40), "w": WEISS, "b": (110, 70, 30)}


def hinten(bild, f, leer):
    for b in (bild, leer):                      # das Schwarzwaldhaus
        b.rechteck(45, 8, 17, 6, (110, 60, 25))
        for k in range(6):
            b.rechteck(53 - 4 - k * 2, 3 + k, 9 + k * 4, 1, (85, 45, 20))
        b.rechteck(48, 10, 3, 3, (255, 200, 80))
        b.rechteck(56, 10, 3, 3, (255, 200, 80))


def extra(bild, f, leer):
    holt = next((zwischen(f, a, e, 0, 1) for a, e in LUFT if a <= f < e), 0)
    blaest = any(a <= f < e for a, e in BLAST)
    x, y = 3, 3
    bild.figur(x, y, MANN, F)
    if holt > 0.35:                             # die Backen, der Bauch
        bild.rechteck(x + 1, y + 4, 6, 3, (220, 20, 40))
        bild.setze(x + 5, y + 3, (255, 140, 120))
        if holt > 0.7:
            bild.rechteck(x + 5, y + 2, 2, 2, (255, 140, 120))
    if blaest:
        bild.rechteck(x + 4, y + 2, 2, 2, (255, 90, 80))
    zitter = 0
    # das Horn: langes Rohr bis zum Boden, vorn der aufgebogene Becher
    bild.linie(10, 6, 25, 12 - zitter, (200, 130, 60))
    bild.linie(10, 7, 25, 13 - zitter, (160, 95, 40))
    bild.rechteck(26, 11 - zitter, 2, 2, (200, 130, 60))
    bild.rechteck(28, 9 - zitter, 2, 4, (200, 130, 60))
    bild.rechteck(29, 8 - zitter, 1, 5, (235, 170, 90))
    if blaest:                                  # die Schallwellen
        for k in range(2):
            r = 3 + (f // 4 * 2 + k * 8) % 16
            for j in range(-2, 3):
                w = j * 0.25
                bild.setze(29 + r * math.cos(w), 8 + r * math.sin(w), GELB)
    # der Schnee auf dem Dach
    u = f - RUTSCHT
    if u < 0:
        bebt = f // 4 % 2 if f > BLAST[1][0] + 6 else 0
        for k in range(6):
            for s in (-1, 1):
                sx = 53 + s * (4 + k * 2)
                bild.rechteck(sx + (0 if s > 0 else -1), 2 + k - bebt, 2, 2, WEISS)
        bild.rechteck(50, 2 - bebt, 8, 1, WEISS)
    elif u < 14:
        for k in range(6):
            for s in (-1, 1):
                sx = 53 + s * (4 + k * 2 + u * 0.5)
                bild.rechteck(round(sx), min(13, 2 + k + u), 2, 2, WEISS)
    if u >= 10:                                 # der Haufen vor der Tür
        for px in range(37, 46):
            h = max(0, min(6, u - 10) - abs(px - 41))
            bild.rechteck(px, 14 - h, 1, h, WEISS)


bilder = szene("schneefeld", [
    fig("opa", P(156, 53, **L), P(164, 53, **L), P(172, 53, bewegung="wackeln", **L), P(220, 53, **L))],
    [eff("note", 52, 24, 36, 2), eff("note", 116, 24, 38, 1), eff("note", 134, 22, 34, 1), eff("ausruf", 160, 24, 48, 0), eff("frage", 194, 20, 6, 0)], ende=220, hinten=hinten, extra=extra)

"""Der kleine Kater sitzt vor dem Christbaum und tatzt nach der roten Kugel, die immer stärker schaukelt. Beim dritten Mal fällt sie herunter und kullert davon – der Kater hinterher, bis er sie gefangen hat."""
import math
from szene import L, P, R, eff, fig, szene

NAME = "kugel_katze"
TITEL = "Die Kugel muss weg"
MODELL = "Opus 5.5"

TATZEN = (40, 80, 118)
FALL = TATZEN[2] + 4


def extra(bild, f, leer):
    if f < FALL:
        stoss = max([0] + [k + 1 for k, t in enumerate(TATZEN) if f >= t])
        s = 0 if stoss == 0 else round(math.sin((f - TATZEN[stoss - 1]) / 3) * stoss * 0.7)
        bild.linie(38, 4, 38 + s, 6, (200, 200, 200))
        x, y = 38 + s, 7
    elif f < FALL + 8:
        x, y = 38 + (f - FALL) // 3, 7 + (f - FALL) * 5 // 8
    else:
        x, y = min(54, 40 + (f - FALL - 8) * 0.45), 12
    x = round(x)
    if x < 66:
        bild.rechteck(x - 1, y, 3, 2, (230, 20, 30))
        bild.setze(x - 1, y, (255, 150, 150))


T = TATZEN
bilder = szene("kammer", [
    fig("tannenbaum", P(0, 32), P(240, 32)),
    fig("kater", P(0, 66, **L), P(26, 46, **L), P(30, 46, haltung="sitzt", **L), P(T[0], 45, haltung="tatze", **L), P(T[0] + 8, 46, haltung="sitzt", **L),
        P(T[1], 45, haltung="tatze", **L), P(T[1] + 8, 46, haltung="lauert", **L), P(T[2], 44, haltung="tatze", **L), P(FALL + 10, 44, haltung="lauert", **R),
        P(FALL + 26, 46, haltung="rennt", **R), P(FALL + 50, 46, haltung="rennt", **R), P(FALL + 60, 46, haltung="lauert", **R), P(FALL + 70, 48, haltung="tatze", **R), P(FALL + 78, 47, haltung="sitzt", **R), P(240, 47, haltung="sitzt", **R))],
    [eff("frage", T[0] + 10, 20, 46, 3), eff("ausruf", FALL + 2, 16, 44, 3), eff("herz", FALL + 84, 30, 46, 3)],
    ende=240, extra=extra)

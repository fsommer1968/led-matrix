"""Die Kinder werfen mit Schneebällen auf einen Turm aus alten Dosen, und zwei Würfe sitzen. Der letzte Wurf geht daneben und trifft den Schneemann, dem der Hut davonfliegt."""
from szene import P, R, eff, fig, szene, ball
from _winterbild import winterhimmel

NAME = "dosenwerfen"
TITEL = "Dosenwerfen im Schnee"
MODELL = "Opus 5.5"

WUERFE = [(40, 38, 6), (95, 40, 9), (150, 57, 3)]
DOSEN = [(36, 10), (39, 10), (42, 10), (37, 7), (40, 7), (38, 4)]
FARBEN = ((200, 200, 210), (220, 40, 50), (40, 120, 220))


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
        b.rechteck(34, 13, 12, 1, (120, 75, 35))
        b.rechteck(54, 9, 6, 4, (240, 245, 255))        # Schneemann
        b.rechteck(55, 5, 4, 4, (240, 245, 255))
        b.setze(56, 6, (20, 20, 20))
        b.setze(58, 6, (20, 20, 20))


def extra(bild, f, leer):
    weg = sum(1 for t, *_ in WUERFE[:2] if f >= t + 15)
    for i, (x, y) in enumerate(DOSEN):
        if weg >= 1 and i >= 3:
            fall = min(3 * (f - WUERFE[0][0] - 15), 12)
            if fall >= 12 or i == 5:
                continue
            y += fall // 2
        if weg >= 2 and i < 3:
            continue
        bild.rechteck(x, y, 2, 3, FARBEN[i % 3])
    for t, x2, y2 in WUERFE:
        if t <= f < t + 15:
            ball(bild, f, t, 15, 16, 6, x2, y2)
    t3 = WUERFE[2][0] + 15
    if f < t3:
        bild.rechteck(54, 4, 6, 1, (20, 20, 25))
        bild.rechteck(55, 2, 4, 2, (20, 20, 25))
    elif f < t3 + 25:
        u = f - t3
        bild.rechteck(54 + u // 2, 4 - u // 3, 4, 1, (20, 20, 25))


bilder = szene("kammer", [
    fig("kind_rot", P(0, -4, **R), P(30, 12, **R), P(WUERFE[1][0] + 18, 12, **R), P(WUERFE[1][0] + 20, 12, haltung="jubelt", **R), P(WUERFE[2][0] - 5, 12, **R), P(240, 12, **R)),
    fig("kind_pink", P(0, -12, **R), P(30, 4, **R), P(WUERFE[0][0] + 18, 4, haltung="jubelt", **R), P(240, 4, haltung="jubelt", **R))],
    [eff("stern", WUERFE[0][0] + 14, 12, 38, 6), eff("stern", WUERFE[1][0] + 14, 12, 40, 9), eff("ausruf", WUERFE[2][0] + 16, 20, 56, 0), eff("frage", WUERFE[2][0] + 40, 30, 12, 0)],
    ende=240, hinten=hinten, extra=extra)

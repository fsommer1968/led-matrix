"""Kurz vor Mitternacht setzt das Kind dem Schneemann einen hohen Zylinder auf, und ein zweites Kind steckt ihm eine brennende Wunderkerze in den Zweigarm. Als das Feuerwerk losgeht, lüftet der Schneemann feierlich seinen Hut zum Gruß."""
from szene import P, R, L, blume, eff, fig, szene, zwischen
from _winterbild import winterhimmel

NAME = "schneemann_zylinder"
TITEL = "Der Schneemann im Zylinder"
MODELL = "Opus 5.5"

SX = 32                                             # Mitte des Schneemanns
HUT, BAND, GLANZ = (70, 70, 95), (255, 0, 30), (150, 150, 180)
ZWEIG, STAB, GLUT = (60, 26, 4), (110, 110, 120), (255, 255, 200)
FUNKEN = ((255, 240, 120), (255, 255, 255), (255, 170, 30))
WURF, AUF, STECK, KNALL = 52, 66, 112, 150
GRUSS = (KNALL + 12, KNALL + 52)


def zylinder(bild, x, y):
    """Hoher Hut, Krempe unten links bei (x, y)."""
    bild.rechteck(x, y, 6, 1, HUT)
    bild.rechteck(x + 1, y - 3, 4, 3, HUT)
    bild.rechteck(x + 1, y - 1, 4, 1, BAND)
    bild.rechteck(x + 1, y - 3, 4, 1, GLANZ)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def extra(bild, f, leer):
    for y in range(2, 5):                               # der Schneemann hat anfangs keinen Hut
        for x in range(SX - 4, SX + 4):
            if bild.px[y][x] == (70, 70, 85):
                bild.px[y][x] = leer.px[y][x]
    bild.linie(SX + 4, 9, SX + 7, 7, ZWEIG)             # Zweigarm
    if f < WURF:                                        # das Kind trägt den Hut über dem Kopf
        x = round(zwischen(f, 0, WURF - 8, -6, 18))
        zylinder(bild, x - 3, 5)
    elif f < AUF:                                       # Wurf in hohem Bogen auf den Kopf
        p = (f - WURF) / (AUF - WURF)
        zylinder(bild, round(15 + (SX - 3 - 15) * p), max(4, round(5 - p - 4 * p * (1 - p))))
    else:
        hoch = 0
        for t0 in GRUSS:                                # zweimal lüftet er feierlich den Hut (hebt und schwenkt ihn)
            u = f - t0
            if 3 <= u < 17:
                hoch = 1
        zylinder(bild, SX - 3 + hoch, 4 - hoch)
    if f < STECK:                                       # das zweite Kind bringt die Wunderkerze
        sx = round(zwischen(f, 70, STECK - 10, 69, SX + 9))
        sy = 10
    else:
        sx, sy = SX + 7, 7
    if f >= 70:
        bild.linie(sx, sy, sx, sy - 3, STAB)
        if f < 220:
            bild.setze(sx, sy - 3, GLUT)
            for k in range(6):
                u = (f + k * 3) % 8
                dx = ((k * 5) % 7 - 3) * u / 4
                bild.setze(sx + dx, sy - 3 - u * 0.6 + 0.08 * u * u, FUNKEN[(k + f // 3) % 3])
    blume(bild, f, KNALL, 58, 4, (255, 0, 160), 4)
    blume(bild, f, KNALL + 10, 6, 3, (0, 200, 255), 4)
    blume(bild, f, KNALL + 22, 57, 5, (255, 220, 60), 4)
    blume(bild, f, KNALL + 34, 7, 4, (0, 220, 90), 4)


bilder = szene("kammer", [
    fig("schneemann", P(0, SX, **R), P(240, SX, **R)),
    fig("kind_rot", P(0, -6, haltung="jubelt", **R), P(WURF - 8, 18, haltung="jubelt", **R), P(WURF + 14, 18, haltung="steht", **R),
        P(KNALL, 18, **R), P(KNALL + 2, 18, haltung="jubelt", bewegung="huepfen", **R), P(240, 18, haltung="jubelt", **R)),
    fig("kind_pink", P(0, 72, **L), P(70, 72, **L), P(STECK - 10, SX + 13, **L), P(STECK + 6, SX + 13, **L), P(STECK + 16, 48, **L),
        P(KNALL + 4, 48, **L), P(KNALL + 6, 48, haltung="jubelt", bewegung="huepfen", **L), P(240, 48, haltung="jubelt", **L))],
    [eff("stern", AUF, 14, SX, 1), eff("ausruf", STECK + 4, 14, SX - 9, 0), eff("herz", GRUSS[1] + 22, 30, 24, 2)],
    ende=240, hinten=hinten, extra=extra)

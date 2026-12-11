"""Die Strümpfe am Kamin füllen sich einer nach dem anderen. Nur aus dem mit dem Loch fällt alles wieder heraus – zur Freude der Maus."""
from basis import GELB, GRUEN, ROT, WEISS
from szene import L, P, R, eff, fig, szene

NAME = "kaminstruempfe"
TITEL = "Strümpfe am Kamin"
MODELL = "Opus 5.5"

SOCKE = ["wwww...", "rrrr...", "rrrr...", "rrrr...", "rrrrrr.", "rrrrrrr", ".rrrrr."]
PLATZ = [(6, (220, 0, 20)), (21, (0, 150, 60)), (36, (0, 100, 230)), (51, (200, 0, 160))]
DING = [(255, 190, 0), (255, 60, 60), (0, 200, 255), (0, 220, 90)]
# (Bild, Strumpf, Farbe)
FALL = [(14, 0, 0), (28, 0, 2), (44, 1, 1), (58, 1, 0), (76, 2, 3), (96, 2, 1), (116, 2, 0), (138, 3, 2), (152, 3, 3)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 1, 64, 2, (130, 62, 16))
        b.rechteck(0, 0, 64, 1, (200, 110, 40))


def ding(bild, x, y, farbe):
    bild.rechteck(x, y, 3, 3, farbe)
    bild.rechteck(x + 1, y, 1, 3, GELB if farbe != DING[0] else ROT)


def extra(bild, f, leer):
    for k, (t, s, d) in enumerate(FALL):
        u = f - t
        x = PLATZ[s][0]
        if 0 <= u < 8:
            ding(bild, x, -3 + u, DING[d])
        elif s == 2 and u >= 8:                 # fällt unten wieder heraus
            liegt = 11
            y = min(liegt, 8 + (u - 8) * 0.7)
            n = [q for q in FALL if q[1] == 2].index((t, s, d))
            zx = x - 1 + n * 4
            if f < 176 + n * 14:
                ding(bild, zx if y >= liegt else x + 1, round(y), DING[d])
    for s, (x, farbe) in enumerate(PLATZ):
        for b in (bild, leer):
            b.figur(x, 3, SOCKE, {"w": WEISS, "r": farbe})
        n = sum(f >= t + 8 for t, q, _d in FALL if q == s)
        if s != 2 and n:                        # ausgebeult
            bild.rechteck(x - 1, 5, 1, 2 + n, farbe)
            bild.rechteck(x + 4, 5, 1, 2, farbe)
            if n == 2:
                bild.rechteck(x + 1, 2, 2, 1, DING[(s + 1) % 4])
    for b in (bild, leer):
        b.rechteck(PLATZ[2][0] + 1, 9, 3, 1, (42, 14, 34))
        b.setze(PLATZ[2][0] + 2, 8, (42, 14, 34))


bilder = szene("kammer", [
    fig("maeuschen", P(90, -6, **R), P(118, 18, **R), P(134, 18, bewegung="wackeln", **R), P(150, 18, **R), P(172, 31, **R), P(180, 31, bewegung="huepfen", **R), P(206, 40, **R), P(216, 40, bewegung="huepfen", **R), P(230, 40, **L), P(252, 10, **L))],
    [eff("ausruf", 120, 16, 18, 4), eff("frage", 98, 18, 46, 10), eff("herz", 182, 24, 30, 6), eff("herz", 212, 24, 44, 6)], ende=252, hinten=hinten, extra=extra)

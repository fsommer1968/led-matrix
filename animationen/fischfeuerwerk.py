"""Unter dem Eis sehen drei Fische das Silvesterfeuerwerk und staunen. Da pusten sie im gleichen Takt Blasen, und die zerplatzen unter der Eisdecke genauso bunt wie die Raketen am Himmel darüber."""
from szene import eff, szene
from _pfad import pfad
from basis import mischen

NAME = "fischfeuerwerk"
TITEL = "Das Feuerwerk der Fische"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, EIS, WASSER, GRUND = (4, 4, 24), (235, 242, 255), (120, 190, 245), (0, 40, 105), (0, 26, 72)
FISCH = [".ffff.f", "fkfffff", ".bbbb.f"]
FISCH2 = [".ffff..", "fkfffff", ".bbbb.."]
AUF = ["fffff.f", ".kfffff", ".bbbb.f"]            # das Maul oben, er pustet
BAUCH = ((255, 200, 120), (255, 245, 170), (255, 190, 220))
FARBE = ((255, 110, 0), (255, 215, 0), (255, 80, 170))
PINK, BLAU, GELB, GRUEN, LILA, ROT = (255, 0, 160), (0, 200, 255), (255, 200, 0), (0, 230, 80), (190, 90, 255), (255, 50, 20)
PLATZ = (9, 30, 51)                                 # hier schwebt je ein Fisch (Maul)
STEIGT = 14                                         # so lange steigen Rakete und Blase
# (Start, Platz, Farbe, pusten die Fische schon mit?)
SCHUESSE = ((14, 1, PINK, 0), (52, 0, BLAU, 1), (88, 2, GELB, 1), (124, 1, GRUEN, 1),
            (164, 0, LILA, 1), (164, 1, ROT, 1), (164, 2, BLAU, 1), (200, 0, GELB, 1), (200, 1, PINK, 1), (200, 2, GRUEN, 1))


def bluete(bild, f, t, x, y, farbe, r):
    """Kleine Blüte: ein Punkt, ein Stern, dann ein Kranz mit r = 2 oder 3; sie verglüht."""
    u = f - t
    if not 0 <= u < 26:
        return
    c = mischen((0, 0, 0), farbe, 1 if u < 16 else 0.5 if u < 21 else 0.25)
    if u < 3:
        punkte = [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)]
    elif r == 2 or u < 6:
        punkte = [(2, 0), (-2, 0), (0, 2), (0, -2), (1, 1), (-1, 1), (1, -1), (-1, -1)]
    else:
        punkte = [(3, 0), (-3, 0), (0, 3), (0, -3), (2, 2), (-2, 2), (2, -2), (-2, -2), (1, 0), (-1, 0), (0, 1), (0, -1)]
    for dx, dy in punkte:
        bild.setze(x + dx, y + dy, c)
    if u < 12:
        bild.setze(x, y, (255, 255, 255))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 6, HIMMEL)
        b.rechteck(0, 6, 64, 1, SCHNEE)
        b.rechteck(0, 7, 64, 1, EIS)
        b.rechteck(0, 8, 64, 8, WASSER)
        b.rechteck(0, 15, 64, 1, GRUND)


def extra(bild, f, leer):
    for start, i, farbe, mit in SCHUESSE:
        x = PLATZ[i] + 1
        u = f - start
        if 0 <= u < STEIGT:                         # die Rakete
            p = u / STEIGT
            rx, ry = x + 6 - 6 * p, 5 - 3 * p
            bild.setze(rx, ry, (255, 255, 255))
            bild.setze(rx + 1, ry + 1, (255, 130, 0)) if ry < 4.4 else None
            if mit:                                 # die Blase im gleichen Takt
                y = 12 - round(2.4 * p)
                hell = mischen(farbe, (255, 255, 255), 0.55)
                if u < 4:
                    bild.rechteck(x, y, 2, 2, hell)
                else:
                    for dx, dy in ((0, 0), (1, 0), (-1, 1), (2, 1), (0, 2), (1, 2)):
                        bild.setze(x + dx, y - 1 + dy, hell)
                    bild.setze(x, y, farbe)
                    bild.setze(x + 1, y, farbe)
        bluete(bild, f, start + STEIGT, x, 2, farbe, 3)
        if mit:
            bluete(bild, f, start + STEIGT, x, 10, farbe, 2)
    # die Fische
    for i, farbe in enumerate(FARBE):
        x0 = PLATZ[i]
        x, y = pfad(f, [(0, x0 + (14, 20, 26)[i] - 8, 13), (12, x0, 13), (240, x0, 13)])
        pustet = any(mit and j == i and s - 3 <= f < s + 6 for s, j, _, mit in SCHUESSE)
        freut = any(j == i and mit and s + STEIGT <= f < s + STEIGT + 16 for s, j, _, mit in SCHUESSE)
        zeilen = AUF if pustet else FISCH2 if (f // 4 + i) % 2 else FISCH
        wackelt = (0, 1, 0, -1)[(f // 3) % 4] if freut else 0
        bild.figur(round(x) + wackelt, 13, zeilen, {"f": farbe, "b": BAUCH[i], "k": (0, 0, 0)})


bilder = szene("kammer", [],
    [eff("ausruf", 32, 16, 39, 8)],
    ende=240, hinten=hinten, extra=extra)

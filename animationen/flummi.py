"""Das Kind packt ein kleines Geschenk aus, und heraus springt ein Flummi, der kreuz und quer durch die Stube hüpft und die Kugeln am Christbaum zum Schaukeln bringt. Der Hund jagt ihm vergeblich nach, und zuletzt hüpft der Ball mit einem großen Satz genau zurück in seine Schachtel."""
import math

from szene import P, R, L, eff, fig, gestalt, szene
from _baum_klein import baum, kugeln
from _pfad import pfad

NAME = "flummi"
TITEL = "Der Flummi"
MODELL = "Opus 5.5"

BALL = (255, 0, 160)
KASTEN = {"g": (255, 180, 0), "r": (220, 0, 20), "d": (60, 30, 0)}
ZU = ["..r..", "ggrgg", "ggrgg", "ggrgg", "ggrgg"]          # Schleife, Deckel, Schachtel
OFFEN = ["gdddg", "ggrgg", "ggrgg"]
DECKEL = ["ggrgg"]
KX, KY = 13, 9                                      # linke obere Ecke der geschlossenen Schachtel
BX, BO, BU = 55, 4, 11                              # Christbaum
AUF, TRIFFT, DRIN, JUBEL = 36, 78, 170, 178
# Sprünge des Balls: (Bild, linke Kante, obere Zeile, Bogenhöhe bis hierher)
SPRUENGE = [(40, 14, 10, 0), (50, 21, 12, 6), (66, 43, 12, 9), (TRIFFT, 49, 7, 4), (90, 43, 12, 0), (106, 19, 12, 9),
            (128, 44, 12, 13), (138, 46, 12, 4), (148, 45, 12, 4), (DRIN, 14, 11, 11)]
# Weg des Hundes: (Bild, linke Kante, schaut links?)
JAGD = [(60, 24, False), (66, 24, False), (90, 27, False), (98, 27, True), (108, 22, True), (112, 22, False), (134, 28, False),
        (148, 29, False), (158, 29, True), (176, 20, True)]
HUND = gestalt("hund")[1]


def ball(f):
    """Ort des Flummis (linke Kante, obere Zeile) oder None, solange er in der Schachtel steckt."""
    if f < SPRUENGE[0][0]:
        return None
    for (t0, x0, y0, _h), (t1, x1, y1, h) in zip(SPRUENGE, SPRUENGE[1:]):
        if f < t1:
            p = (f - t0) / (t1 - t0)
            return x0 + (x1 - x0) * p, y0 + (y1 - y0) * p - h * 4 * p * (1 - p)
    return SPRUENGE[-1][1], SPRUENGE[-1][2]


def schaukeln(f):
    u = f - TRIFFT
    if 0 <= u < 44:
        return round(1.6 * math.sin(u / 2.2) * (1 - u / 44))
    return 0


def hinten(bild, f, leer):
    for b in (bild, leer):
        baum(b, BX, BO, BU)
    kugeln(leer, BX, BO, BU)
    kugeln(bild, BX, BO, BU, schaukeln(f))


def hund(bild, f):
    """Der Hund liegt erst da, springt auf, als der Ball über ihn fliegt, und jagt ihm vergeblich hinterher."""
    if f < JAGD[0][0] - 2:
        bild.figur(24, 9, gestalt("hund", "liegt")[0], HUND, spiegeln=True)
        return
    if f >= JAGD[-1][0] + 2:
        bild.figur(20, 6, gestalt("hund", "sitzt")[0], HUND, spiegeln=True)
        return
    x = round(pfad(f, [(t, x, 0) for t, x, _l in JAGD])[0])
    links = [l for t, _x, l in JAGD if t <= f][-1] if f >= JAGD[0][0] else False
    laeuft = x != round(pfad(f - 3, [(t, x, 0) for t, x, _l in JAGD])[0])
    bx, by = ball(f)
    hops = 2 if x - 2 <= bx <= x + 13 and by <= 3 else 0  # schnappt nach dem Ball hoch über sich
    zeilen = gestalt("hund", "geht" if laeuft else "steht", (f // 3) % 2 if laeuft else 0)[0]
    bild.figur(x, 8 - hops, zeilen, HUND, spiegeln=links)


def extra(bild, f, leer):
    hund(bild, f)
    zeilen, farben = OFFEN if f >= AUF else ZU, KASTEN
    if f >= AUF:                                        # Deckel fliegt im Bogen nach links auf den Boden
        p = min(1, (f - AUF) / 14)
        bild.figur(round(KX - 13 * p), round(KY + 1 + 3 * p - 9 * math.sin(math.pi * p)), DECKEL, KASTEN)
    b = ball(f)
    if b and f >= DRIN:                                 # liegt wieder in der Schachtel
        bild.rechteck(KX + 1, 10, 2, 2, BALL)
    bild.figur(KX, KY + (2 if f >= AUF else 0), zeilen, farben)
    if b and f < DRIN:
        bild.rechteck(round(b[0]), round(b[1]), 2, 2, BALL)


bilder = szene("kammer", [
    fig("kind_rot", P(0, 9, **R), P(JUBEL, 9, **R), P(JUBEL + 1, 9, haltung="jubelt", **R), P(240, 9, haltung="jubelt", **R))],
    [eff("ausruf", 56, 12, 26, 2), eff("frage", DRIN + 10, 40, 26, 1), eff("herz", JUBEL + 6, 30, 9, 2)],
    ende=240, extra=extra, hinten=hinten)

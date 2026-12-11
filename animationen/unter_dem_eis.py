"""Ein Kind läuft Schlittschuh, und unter dem Eis schwimmen die Fische neugierig mit. Als es hinfällt, schauen sich alle an."""
import math

from basis import GELB, ORANGE, ROT, WEISS
from szene import L, P, R, eff, fig, gestalt, szene, zwischen

NAME = "unter_dem_eis"
TITEL = "Unter dem Eis"
MODELL = "Opus 5.5"

FALL = 112
FISCHE = [((255, 120, 0), -4, 10), ((255, 200, 0), -11, 12), ((0, 220, 160), -17, 10), ((255, 60, 120), -9, 14), ((120, 160, 255), -22, 13)]
KREIS = [(24, 11), (30, 13), (37, 11), (43, 13), (49, 11)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 8, 64, 8, (0, 24, 74))
        b.rechteck(0, 8, 64, 1, (170, 215, 250))
        b.rechteck(0, 9, 64, 1, (70, 130, 190))
        for x in (5, 8, 57):                    # Wasserpflanzen
            b.rechteck(x, 12 + x % 2, 1, 4, (0, 110, 70))


def kind_x(f):
    return zwischen(f, 14, FALL - 12, -8, 24) if f < FALL - 12 else zwischen(f, FALL - 12, FALL + 4, 24, 34)


def fisch(bild, x, y, farbe, links, f):
    s = -1 if links else 1
    x, y = round(x), round(y)
    for dx, h in ((-1, 0), (0, 1), (1, 1), (2, 0)):
        bild.rechteck(x + s * dx, y - (h if dx else h), 1, 1 + h * (2 if dx in (0, 1) else 1), farbe)
    auf = f // 5 % 2
    bild.setze(x - s * 2, y - auf, farbe)
    bild.setze(x - s * 2, y + auf, farbe)
    bild.setze(x + s, y, (0, 0, 0))


def extra(bild, f, leer):
    for k, (farbe, hinter, y) in enumerate(FISCHE):
        mit = min(1, max(0, (f - 24 - k * 5) / 10))
        x = kind_x(f) + hinter
        if f < FALL:
            fisch(bild, x - 10 * (1 - mit), y + 0.8 * math.sin(f / 7 + k * 2), farbe, False, f + k)
        elif f < 226:
            p = zwischen(f, FALL, FALL + 24, 0, 1)
            zx, zy = KREIS[k]
            x0 = kind_x(FALL) + hinter
            fisch(bild, x0 + (zx - x0) * p, y + (zy - y) * p + (0.6 * math.sin(f / 8 + k) if p == 1 else 0), farbe, p == 1 and zx > 36, f + k)
        else:
            zx, zy = KREIS[k]
            fisch(bild, zx + (f - 226) * 2, zy, farbe, False, f + k)
    if FALL <= f < 204:                         # das Kind liegt auf dem Eis
        z, farben = gestalt("kind_rot", liegend=True)
        bild.figur(31, 8 - len(z), z, farben)
    if f > FALL + 40 and f < 220:               # Luftblasen
        for k in range(3):
            y = 15 - (f / 3 + k * 4) % 6
            bild.setze(28 + k * 9, y, (120, 190, 240))


bilder = szene("himmel", [
    fig("kind_rot", P(14, -8, y=7, **R), P(FALL - 12, 24, y=7, **R), P(FALL, 32, y=7, haltung="jubelt", bewegung="wackeln", **R)),
    fig("kind_rot", P(204, 34, y=7, **R), P(212, 34, y=7, haltung="winkt", **R), P(226, 34, y=7, **R), P(250, 70, y=7, **R))],
    [eff("ausruf", FALL - 2, 16, 34, 0), eff("frage", 134, 22, 26, 0), eff("herz", 168, 30, 36, 1), eff("herz", 182, 26, 28, 2)], ende=250, hinten=hinten, extra=extra)

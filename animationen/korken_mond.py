"""Plopp, der Sektkorken fliegt bis zum Mond und trifft ihn mitten aufs Auge. Der Mond spuckt ihn postwendend zurück."""
import math

from basis import GELB, GOLD, WEISS
from szene import L, P, R, eff, fig, szene, sternchen, zwischen

NAME = "korken_mond"
TITEL = "Korken zum Mond"
MODELL = "Opus 5.5"

PLOPP, TRIFFT, SPUCKT, ZURUECK = 66, 92, 158, 176
MX, MY = 51, 6
KORK = (215, 150, 80)


def extra(bild, f, leer):
    ruck = f // 2 % 2 if 30 < f < PLOPP else 0
    x = 15 + ruck                               # die Flasche
    bild.rechteck(x, 8, 4, 6, (0, 130, 50))
    bild.rechteck(x + 1, 5, 2, 3, (0, 130, 50))
    bild.rechteck(x + 1, 5, 2, 1, GOLD)
    bild.rechteck(x, 10, 4, 2, (235, 225, 180))
    bild.setze(x, 8, (120, 255, 150))
    if f < PLOPP:
        bild.rechteck(x + 1, 3, 2, 2, KORK)
    elif f < PLOPP + 40:                        # der Sekt schäumt heraus
        for k in range(8):
            u = (f + k * 5) % 18
            s = -1 if k % 2 else 1
            bild.setze(16.5 + s * u * 0.35, 4 - u * 0.5 + u * u * 0.05, (255, 240, 170))
    # der Mond mit Gesicht
    bebt = f // 2 % 2 if TRIFFT <= f < TRIFFT + 16 else 0
    mx = MX + bebt
    for b in (bild, leer):
        b.kreis(mx if b is bild else MX, MY, 6, (255, 230, 120))
    for dx, dy in ((-4, -3), (3, 3), (4, -2)):
        bild.setze(mx + dx, MY + dy, (215, 185, 80))
    dunkel = (70, 50, 10)
    if f < TRIFFT:
        bild.rechteck(mx - 3, MY - 2, 2, 2, dunkel)
        bild.rechteck(mx + 2, MY - 2, 2, 2, dunkel)
        bild.rechteck(mx - 1, MY + 3, 3, 1, dunkel)
        bild.setze(mx - 2, MY + 2, dunkel)
        bild.setze(mx + 2, MY + 2, dunkel)
    else:
        bild.rechteck(mx - 4, MY - 3, 4, 4, (120, 60, 190))  # das blaue Auge
        bild.rechteck(mx - 3, MY - 1, 2, 1, dunkel)
        bild.rechteck(mx + 2, MY - 2, 2, 2, dunkel)
        bild.linie(mx + 1, MY - 4, mx + 4, MY - 3, dunkel)
        if SPUCKT - 14 <= f < SPUCKT:
            bild.rechteck(mx - 6, MY + 1, 3, 3, (255, 190, 90))  # volle Backe
        elif SPUCKT <= f < SPUCKT + 12:
            bild.rechteck(mx - 3, MY + 2, 3, 3, dunkel)
        else:
            bild.rechteck(mx - 2, MY + 3, 5, 1, dunkel)
            bild.setze(mx - 2, MY + 4, dunkel)
            bild.setze(mx + 2, MY + 4, dunkel)
    # der Korken fliegt hin und zurück
    if PLOPP <= f < TRIFFT:
        p = (f - PLOPP) / (TRIFFT - PLOPP)
        kx, ky = 16 + (MX - 5 - 16) * p, 3 + 2 * p - 5 * 4 * p * (1 - p) * 0.4
    elif TRIFFT <= f < TRIFFT + 10:
        kx, ky = MX - 4, MY - 2
    elif SPUCKT <= f < ZURUECK:
        p = (f - SPUCKT) / (ZURUECK - SPUCKT)
        kx, ky = MX - 4 + (7 - MX + 4) * p, MY + 2 + (4 - MY - 2) * p
    elif ZURUECK <= f < ZURUECK + 18:
        u = f - ZURUECK
        kx, ky = 7 + u * 0.4, 4 - u * 0.6 + u * u * 0.07
    else:
        return
    bild.rechteck(round(kx), round(ky), 2, 2, KORK)
    if PLOPP <= f < TRIFFT:
        for k in range(1, 4):
            bild.setze(kx - 2 * k, ky + k * 0.4, (110, 80, 50))


bilder = szene("schneefeld", [
    fig("kind_rot", P(0, 8, **R), P(30, 9, bewegung="wackeln", **R), P(PLOPP, 8, haltung="jubelt", bewegung="huepfen", **R), P(TRIFFT, 8, **R), P(ZURUECK, 7, bewegung="wackeln", **R), P(ZURUECK + 30, 8, **R), P(250, 8))],
    [eff("ausruf", TRIFFT + 4, 18, 8, 0), eff("stern", TRIFFT, 14, 43, 2), eff("stern", TRIFFT + 8, 14, 41, 8), eff("stern", ZURUECK, 20, 12, 1), eff("stern", ZURUECK + 14, 20, 3, 1), eff("frage", 214, 20, 8, 0)], ende=250, extra=extra)

"""Das Fenster ist beschlagen, und ein Kind malt mit dem Finger ein lachendes Gesicht hinein. Durch die Striche sieht man draußen den Schneemann – und der lacht zurück."""
import math

from basis import WEISS
from szene import P, R, eff, fig, mischen, szene, zwischen

NAME = "fenster_malen"
TITEL = "Das beschlagene Fenster"
MODELL = "Opus 5.5"

MALEN, FERTIG = 40, 130
NEBEL = (125, 125, 140)
X0, Y0, B, H = 22, 1, 30, 11
MITTE = (37, 6)
STRICHE = [(round(37 + 4.5 * math.cos(w)), round(6 + 4 * math.sin(w))) for w in [k * math.pi / 14 for k in range(28)]]
STRICHE += [(35, 4), (39, 4), (34, 7), (35, 8), (36, 8), (37, 8), (38, 8), (39, 8), (40, 7)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(X0 - 2, Y0 - 1, B + 4, H + 3, (110, 72, 40))
        b.rechteck(X0, Y0, B, H, (110, 160, 230))        # draußen, heller Wintertag
        b.rechteck(X0, Y0 + 9, B, 2, (200, 210, 240))
        b.kreis(37, 8, 2, WEISS)                        # der Schneemann draußen
        b.kreis(37, 4, 2, WEISS)
        b.setze(36, 3, (0, 0, 0))
        b.setze(38, 3, (0, 0, 0))
        b.setze(39, 4, (255, 150, 0))


def extra(bild, f, leer):
    n = round(zwischen(f, MALEN, FERTIG, 0, len(STRICHE)))
    frei = set(STRICHE[:n])
    if f >= FERTIG + 20:                                # der Schneemann lacht
        for x in range(35, 40):
            bild.setze(x, 5, (0, 0, 0)) if x in (35, 39) else None
        bild.rechteck(36, 6, 3, 1, (0, 0, 0))
    nebel = 0.93
    for x in range(X0, X0 + B):
        for y in range(Y0, Y0 + H):
            if (x, y) in frei or (f >= FERTIG + 20 and abs(x - 37) <= 3 and 3 <= y <= 6 and (x, y) != (37, 6)):
                continue
            if (x, y) not in frei:
                bild.setze(x, y, mischen(bild.hole(x, y), NEBEL, nebel))
    if MALEN <= f < FERTIG and n:                       # der Finger
        fx, fy = STRICHE[min(n, len(STRICHE)) - 1]
        bild.setze(fx, fy, (214, 173, 143))


bilder = szene("kammer", [
    fig("kind_pink", P(0, -6, **R), P(MALEN - 10, 16, **R), P(FERTIG, 16, **R), P(FERTIG + 4, 16, haltung="jubelt", bewegung="huepfen"), P(240, 16, haltung="jubelt"))],
    [eff("stern", FERTIG + 20, 20, 44, 0), eff("herz", FERTIG + 30, 30, 16, 0), eff("herz", FERTIG + 44, 30, 46, 1)],
    wetter="klar", ende=240, hinten=hinten, extra=extra)

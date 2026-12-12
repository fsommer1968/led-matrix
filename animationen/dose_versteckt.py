"""Mama stellt die Plätzchendose aufs oberste Regal. Die Kinder stapeln Kisten zu einem wackligen Turm, und das kleinste klettert hinauf – Mama steht schon da."""
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "dose_versteckt"
TITEL = "Die versteckte Dose"
MODELL = "Opus 5.5"

HOCH, TURM, OBEN, ERWISCHT = 40, 70, 150, 180
DOSE = (200, 30, 40)


def hinten(bild, f, leer):
    for b in (bild, leer):
        for y in (4, 9):
            b.rechteck(36, y, 14, 1, (120, 72, 36))


def extra(bild, f, leer):
    if f < HOCH:
        x, y = 20, 7
    elif f < HOCH + 16:
        x, y = round(zwischen(f, HOCH, HOCH + 16, 20, 42)), round(zwischen(f, HOCH, HOCH + 16, 7, 1))
    else:
        x, y = 42, 1
    if f < OBEN + 6:
        bild.rechteck(x, y, 4, 3, DOSE)
        bild.setze(x + 1, y, (255, 200, 0))
    n = min(3, max(0, (f - TURM) // 20 + 1)) if f >= TURM else 0
    w = 1 if f >= TURM + 60 and f % 10 < 3 else 0
    for k in range(n):                                  # der Kistenturm
        bild.rechteck(30 + w * (k % 2), 11 - 3 * k, 6, 3, (190, 150, 95))
        bild.rechteck(30 + w * (k % 2), 11 - 3 * k, 6, 1, (150, 110, 60))


bilder = szene("kammer", [
    fig("mama", P(0, 16, **R), P(HOCH, 36, **R), P(HOCH + 20, 60, **L), P(ERWISCHT - 20, 60, **L), P(ERWISCHT, 50, **L), P(ERWISCHT + 10, 50, bewegung="wackeln", **L), P(240, 50, **L)),
    fig("kind_rot", P(0, -6, **R), P(TURM - 10, 22, **R), P(TURM + 50, 22, **R), P(TURM + 60, 30, y=4, bogen=4, **R), P(OBEN, 32, y=4, **R), P(OBEN + 6, 32, y=4, haltung="jubelt"), P(ERWISCHT, 32, y=4, haltung="jubelt"), P(ERWISCHT + 4, 32, y=4, bewegung="wackeln", **R), P(240, 32, y=4, **R)),
    fig("kind_gelb", P(0, -14, **R), P(TURM - 10, 14, **R), P(240, 14, haltung="jubelt"))],
    [eff("ausruf", TURM - 6, 14, 14, 0), eff("stern", OBEN + 2, 20, 40, 0), eff("ausruf", ERWISCHT + 2, 20, 32, 0), eff("herz", ERWISCHT + 30, 30, 50, 0)],
    ende=240, hinten=hinten, extra=extra)

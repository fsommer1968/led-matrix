"""Die Sonne kommt hinter den Wolken hervor, und dem Schneemann wird es zu warm. Stück für Stück hüpft er hinüber in den kühlen Schatten des Baumes."""
from szene import P, R, eff, fig, szene
from _winterbild import winterhimmel

NAME = "schneemann_schatten"
TITEL = "Ab in den Schatten"
MODELL = "Opus 5.5"

SONNE = 40
GELB = (255, 220, 60)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
        b.rechteck(54, 4, 2, 9, (100, 60, 30))          # Baum
        for y, w in ((1, 3), (2, 5), (3, 7), (4, 9), (5, 9), (6, 7)):
            b.rechteck(55 - w // 2, y, w, 1, (0, 110, 40))
    r = min(3, max(0, (f - SONNE) // 6))
    if r:
        bild.rechteck(4 - r // 2, 2 - r // 2, r + 1, r + 1, GELB)
        if f % 10 < 5:
            for dx, dy in ((-3, 0), (5, 0), (1, -3), (1, 5), (4, 4)):
                bild.setze(4 + dx, 2 + dy, (255, 240, 150))
    if f >= SONNE:                                      # Schatten
        bild.rechteck(40, 13, 18, 1, (150, 165, 200))


def extra(bild, f, leer):
    if SONNE + 15 <= f < 175:                           # Schmelztropfen
        y = 6 + (f // 2) % 6
        x = next((x for t, x in reversed(SPRUENGE) if f >= t), 16)
        bild.setze(x + 5, y, (120, 190, 255))


SPRUENGE = [(70, 22), (100, 30), (130, 38), (160, 46)]
bahn = [P(0, 16, **R), P(70, 16, **R)]
for t, x in SPRUENGE:
    bahn += [P(t + 8, x, bogen=3, **R), P(t + 30, x, **R)]
bilder = szene("kammer", [fig("schneemann", *bahn[:-1], P(240, 46, **R))],
               [eff("ausruf", SONNE + 10, 15, 16, 0), eff("herz", 185, 40, 46, 0)],
               ende=240, hinten=hinten, extra=extra)

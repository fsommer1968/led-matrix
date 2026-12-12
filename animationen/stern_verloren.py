"""Ein Stern löst sich vom Himmel und fällt herab, zwei Kinder fangen ihn auf. Ein Engel holt ihn ab und hängt ihn wieder an seinen Platz."""
from basis import GELB, mischen
from szene import L, P, R, eff, fig, sternchen, szene
from _pfad import pfad
from _winterbild import winterhimmel

NAME = "stern_verloren"
TITEL = "Der verlorene Stern"
MODELL = "Opus 5.5"

FALL, FANG, ABHOL, OBEN = 24, 58, 128, 176
ENGEL = [(ABHOL - 26, -6, 2), (ABHOL, 34, 3), (ABHOL + 10, 34, 3), (OBEN, 53, 6), (OBEN + 8, 53, 6), (240, 70, 4)]
STERN = [(0, 52, 2), (FALL, 52, 2), (FANG, 34, 6), (ABHOL + 10, 34, 6), (OBEN, 53, 8), (OBEN + 2, 55, 2), (240, 55, 2)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=14)
        for sx, sy in ((10, 7), (24, 3), (40, 8), (62, 6)):
            b.setze(sx, sy, (120, 120, 170))


def extra(bild, f, leer):
    x, y = pfad(f, STERN)
    x, y = round(x), round(y)
    if FALL <= f < FANG:                                # Schweif
        for k in range(1, 6):
            bild.setze(x + k * 2 // 2 + k, y - k // 2 - 1, mischen((0, 0, 0), GELB, 1 - k / 6))
    glanz = f > OBEN + 2 and f // 6 % 2
    for dx, dy in ((-2, 0), (2, 0), (0, -2), (0, 2)) if (glanz or FANG <= f < ABHOL) else ():
        bild.setze(x + dx, y + dy, (255, 240, 160))
    sternchen(bild, x, y)


bilder = szene("kammer", [
    fig("kind_rot", P(0, 10, y=14), P(FALL + 6, 10, y=14), P(FANG - 2, 30, y=14), P(FANG, 31, y=14, haltung="jubelt"), P(ABHOL + 14, 31, y=14, haltung="jubelt"), P(ABHOL + 16, 31, y=14, haltung="winkt"), P(240, 31, y=14, haltung="winkt")),
    fig("kind_gelb", P(0, 58, y=14, **L), P(FALL + 6, 58, y=14, **L), P(FANG - 2, 38, y=14, **L), P(FANG, 37, y=14, haltung="jubelt", **L), P(ABHOL + 14, 37, y=14, haltung="jubelt", **L), P(ABHOL + 16, 37, y=14, haltung="winkt", **L), P(240, 37, y=14, haltung="winkt", **L)),
    fig("engel", *[P(t, x, y=y, haltung="singt" if t >= OBEN else None) for t, x, y in ENGEL])],
    [eff("ausruf", FALL + 2, 16, 10, 0), eff("ausruf", FALL + 2, 16, 58, 0), eff("herz", FANG + 8, 30, 34, 3),
     eff("herz", OBEN + 12, 30, 34, 3), eff("funken", OBEN + 2, 30, 55, 2)],
    ende=240, hinten=hinten, extra=extra)

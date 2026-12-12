"""Der Ofen klingelt, das Blech mit den Lebkuchenmännern kommt heraus, und einer springt auf und läuft davon. Das Kind jagt ihn durch die Küche, doch am Ende liegt er wieder brav auf dem Blech."""
from basis import GELB, WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "lebkuchenmann"
TITEL = "Der Lebkuchenmann haut ab"
MODELL = "Opus 5.5"

AUF, RAUS, SPRUNG, ZURUECK = 28, 34, 56, 234
OFEN, GLUT, BLECH = (150, 150, 165), (255, 110, 20), (170, 170, 185)


LIEGT = ["w.l.l.", "llgrla", "w.l.l."]


def liegend(bild, x, y):
    bild.figur(x, y, LIEGT, {"w": WEISS, "l": (120, 64, 20), "g": (0, 200, 0), "r": (255, 0, 0), "a": WEISS})


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(1, 3, 15, 11, OFEN)
        b.rechteck(2, 1, 13, 2, OFEN)
        b.setze(4, 1, (255, 60, 60))
        b.setze(7, 1, (60, 200, 60))
        b.rechteck(44, 9, 19, 1, (150, 96, 50))           # Regal mit der Keksdose
        b.rechteck(53, 5, 7, 4, (200, 30, 40))
        b.rechteck(53, 6, 7, 1, (255, 210, 0))


def extra(bild, f, leer):
    offen = f >= AUF
    if offen:
        bild.rechteck(3, 5, 11, 6, (60, 20, 10))
        bild.rechteck(3, 9, 11, 1, GLUT)
        bild.rechteck(2, 12, 13, 1, (90, 90, 100))        # die Klappe
    else:
        bild.rechteck(3, 5, 11, 6, GLUT if f // 6 % 2 else (230, 80, 10))
        bild.rechteck(4, 6, 9, 1, (255, 190, 80))
    bx = round(zwischen(f, RAUS, RAUS + 10, 4, 14))
    if f >= RAUS:
        bild.rechteck(bx, 9, 22, 1, BLECH)
        for k, x in enumerate((bx + 1, bx + 8, bx + 15)):
            if k == 1 and SPRUNG <= f < ZURUECK + 6:
                continue
            liegend(bild, x, 6)
    if f < AUF and f > 10 and f % 8 < 4:                  # die Ofenuhr klingelt
        bild.setze(5, 0, GELB)
        bild.setze(9, 0, GELB)


bilder = szene("kammer", [
    fig("lebkuchenmann", P(SPRUNG, 25, y=8, bogen=5), P(SPRUNG + 8, 40), P(SPRUNG + 12, 40, haltung="winkt"), P(SPRUNG + 20, 40), P(SPRUNG + 36, 70)),
    fig("kind_rot", P(96, -6, **R), P(118, 40, **R), P(122, 40, **L), P(146, 40, **L), P(150, 40, **R), P(164, 40, **R), P(196, 72, **R)),
    fig("lebkuchenmann", P(138, 72, **L), P(158, 46, **L), P(162, 46, haltung="winkt", **L), P(168, 46, **R), P(192, 74, **R)),
    fig("lebkuchenmann", P(206, -6, **R), P(226, 25, **R), P(ZURUECK, 25, y=8, bogen=4), P(ZURUECK + 6, 25, y=8))],
    [eff("stern", 12, 14, 8, 0), eff("ausruf", SPRUNG - 6, 14, 22, 0), eff("frage", 124, 22, 40, 0), eff("ausruf", 162, 14, 40, 0), eff("herz", ZURUECK + 8, 16, 25, 0)], ende=248, hinten=hinten, extra=extra)

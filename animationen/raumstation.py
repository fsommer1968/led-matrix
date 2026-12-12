"""Die Raumstation zieht über die Erde, im Fenster winkt ein Astronaut mit Weihnachtsmütze. Er schickt ein kleines Geschenk nach unten."""
from basis import WEISS
from szene import eff, szene, zwischen

NAME = "raumstation"
TITEL = "Weihnachten auf der Raumstation"
MODELL = "Opus 5.5"

HALT, WINKT, GESCHENK, WEITER = 70, 84, 130, 190
STERNE = [(3, 2), (11, 6), (17, 1), (26, 4), (39, 0), (45, 7), (52, 3), (60, 5), (33, 9), (7, 10), (57, 9)]
PANEL, PANEL2, RUMPF = (200, 140, 30), (130, 80, 20), (200, 205, 220)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, (0, 0, 8))
        for x, y in STERNE:
            b.setze(x, y, (130, 130, 170))
        for x in range(64):                             # der Erdrand
            y = 12 + round(((x - 32) / 32) ** 2 * 3)
            b.setze(x, y, (90, 170, 255))
            b.rechteck(x, y + 1, 1, 16 - y, (10, 40, 110))
        for x, y in ((8, 15), (14, 15), (21, 14), (25, 15), (40, 14), (47, 15), (52, 15), (58, 15)):
            b.setze(x, y, (255, 200, 90))


def station(bild, x, f):
    bild.rechteck(x - 15, 5, 31, 1, (150, 150, 165))    # Gitter
    for px in (x - 15, x + 9):                          # Solarflügel
        for py in (1, 7):
            bild.rechteck(px, py, 7, 3, PANEL)
            bild.rechteck(px + 3, py, 1, 3, PANEL2)
    bild.rechteck(x - 5, 4, 11, 3, RUMPF)
    bild.rechteck(x - 2, 3, 5, 5, RUMPF)
    bild.rechteck(x - 1, 4, 3, 2, (0, 0, 30))           # Fenster mit Astronaut
    if HALT - 6 <= f < WEITER + 10:
        bild.setze(x, 5, (214, 173, 143))
        bild.setze(x, 4, (230, 20, 30))
        bild.setze(x + 1, 4, WEISS)
        if WINKT <= f < WINKT + 30 and f // 4 % 2:
            bild.setze(x + 1, 5, (214, 173, 143))


def extra(bild, f, leer):
    x = round(zwischen(f, 0, HALT, -18, 26)) if f < WEITER else round(zwischen(f, WEITER, 250, 26, 82))
    station(bild, x, f)
    u = f - GESCHENK
    if 0 <= u < 50:                                     # das Geschenk schwebt zur Erde
        gx = round(26 + 6 + u * 0.5)
        gy = round(7 + u * 0.12)
        if u < 40:
            bild.rechteck(gx, gy, 3, 3, (220, 20, 40))
            bild.rechteck(gx + 1, gy, 1, 3, (255, 210, 0))
            bild.setze(gx + 1, gy - 1, (255, 210, 0))
        elif u % 2:
            bild.setze(gx + 1, gy + 1, (255, 255, 160))


bilder = szene("kammer", [], [eff("stern", WINKT + 4, 18, 32, 0), eff("herz", GESCHENK - 10, 22, 26, 0), eff("funken", GESCHENK + 40, 22, 55, 10)], ende=250, hinten=hinten, extra=extra)

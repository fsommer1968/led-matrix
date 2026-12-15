"""Von der Decke baumelt eine bunte Luftschlange, und die Katze belauert sie, bis sie mit einem großen Satz zuschnappt. Die Schlange reißt ab, die Katze tollt mit ihr herum und sitzt am Ende eingewickelt wie ein Geschenk mit Schleife da."""
import math

from szene import P, R, L, eff, fig, gestalt, szene
from _silvesterbild import nachtstube

NAME = "katze_luftschlange"
TITEL = "Die Katze als Geschenk"
MODELL = "Opus 5.5"

FARBEN = ((255, 0, 160), (255, 220, 0), (0, 200, 255))
SX, SPRUNG, AB, WICKEL, FERTIG = 34, 70, 84, 112, 150
KX = 34                                             # wo die Katze am Ende sitzt


def schlange(bild, punkte):
    for i, (x, y) in enumerate(punkte):
        bild.setze(round(x), round(y), FARBEN[(i // 2) % 3])


def hinten(bild, f, leer):
    for b in (bild, leer):
        nachtstube(b, fenster=(46, 2, 14, 8))
        b.rechteck(0, 0, 64, 1, (70, 40, 70))
    if f < AB:                                          # sie hängt von der Decke und schaukelt
        w = 1.5 * math.sin(f / 9)
        schlange(bild, [(SX + w * i / 9 + math.sin(i * 1.2) * 0.8, 1 + i) for i in range(10 if f < SPRUNG else 10 - (f - SPRUNG) // 3)])
    elif f < WICKEL:                                    # am Boden, die Katze tollt damit herum
        x0 = KX - 6 + 3 * math.sin(f / 4)
        schlange(bild, [(x0 + i, 13 - abs(math.sin(i * 0.9 + f / 3)) * 2) for i in range(12)])


def extra(bild, f, leer):
    if WICKEL <= f < FERTIG:                            # die Schlange wickelt sich Runde um Runde um die Katze
        n = (f - WICKEL) // 3
        for i in range(min(n, 12)):
            y = 13 - (i * 7) % 8
            bild.setze(KX - 3 + (i * 3) % 7, y, FARBEN[i % 3])
    if f >= FERTIG:                                     # Streifen über die ganze Katze, oben eine Schleife
        for y in range(6, 14):
            for x in range(KX - 4, KX + 4):
                if bild.px[y][x] != leer.px[y][x] and (x + y) % 3 == 0:
                    bild.setze(x, y, FARBEN[(x - y) // 3 % 3])
        for dx, dy in ((-2, 4), (-1, 5), (0, 5), (1, 5), (2, 4), (-2, 5), (2, 5)):
            bild.setze(KX + dx, dy, (255, 0, 160))


bilder = szene("kammer", [
    fig("katze", P(0, 12, y=13, haltung="lauert", **R), P(40, 12, y=13, haltung="lauert", bewegung="wackeln", **R),
        P(56, 12, y=13, haltung="lauert", **R), P(SPRUNG - 6, 12, y=13, haltung="springt", bogen=9, **R),
        P(SPRUNG + 8, SX, y=13, haltung="springt", **R), P(AB, SX, y=13, haltung="lauert", **R),
        P(AB + 6, KX + 4, y=13, haltung="springt", **R), P(AB + 12, KX - 4, y=13, haltung="springt", **L),
        P(AB + 18, KX + 4, y=13, haltung="springt", **R), P(AB + 24, KX - 4, y=13, haltung="springt", **L),
        P(WICKEL, KX, y=13, haltung="sitzt", **R), P(240, KX, y=13, haltung="sitzt", **R))],
    [eff("frage", WICKEL + 10, 26, KX + 7, 3), eff("herz", FERTIG + 10, 40, 24, 6), eff("stern", FERTIG + 30, 30, 42, 3)],
    ende=240, hinten=hinten, extra=extra)

"""Der Karpfen springt in der Wanne und verliert eine glänzende Schuppe. Das Kind steckt sie ins Portemonnaie, und schon klimpert es darin."""
from basis import GELB, WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "glueckskarpfen"
TITEL = "Die Glücksschuppe vom Karpfen"
MODELL = "Opus 5.5"

SPRUNG, AUF, REIN, KLIMPER = 52, 96, 112, 124
KARPFEN = ["...gg.......", ".gggggggg.g.", "ggggxgggggg.", ".gggggggg.g.", "...g........"]
FK = {"g": (255, 140, 20), "x": (0, 0, 0)}
WASSER, WANNE = (40, 100, 220), (225, 230, 240)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(3, 7, 28, 6, WANNE)
        b.rechteck(4, 8, 26, 4, WASSER)
        b.rechteck(5, 13, 2, 1, (170, 170, 185))
        b.rechteck(27, 13, 2, 1, (170, 170, 185))


def extra(bild, f, leer):
    u = f - SPRUNG
    if 0 <= u < 16:                                     # der Sprung
        kx, ky = round(zwischen(f, SPRUNG, SPRUNG + 16, 14, 18)), round(8 - 7 * 4 * (u / 15) * (1 - u / 15))
    elif 186 <= f < 202:                                # vor Freude noch einmal
        v = (f - 186) / 15
        kx, ky = 16, round(8 - 6 * 4 * v * (1 - v))
    else:
        kx = round(10 + 6 * __import__("math").sin(f / 14)) + 2
        ky = 8
    links = (f // 44) % 2 == 1 and not (0 <= u < 16)
    bild.figur(kx, ky, KARPFEN, FK, spiegeln=links)
    bild.rechteck(4, 11, 26, 1, WASSER)                 # vorn wieder Wasser
    if 0 <= u < 6 or 0 <= f - 201 < 5:
        for dx in (-3, 3, -5, 5):
            bild.setze(kx + 6 + dx, 6 - abs(dx) // 2, WEISS)
    if SPRUNG + 8 <= f < AUF:                           # die Schuppe fliegt und liegt
        sx = round(zwischen(f, SPRUNG + 8, SPRUNG + 20, 24, 38))
        sy = round(zwischen(f, SPRUNG + 8, SPRUNG + 20, 3, 13))
        bild.setze(sx, sy, (220, 230, 255) if f % 4 < 2 else WEISS)
    if f >= AUF:                                        # das Portemonnaie
        bild.rechteck(44, 8, 5, 3, (130, 70, 30))
        if REIN - 8 <= f < REIN + 6:
            bild.rechteck(44, 7, 5, 1, (90, 50, 20))
        if REIN - 8 <= f < REIN:
            bild.setze(46, round(zwischen(f, REIN - 8, REIN, 4, 7)), WEISS)
    if f >= KLIMPER:                                    # es klimpert: Münzen hüpfen
        for k in range(4):
            v = (f - KLIMPER + k * 9) % 36
            if v < 16 and f < 230:
                bild.setze(46 + (k - 2) * (v // 4), 7 - (v * (16 - v)) // 22, GELB)


bilder = szene("kammer", [fig("kind_rot", P(64, 72, **L), P(90, 40, **L), P(AUF, 40, **R), P(KLIMPER, 40, **R), P(KLIMPER + 4, 40, haltung="jubelt", bewegung="huepfen"), P(246, 40, haltung="jubelt"))],
    [eff("stern", SPRUNG + 22, 16, 38, 9), eff("funken", REIN, 18, 46, 4), eff("note", KLIMPER + 6, 22, 50, 2), eff("note", KLIMPER + 30, 22, 52, 1), eff("herz", 204, 26, 18, 2)], ende=246, hinten=hinten, extra=extra)

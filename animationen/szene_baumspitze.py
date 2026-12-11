"""Ein Wichtel ist zu klein für die Spitze des Christbaums. Ein Rotkehlchen trägt den Stern hinauf, und der Baum beginnt zu leuchten."""
from basis import GELB, ROT, WEISS
from szene import L, P, R, eff, fig, sternchen, szene, zwischen

NAME = "szene_baumspitze"
TITEL = "Der Stern kommt auf die Baumspitze"
MODELL = "Opus 5.5"


def vogel(f):
    if f < 100:
        return zwischen(f, 70, 100, 74, 30), zwischen(f, 70, 100, 6, 12)
    if f < 112:
        return 30, 12
    return zwischen(f, 112, 140, 30, 38), zwischen(f, 112, 140, 12, 5)


def extra(bild, f, leer):
    if f < 146:                                 # Spitze fehlt noch
        for y in range(0, 4):
            for xx in range(27, 38):
                if bild.px[y][xx][0] > 200 and bild.px[y][xx][1] > 150:
                    bild.px[y][xx] = leer.px[y][xx]
    if f < 104:
        sternchen(bild, 24, 11)
    elif f < 146:
        vx, vy = vogel(f)
        sternchen(bild, round(vx) - 6, round(vy) - 3)
    else:
        sternchen(bild, 32, 1, True, GELB if (f // 6) % 3 else WEISS)
        for k, (lx, ly, c) in enumerate(((31, 5, ROT), (34, 6, GELB), (30, 8, (0, 120, 255)), (33, 9, ROT), (36, 10, GELB), (29, 11, (255, 0, 160)))):
            if (f // 8 + k) % 3:
                bild.setze(lx, ly, c)

bilder = szene("schneefeld", [
    fig("tannenbaum", P(0, 32), P(254, 32)),
    fig("wichtel", P(0, 16, **R), P(15, 16, haltung="jubelt", bewegung="huepfen", **R), P(50, 16, **R), P(150, 16, haltung="jubelt", bewegung="huepfen", **R), P(254, 16)),
    fig("rotkehlchen", P(70, 74, y=6, haltung="fliegt", **L), P(100, 30, y=12, haltung="fliegt", **L), P(112, 30, y=12, haltung="fliegt", **L), P(140, 38, y=5, haltung="fliegt", **L), P(152, 38, y=5, haltung="fliegt", **R), P(185, 76, y=4))],
    [eff("frage", 48, 26, 16, 1), eff("funken", 146, 26, 32, 3), eff("herz", 165, 40, 20, 4)], extra=extra)

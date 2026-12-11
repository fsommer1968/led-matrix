"""Ein Eisblock steht im Schnee, und jemand macht daneben ein Feuer an. Da taut ein Mammut auf."""
from basis import GELB, ORANGE, ROT, WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "mammut"
TITEL = "Das Mammut"
MODELL = "Opus 5.5"

TAUT, FREI = 70, 136
TIER = ["....bbbbbb....dd....", "..bbbbbbbbb.dbbbbd..", ".bbbbbbbbbbbbbbbbbd.", "bbbbbbbbbbbbbbbexbb.", "bbbbbbbbbbbbbbbbbbb.", "bbbbbbbbbbbbbdbwbbb.", "bbbbbbbbbbbbbb.ww.bb", "dbbbbbbbbbbbb...wwbb", "dbdbbdbdbdbdb.....bb", ".bbb.bbb.bbbb.....bb", ".bbb.bbb.bbbb....bb.", ".ddd.ddd.dddd......."]
F = {"b": (135, 72, 28), "d": (85, 40, 12), "e": (255, 255, 255), "x": (10, 10, 10), "w": (245, 240, 225)}
EIS = {"b": (60, 95, 150), "d": (45, 75, 130), "e": (120, 160, 210), "x": (30, 50, 100), "w": (150, 190, 235)}


def extra(bild, f, leer):
    zeichnen(bild, f)
    if f < 20:                                  # der Eisblock steht schon da, wenn es losgeht
        zeichnen(leer, f)


def zeichnen(bild, f):
    if f < FREI:                                # der Eisblock schmilzt von oben
        weg = round(zwischen(f, TAUT, FREI, 0, 12))
        bild.rechteck(25, 2 + weg, 26, 12 - weg, (75, 130, 200))
        bild.rechteck(25, 2 + weg, 26, 1, (190, 225, 255))
        bild.rechteck(25, 2 + weg, 1, 12 - weg, (130, 185, 245))
        for y, r in enumerate(TIER):
            oben = 2 + y < 2 + weg
            bild.figur(28, 2 + y, [r], F if oben else EIS)
        if f >= TAUT:
            breit = round(zwischen(f, TAUT, FREI, 0, 8))
            bild.rechteck(25 - breit // 2, 13, 26 + breit, 1, (90, 150, 220))
    else:
        u = f - FREI
        schuettelt = 8 <= u < 30
        x = 28 + (f // 3 % 2 * 2 - 1 if schuettelt else 0)
        if u >= 64:
            x = 28 + round((u - 64) * 1.2)
        hopp = f // 5 % 2 if u >= 64 else 0
        if u < 60:
            bild.rechteck(22, 13, 32, 1, (90, 150, 220))
        bild.figur(x, 2 - hopp, TIER, F)
        if schuettelt:
            for k in range(4):
                bild.setze(26 + (k * 7 + f // 3 * 9) % 28, (k * 5 + f // 3) % 8, (170, 220, 255))
    if f > 34:                                  # das Feuer
        for k in range(5):
            h = 2 + (f // 12 + k * 3) % 3 - abs(k - 2) // 2
            bild.rechteck(16 + k, 13 - h, 1, h, (GELB, ORANGE, ROT)[(k + f // 12) % 3])
    bild.rechteck(15, 13, 7, 1, (110, 60, 25))


bilder = szene("schneefeld", [
    fig("wanderer", P(0, 8, **R), P(30, 8, haltung="beugt", **R), P(40, 8, **R), P(FREI + 4, 8, bewegung="wackeln", **R), P(FREI + 44, 8, haltung="jubelt", bewegung="huepfen", **R), P(222, 8))],
    [eff("frage", 90, 24, 8, 0), eff("ausruf", FREI, 22, 8, 0), eff("note", FREI + 38, 22, 51, 1), eff("herz", FREI + 50, 22, 14, 1)], ende=222, extra=extra)

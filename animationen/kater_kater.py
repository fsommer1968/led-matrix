"""Der Kater hat einen Kater und kühlt sich den Kopf mit einem Eisbeutel. Da kommt die Maus mit der Tröte."""
from basis import GELB, ROT, WEISS
from szene import L, P, R, eff, fig, gestalt, schnarchen, szene, zwischen

NAME = "kater_kater"
TITEL = "Der Kater hat Kater"
MODELL = "Opus 5.5"

TROET = (92, 124, 146)
STEHT = 176
SCHLAPP = ["....................", "....................", "..............b...b.", "..abbbabbabb..bbbbb.", ".abbbbabbabbb.bxbxb.", "abbbbbabbabbbbbbbpb.", "abbbbbbbbbbbbb.ddd..", "aa.bbbbbbbbbbbbbbdd."]
BUCKEL = ["....................", "a...................", "a....aabaab...b...b.", ".a..bbbabbabb.bbbbb.", ".a.bbbbabbabbbbgbgb.", "..bbbbbabbabbbbbbpb.", "..bbb..bbb.bbb.bwb..", "..bb...bb...bb......", "..dd...dd...dd......"]
FARBEN = {"a": (150, 40, 0), "b": (255, 96, 0), "x": (40, 14, 0), "p": (255, 120, 150), "d": (235, 235, 245), "g": (60, 255, 60), "w": (120, 0, 0)}


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(8, 12, 27, 2, (70, 60, 150))  # das Kissen
        b.rechteck(9, 12, 25, 1, (110, 100, 200))
        for x, c in ((3, ROT), (4, ROT), (5, GELB), (40, (0, 200, 90)), (41, (0, 200, 90)), (58, (255, 80, 255)), (59, GELB)):
            b.setze(x, 13, c)                   # Reste von gestern
        b.rechteck(47, 13, 5, 1, (0, 110, 40))
        b.setze(52, 13, (150, 160, 180))


def extra(bild, f, leer):
    troet = any(0 <= f - t < 16 for t in TROET)
    auf = any(0 <= f - t < 12 for t in TROET)
    if f >= STEHT:
        hopp = 0
        bild.figur(11, 3, BUCKEL, FARBEN)
        ex, ey = 25, 1
    else:
        hopp = 2 if auf and f % 4 < 2 else 1 if auf else 0
        z = [r.replace("x", "g") for r in SCHLAPP] if auf else SCHLAPP
        bild.figur(11, 4 - hopp, z, FARBEN)
        ex, ey = 25, 2 - hopp
    if f < STEHT + 6:                           # der Eisbeutel
        bild.rechteck(ex + 1, ey + 1, 4, 3, (90, 190, 255))
        bild.rechteck(ex, ey + 2, 6, 2, (90, 190, 255))
        bild.rechteck(ex + 2, ey, 2, 1, (220, 230, 255))
        bild.setze(ex + 1, ey + 2, WEISS)
    if troet:                                   # die Tröte der Maus
        u = next(f - t for t in TROET if 0 <= f - t < 16)
        lang = min(7, u + 1) if u < 12 else 16 - u
        for k in range(lang):
            bild.setze(46 - k, 9, GELB if k % 2 else ROT)
    if 10 < f < TROET[0] - 14:
        schnarchen(bild, f, 34, 4)


bilder = szene("kammer", [
    fig("maeuschen", P(50, 70, **L), P(84, 51, **L), P(TROET[0], 51, bewegung="huepfen", **L), P(TROET[0] + 14, 51, **L), P(TROET[2], 51, bewegung="huepfen", **L), P(STEHT, 51, **L), P(STEHT + 8, 51, **R), P(STEHT + 26, 72, **R))],
    [eff("note", TROET[0] + 2, 18, 42, 2), eff("note", TROET[1] + 2, 18, 42, 2), eff("note", TROET[2] + 2, 18, 42, 2), eff("ausruf", STEHT, 20, 40, 1), eff("stern", 130, 16, 22, 1), eff("stern", 150, 16, 34, 1)], ende=240, hinten=hinten, extra=extra)

"""Ein kleiner Heuler wartet am Eisloch, schaut hinein, dreht sich gelangweilt auf den Rücken. Endlich taucht die Mutter mit einem Fisch auf – Festessen!"""
from basis import WEISS
from szene import L, P, R, eff, fig, szene

NAME = "heuler_mama"
TITEL = "Warten am Eisloch"
MODELL = "Opus 5.5"

AUF = 150
LOCH = range(36, 50)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 11, (110, 160, 220))
        b.rechteck(0, 11, 64, 5, (225, 235, 250))
        b.rechteck(0, 11, 64, 1, WEISS)


def extra(bild, f, leer):
    for x in LOCH:                                      # Wasser im Loch vor der Taucherin
        for y in range(12, 16):
            bild.setze(x, y, (20, 70, 160) if (x + y + f // 6) % 4 else (60, 120, 210))
    if AUF + 10 <= f < AUF + 40:                        # Fisch im Maul
        bild.rechteck(33, 8, 3, 1, (190, 200, 210))
        bild.setze(32, 7, (190, 200, 210))
        bild.setze(32, 9, (190, 200, 210))


bilder = szene("kammer", [
    fig("heuler", P(0, -8, y=12, **R), P(30, 24, y=12, **R), P(50, 24, y=12, haltung="vorn", **R), P(80, 24, y=12, **R), P(96, 24, y=12, haltung="ruecken", **R),
        P(AUF + 4, 24, y=12, haltung="ruecken", **R), P(AUF + 8, 24, y=12, **R), P(AUF + 40, 24, y=12, haltung="vorn", bewegung="wackeln", **R), P(240, 24, y=12, haltung="vorn", **R)),
    fig("robbe", P(AUF, 44, y=19, **L), P(AUF + 10, 42, y=12, **L), P(240, 42, y=12, **L))],
    [eff("frage", 58, 24, 24, 0), eff("frage", 116, 24, 22, 0), eff("ausruf", AUF + 4, 16, 24, 0), eff("funken", AUF, 14, 42, 11),
     eff("herz", AUF + 44, 30, 24, 1), eff("herz", AUF + 56, 30, 36, 1)],
    ende=240, hinten=hinten, extra=extra)

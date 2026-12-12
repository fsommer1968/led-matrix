"""Nachts erwachen die Spielsachen unter dem Christbaum und tanzen. Kommt das Kind herein und macht Licht, erstarren sie – kaum ist es wieder dunkel, geht der Tanz weiter."""
from szene import L, P, R, eff, fig, szene

NAME = "spielzeug_nacht"
TITEL = "Wenn alle schlafen"
MODELL = "Opus 5.5"

AN, AUS = 104, 166


def hinten(bild, f, leer):
    hell = AN <= f < AUS
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, (96, 44, 70) if hell else (14, 12, 34))          # Wand
        b.rechteck(0, 14, 64, 2, (120, 60, 40) if hell else (30, 22, 40))         # Boden
        b.rechteck(57, 3, 6, 11, (255, 220, 150) if AN - 8 <= f <= AUS + 2 else (40, 24, 40))   # Tür
        b.rechteck(42, 2, 8, 6, (40, 60, 110) if hell else (20, 30, 70))         # Fenster mit Mond
        b.rechteck(46, 3, 2, 2, (230, 230, 170))


TANZ = dict(bewegung="huepfen")
bilder = szene("kammer", [
    fig("tannenbaum", P(0, 8), P(230, 8)),
    fig("teddy", P(0, 24), P(14, 24, **TANZ), P(40, 24), P(70, 30, **TANZ), P(AN - 4, 24), P(AUS + 30, 24, **TANZ), P(AUS + 52, 24), P(230, 24)),
    fig("lebkuchenmann", P(0, 38), P(40, 38, haltung="winkt", **TANZ), P(70, 44, haltung="winkt", **TANZ), P(AN - 4, 38), P(AUS + 6, 38, haltung="winkt", **TANZ), P(AUS + 30, 44), P(230, 44)),
    fig("kind_rot", P(AN - 6, 66, **L), P(AN + 6, 57, **L), P(AN + 20, 57, **L), P(AN + 36, 57, **L), P(AUS - 12, 57, **R), P(AUS + 2, 68, **R))],
    [eff("note", 10, 30, 14, 1), eff("note", 40, 30, 42, 1), eff("note", 70, 30, 26, 1),
     eff("frage", AN + 14, 22, 57, 0), eff("frage", AN + 40, 16, 57, 0),
     eff("note", AUS + 12, 30, 22, 1), eff("note", AUS + 40, 30, 40, 1), eff("herz", 200, 30, 40, 1)],
    ende=230, hinten=hinten)

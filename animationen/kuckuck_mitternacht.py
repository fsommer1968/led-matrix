"""An der Wand tickt die Kuckucksuhr auf Mitternacht zu, und zwei Kinder warten gespannt davor. Der Kuckuck ruft ein paarmal ganz gewöhnlich, doch beim letzten Ruf trägt er ein Partyhütchen und wirft Konfetti ins Zimmer."""
import math

from szene import P, R, L, eff, fig, szene, zwischen

NAME = "kuckuck_mitternacht"
TITEL = "Kuckuck zu Silvester"
MODELL = "Opus 5.5"

DACH, HOLZ, LOCH = (0, 90, 30), (90, 38, 4), (10, 4, 0)
BLATT, ZEIGER = (235, 225, 195), (20, 10, 0)
VOGEL, SCHNABEL, HUT = (150, 150, 170), (255, 170, 0), (255, 0, 160)
RUFE = (80, 100, 120)
FEST, ZU = 150, 214


def draussen(f):
    """Wie weit der Kuckuck aus der Tür schaut (0 = drin)."""
    for t in RUFE:
        if t <= f < t + 12:
            return 1
    return 1 if FEST <= f < ZU else 0


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(31, 1, 3, 1, DACH)                   # Dach, Gehäuse, Zifferblatt
        b.rechteck(29, 2, 7, 1, DACH)
        b.rechteck(27, 3, 11, 1, DACH)
        b.rechteck(28, 4, 9, 7, HOLZ)
        b.rechteck(30, 6, 5, 4, BLATT)
    pendel = round(2 * math.sin(f * math.pi / 16))
    bild.rechteck(32 + pendel, 11, 1, 1, (200, 160, 0))
    bild.rechteck(31 + pendel, 12, 3, 1, (200, 160, 0))
    for x, y in ((29, 12), (35, 12)):                   # Gewichte als Tannenzapfen
        bild.rechteck(x, 11, 1, y - 11, (60, 60, 70))
        bild.rechteck(x, y, 1, 1, (60, 26, 4))
    w = -math.pi / 2 + zwischen(f, 0, 78, -2.2, 0) + zwischen(f, ZU, 240, 0, 0.5)
    bild.setze(32, 8, ZEIGER)                           # Stundenzeiger steht auf 12, Minutenzeiger wandert hin
    bild.setze(32, 7, ZEIGER)
    for r in (1, 2):
        bild.setze(32 + round(r * math.cos(w)), 8 + round(r * math.sin(w)), ZEIGER)
    aus = draussen(f)
    bild.rechteck(31, 4, 3, 2, LOCH if aus else (60, 24, 2))
    if aus:                                             # Kuckuck in der Tür
        hoch = (f // 4) % 2
        bild.rechteck(31, 4 - hoch, 3, 2, VOGEL)
        bild.setze(30, 4 - hoch, SCHNABEL)
        bild.setze(31, 4 - hoch, (0, 0, 0))
        if f >= FEST:
            bild.setze(32, 3 - hoch, HUT)
            bild.setze(32, 2 - hoch, HUT)
            bild.setze(33, 3 - hoch, HUT)
            bild.setze(32, 1 - hoch, (255, 255, 0))


bilder = szene("kammer", [
    fig("kind_rot", P(0, 14, **R), P(FEST + 4, 14, **R), P(FEST + 6, 14, haltung="jubelt", bewegung="huepfen", **R), P(ZU, 14, haltung="jubelt", **R), P(240, 14, **R)),
    fig("kind_pink", P(0, 50, **L), P(FEST + 8, 50, **L), P(FEST + 10, 50, haltung="jubelt", bewegung="huepfen", **L), P(ZU, 50, haltung="jubelt", **L), P(240, 50, **L))],
    [eff("note", 82, 18, 24, 3), eff("note", 102, 18, 24, 3), eff("note", 122, 18, 24, 3),
     eff("frage", 128, 18, 14, 2), eff("ausruf", FEST + 2, 14, 50, 2),
     eff("konfetti", FEST + 8, 50, 20, 4), eff("konfetti", FEST + 14, 50, 44, 4), eff("herz", 218, 20, 14, 3), eff("herz", 222, 20, 50, 3)],
    ende=240, hinten=hinten)

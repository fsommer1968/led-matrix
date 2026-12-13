"""Auf dem Dachboden holt Opa das Narrenhäs aus der Truhe und schüttelt den Staub eines ganzen Jahres heraus. Kaum hängt es am Haken, grinst die Holzmaske – und das Häs fängt von selbst an zu hüpfen."""
from szene import P, R, L, eff, fig, szene

NAME = "fasnet_abstauben"
TITEL = "Das Häs wird abgestaubt"
MODELL = "Opus 5.5"

AUF, RAUS, HAKEN, LOS = 50, 70, 130, 165
HAES = ([".mmm.", ".mkm.", ".mmm.", "ryrbr", "rbygy", "ygrbr", ".r.y.", ".g.r."],
        {"m": (225, 185, 120), "k": (60, 30, 10), "r": (230, 30, 40), "y": (255, 210, 0), "b": (40, 110, 230), "g": (0, 160, 60)})


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.linie(0, 6, 10, 0, (110, 70, 40))
        b.linie(63, 6, 53, 0, (110, 70, 40))
        b.rechteck(46, 3, 1, 2, (160, 160, 170))       # Haken
    offen = f >= AUF
    bild.rechteck(14, 9, 12, 5, (120, 70, 30))          # Truhe
    bild.rechteck(14, 8 - 2 * offen, 12, 1 + offen, (150, 90, 40))


def extra(bild, f, leer):
    zeilen, farben = HAES
    if RAUS <= f < HAKEN:
        x = 18 + ((f // 3) % 2 if f < HAKEN - 20 else 0) + (f - RAUS) * 26 // (HAKEN - RAUS) * (f >= HAKEN - 20)
        bild.figur(x, 4, zeilen, farben, False)
    elif HAKEN <= f < LOS:
        bild.figur(44, 4, zeilen, farben, False)
        if f // 8 % 2:
            bild.setze(46, 5, (255, 255, 255))         # grinst
    elif f >= LOS:
        import math
        bild.figur(44, 5 - round(3 * abs(math.sin(f / 3))), zeilen, farben, f // 12 % 2 == 1)


bilder = szene("kammer", [
    fig("opa", P(0, -4, **R), P(AUF - 10, 10, **R), P(HAKEN - 25, 10, **R), P(HAKEN - 5, 40, **R), P(LOS + 10, 40, **R), P(LOS + 20, 30, haltung="geht", **L), P(240, 30, **R))],
    [eff("rauch", t, 24, 21 + t % 5, 5) for t in range(RAUS, HAKEN - 20, 8)] + [eff("ausruf", LOS + 4, 25, 30, 0), eff("note", LOS + 30, 40, 52, 2)],
    ende=240, hinten=hinten, extra=extra)

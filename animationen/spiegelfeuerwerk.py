"""Der zugefrorene See spiegelt jede Rakete, und der Fuchs staunt über die bunten Blumen auf dem Eis. Er will eine mit der Pfote fangen und rutscht dabei quer über den ganzen See."""
from szene import blume, eff, gestalt, szene
from basis import mischen

NAME = "spiegelfeuerwerk"
TITEL = "Das Spiegelfeuerwerk"
MODELL = "Opus 5.5"

HIMMEL, UFER, EIS, GLANZ = (4, 6, 30), (200, 215, 240), (20, 40, 80), (60, 90, 140)
SEE = 9                                             # ab Zeile 9 liegt der See (Spiegel um 8,5)
FUCHS, FF = gestalt("fuchs")
TATZE, _ = gestalt("fuchs", "duckt")
SITZT, _ = gestalt("fuchs", "sitzt")
FEUER = ((16, 30, 3, (255, 0, 160)), (52, 46, 3, (0, 200, 255)), (88, 20, 3, (255, 200, 0)),
         (124, 40, 3, (0, 230, 80)), (170, 52, 2, (190, 90, 255)), (206, 14, 3, (255, 60, 0)))
GREIFT, RUTSCHT, STOPP = 132, 140, 176


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, SEE, HIMMEL)
        b.rechteck(0, SEE, 64, 7, EIS)
        b.rechteck(0, SEE, 64, 1, UFER)
        for x in (6, 26, 48):
            b.rechteck(x, 13, 5, 1, GLANZ)


def extra(bild, f, leer):
    for t, x, y, c in FEUER:
        blume(bild, f, t, x, y, c, 3)
        blume(bild, f, t, x, 2 * SEE - 2 - y, mischen((0, 0, 0), c, 0.55), 3)   # Spiegelbild im Eis
    if f < GREIFT:                                  # schaut auf das Eis
        bild.figur(4, 6, FUCHS, FF)
    elif f < RUTSCHT:                               # duckt sich und greift nach der Spiegelblume
        bild.figur(4, 6, TATZE, FF)
    elif f < STOPP:                                 # rutscht steif quer über den See
        p = (f - RUTSCHT) / (STOPP - RUTSCHT)
        x = 4 + 40 * (1 - (1 - p) ** 2)
        bild.figur(round(x), 6, TATZE, FF)
        if (f // 3) % 2:
            bild.setze(round(x) + 1, 13, (255, 255, 255))
    else:
        bild.figur(46, 5, SITZT, FF, spiegeln=True)


bilder = szene("kammer", [],
    [eff("ausruf", 24, 14, 12, 0), eff("herz", 94, 26, 12, 0), eff("ausruf", RUTSCHT + 4, 14, 20, 0),
     eff("frage", STOPP + 6, 30, 50, 0)],
    ende=240, hinten=hinten, extra=extra)

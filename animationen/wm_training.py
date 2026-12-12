"""Der Weihnachtsmann trainiert für den engen Schornstein: Hanteln stemmen, schwitzen, Bauch einziehen. Dann springt er hinein – und passt genau."""
from szene import P, R, eff, fig, szene

NAME = "wm_training"
TITEL = "Training für den Schornstein"
MODELL = "Opus 5.5"

HANTEL, SPRUNG = 20, 150
ZIEGEL = (150, 50, 40)


def extra(bild, f, leer):
    if HANTEL <= f < 120:                               # die Hantel
        hoch = (f // 10) % 2
        y = 3 if hoch else 7
        bild.linie(10, y, 20, y, (160, 160, 170))
        bild.rechteck(9, y - 1, 2, 3, (40, 40, 50))
        bild.rechteck(20, y - 1, 2, 3, (40, 40, 50))
    if 60 <= f < 130 and f % 12 < 6:                    # Schweiß
        bild.setze(19, 3 + (f % 12) // 2, (100, 180, 255))
    bild.rechteck(46, 6, 12, 8, ZIEGEL)                 # der Schornstein
    bild.rechteck(45, 5, 14, 1, (110, 110, 120))
    for y in (8, 11):
        bild.linie(46, y, 57, y, (110, 40, 30))


bilder = szene("dach", [
    fig("weihnachtsmann", P(0, 15, **R), P(120, 15, **R), P(124, 15, haltung="steht", bewegung="wackeln", **R), P(140, 15, **R), P(SPRUNG, 30, **R), P(SPRUNG + 12, 51, y=5, bogen=6, **R), P(SPRUNG + 20, 51, y=5, bewegung="wackeln", **R), P(SPRUNG + 36, 51, y=8, **R), P(SPRUNG + 44, 51, y=22, **R), P(240, 51, y=22, **R))],
    [eff("stern", 60, 20, 15, 0), eff("ausruf", 126, 14, 15, 0), eff("frage", SPRUNG + 20, 20, 51, 0), eff("rauch", SPRUNG + 46, 40, 51, 3), eff("stern", SPRUNG + 50, 24, 56, 1), eff("herz", SPRUNG + 60, 30, 51, 0)],
    ende=240, extra=extra)

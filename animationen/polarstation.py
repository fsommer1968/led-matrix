"""Der Forscher folgt der Bärenspur immer rund um die Station. Dass der Bär hinter ihm herläuft, merkt er erst ganz zum Schluss."""
from basis import GELB, ROT, WEISS
from szene import L, P, R, eff, fig, szene

NAME = "polarstation"
TITEL = "Die Polarstation"
MODELL = "Opus 5.5"


def extra(bild, f, leer):
    for b in (bild, leer):                      # die Station steht davor
        b.rechteck(25, 5, 15, 8, ROT)
        b.rechteck(25, 4, 15, 1, WEISS)
        b.rechteck(26, 3, 13, 1, (215, 225, 245))
        b.rechteck(27, 13, 2, 1, (90, 92, 110))
        b.rechteck(36, 13, 2, 1, (90, 92, 110))
        b.rechteck(28, 7, 3, 3, (255, 200, 80))
        b.rechteck(34, 7, 3, 6, (110, 8, 8))
        b.rechteck(38, 0, 1, 4, (150, 155, 180))
    bild.setze(38, 0, (255, 60, 60) if f // 10 % 2 else (90, 10, 10))


SUCHT = dict(haltung="beugt")
bilder = szene("schneefeld", [
    # erste Runde: von links hinter der Station vorbei
    fig("wanderer", P(4, -8, **SUCHT, **R), P(50, 22, **SUCHT, **R), P(70, 42, **SUCHT, **R), P(100, 72, **SUCHT, **R)),
    fig("eisbaer_gross", P(30, -14, **R), P(80, 20, **R), P(102, 42, **R), P(136, 78, **R)),
    # zweite Runde: von rechts zurück
    fig("wanderer", P(120, 72, **SUCHT, **L), P(150, 50, **SUCHT, **L), P(160, 46, haltung="schaut", **L), P(172, 46, **SUCHT, **L), P(186, 34, **SUCHT, **L), P(206, 14, **SUCHT, **L), P(212, 8, haltung="steht", **L), P(220, 8, haltung="schaut", **R), P(224, 8, haltung="jubelt", bewegung="wackeln", **R), P(246, 8)),
    fig("eisbaer_gross", P(156, 78, **L), P(176, 54, **L), P(206, 31, **L), P(212, 24, **L), P(246, 24, **L))],
    [eff("frage", 24, 18, 8, 0), eff("frage", 154, 18, 47, 0), eff("ausruf", 216, 16, 8, 0), eff("herz", 230, 18, 22, 0)], ende=246, extra=extra)

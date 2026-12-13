"""Zwei Kinder schmücken eine kleine Tanne im Wald mit Äpfeln, Nüssen und Meisenknödeln. Kaum sind sie weg, kommen Hase, Reh und Rotkehlchen zum Festessen."""
from szene import L, P, R, eff, fig, szene
from _winterbild import winterhimmel

NAME = "tierbaum"
TITEL = "Ein Baum für die Tiere"
MODELL = "Opus 5.5"

FUTTER = (((29, 7), 40, (230, 30, 30)), ((34, 9), 52, (220, 190, 60)), ((31, 10), 64, (150, 90, 40)), ((33, 6), 76, (230, 30, 30)), ((28, 11), 88, (220, 190, 60)))
WEG = 100


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)


def extra(bild, f, leer):
    for (x, y), t, farbe in FUTTER:
        if f >= t and not (y == 11 and f > 170):
            bild.rechteck(x, y, 2, 2, farbe)


bilder = szene("kammer", [
    fig("tanne", P(0, 31), P(240, 31)),
    fig("kind_rot", P(0, -6, **R), P(34, 22, **R), P(40, 22, haltung="jubelt", **R), P(46, 22, **R), P(64, 22, haltung="jubelt", **R), P(70, 22, **R), P(90, 22, haltung="jubelt", **R), P(WEG, 22, **L), P(WEG + 24, -6, **L)),
    fig("kind_gelb", P(0, -14, **R), P(40, 40, **L), P(52, 40, haltung="jubelt", **L), P(58, 40, **L), P(76, 40, haltung="jubelt", **L), P(82, 40, **L), P(WEG, 40, **L), P(WEG + 30, -6, **L)),
    fig("hase", P(WEG + 30, -8, haltung="satz", **R), P(WEG + 60, 22, haltung="satz", **R), P(WEG + 66, 22, haltung="frisst", **R), P(240, 22, haltung="frisst", **R)),
    fig("reh", P(WEG + 50, 72, **L), P(WEG + 90, 44, **L), P(WEG + 96, 44, haltung="frisst", **L), P(240, 44, haltung="frisst", **L)),
    fig("rotkehlchen", P(WEG + 70, 70, y=2, haltung="fliegt", **L), P(WEG + 96, 34, y=5, haltung="fliegt", **L), P(WEG + 100, 34, y=5, **L), P(240, 34, y=5, **L))],
    [eff("herz", WEG + 80, 30, 22, 1), eff("herz", WEG + 110, 30, 44, 1), eff("note", WEG + 104, 30, 38, 0)],
    wetter="schnee", ende=240, hinten=hinten, extra=extra)

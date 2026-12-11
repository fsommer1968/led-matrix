"""Am Nachthimmel stauen sich die Schlitten vor einer roten Ampel. Sie springt auf Grün, alle sausen los – nur das Rotkehlchen kommt wieder zu spät."""
from basis import GELB, GRUEN, ROT
from szene import P, R, eff, fig, szene

NAME = "himmelsampel"
TITEL = "Rote Ampel am Himmel"
MODELL = "Opus 5.5"


def extra(bild, f, leer):
    bild.rechteck(56, 11, 1, 4, (90, 90, 110))
    bild.rechteck(54, 0, 5, 11, (38, 38, 50))
    gruen, gelb = 136 <= f < 206, 122 <= f < 136 or 206 <= f < 214
    an = 2 if gruen else 1 if gelb else 0
    for k, farbe in enumerate((ROT, GELB, (0, 255, 60))):
        c = farbe if k == an else (12, 12, 12)
        bild.rechteck(55, 1 + k * 3 + (k > 0), 3, 2 + (k == an), c)


def schlitten(k):
    halt, an, los = 44 - 17 * k, 10 + 26 * k, 138 + 10 * k
    return fig("weihnachtsschlitten", P(an, -10, y=13, **R), P(an + 30, halt, y=13, bewegung="wackeln" if k == 0 else None, **R),
               P(los, halt, y=13, **R), P(los + 24, 74, y=9))


bilder = szene("himmel", [*map(schlitten, range(3)),
    fig("rotkehlchen", P(176, -6, y=9, haltung="fliegt", **R), P(212, 42, y=8, haltung="fliegt", bewegung="schweben", **R), P(254, 42, y=8))],
    [eff("ausruf", 98, 20, 22, 0), eff("ausruf", 216, 24, 34, 0)], extra=extra)

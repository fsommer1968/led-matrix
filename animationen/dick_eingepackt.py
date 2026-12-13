"""Das Kind ist für den Schnee so dick eingepackt, dass es nur noch watscheln kann. Oben am Hang kippt es um und kullert wie ein Ball hinunter – unten steht es fröhlich wieder auf."""
from szene import P, L, eff, fig, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "dick_eingepackt"
TITEL = "Dick eingepackt"
MODELL = "Opus 5.5"

KIPPT, UNTEN = 80, 140
JACKE, MUETZE, HAUT, SCHAL = (40, 120, 220), (220, 30, 40), (220, 180, 150), (255, 200, 0)
WEG = [(0, 2, 10), (KIPPT, 12, 11), (UNTEN, 44, 13)]


def hang(x):
    return min(13, 10 + max(0, x - 4) * 3 // 40)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
        for x in range(64):
            b.rechteck(x, hang(x), 1, 16 - hang(x), (235, 240, 255))


def kind(bild, x, y, rolle):
    """Rundes Kind, (x, y) = Mitte unten."""
    bild.rechteck(x - 3, y - 5, 7, 5, JACKE)
    bild.rechteck(x - 2, y - 6, 5, 1, JACKE)
    if rolle is None:
        bild.rechteck(x - 1, y - 8, 3, 2, HAUT)
        bild.rechteck(x - 2, y - 9, 5, 1, MUETZE)
        bild.rechteck(x - 2, y - 6, 5, 1, SCHAL)
        bild.setze(x - 2, y, JACKE)
        bild.setze(x + 2, y, JACKE)
    else:                                               # Roll-Phase: Mütze wandert um den Ball
        punkte = ((0, -6), (4, -3), (0, 0), (-4, -3))
        dx, dy = punkte[rolle % 4]
        bild.rechteck(x + dx - 1, y + dy - 1, 2, 2, MUETZE)


def extra(bild, f, leer):
    if f < KIPPT:
        x = 2 + f // 8
        kind(bild, x + (f // 4) % 2, hang(x) - 1, None)
    elif f < UNTEN:
        x, _ = pfad(f, WEG)
        x = round(x)
        kind(bild, x, hang(x) - 1, (f - KIPPT) // 3)
    else:
        kind(bild, 44, 12, None)


bilder = szene("kammer", [fig("mama", P(60, 72, **L), P(UNTEN + 10, 54, **L), P(240, 54, **L))],
               [eff("frage", 40, 20, 4, 0), eff("ausruf", KIPPT, 15, 12, 0), eff("stern", UNTEN, 12, 44, 3), eff("herz", UNTEN + 30, 40, 44, 0)],
               ende=240, hinten=hinten, extra=extra)

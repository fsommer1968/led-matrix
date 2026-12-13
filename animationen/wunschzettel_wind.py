"""Ein Kind hält seinen Wunschzettel in der Hand, da reißt ihn ein Windstoß davon. Ein Rotkehlchen schnappt ihn aus der Luft und bringt ihn dem Weihnachtsmann, der ihn liest und dem Kind zuwinkt."""
from szene import P, R, L, eff, fig, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "wunschzettel_wind"
TITEL = "Der Wunschzettel fliegt"
MODELL = "Opus 5.5"

WIND, SCHNAPP, WEG, LIEST = 60, 112, 136, 176
PAPIER, SCHRIFT, BOE = (245, 245, 250), (120, 120, 140), (235, 240, 255)
FLUG = [(WIND, 17, 8), (75, 26, 4), (90, 36, 2), (SCHNAPP, 41, 4)]
VOGEL = [(90, 72, 1), (SCHNAPP, 42, 2), (WEG, 72, 0)]


def zettel(bild, x, y):
    bild.rechteck(x, y, 2, 3, PAPIER)
    bild.setze(x, y + 1, SCHRIFT)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
    if WIND - 4 <= f < WIND + 20:                       # Windstoß
        for k, y in enumerate((3, 7, 10)):
            x = (f - WIND + 4) * 3 - 6 - k * 7
            bild.rechteck(x, y, 5, 1, BOE)


def extra(bild, f, leer):
    if f < WIND:
        zettel(bild, 17, 8)
    elif f < SCHNAPP:
        x, y = pfad(f, FLUG)
        zettel(bild, round(x), round(y + (f // 5) % 2))
    elif f < WEG:
        x, y = pfad(f, VOGEL)
        zettel(bild, round(x) - 1, round(y) + 4)
    elif f >= LIEST:
        zettel(bild, 42, 5)


bilder = szene("kammer", [
    fig("kind_rot", P(0, 14, **R), P(WIND + 2, 14, **R), P(WIND + 20, 14, bewegung="huepfen", **R), P(100, 14, **R),
        P(196, 14, **R), P(198, 14, haltung="jubelt", **R), P(240, 14, haltung="jubelt", **R)),
    fig("rotkehlchen", P(90, 72, y=5, haltung="fliegt", **L), P(SCHNAPP, 42, y=6, haltung="fliegt", **L),
        P(WEG, 72, y=4, haltung="fliegt", **R)),
    fig("weihnachtsmann", P(146, 74, **L), P(LIEST, 48, **L), P(240, 48, **L))],
    [eff("ausruf", WIND + 4, 18, 14, 1), eff("frage", 96, 24, 14, 1), eff("herz", 186, 30, 48, 0),
     eff("herz", 204, 30, 14, 2)],
    ende=240, hinten=hinten, extra=extra)

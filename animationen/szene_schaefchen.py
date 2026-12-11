"""Ein Wichtel zählt im Bett Schäfchen: eins, zwei, drei springen über den Zaun. Die Nummer vier ist ein Schwein – und der Zaun hinüber."""
from basis import GELB, HELLBRAUN, ROT, WEISS, klein_text
from figuren import FIGUREN
from szene import L, P, eff, fig, schnarchen, szene

NAME = "szene_schaefchen"
TITEL = "Schäfchen zählen"
MODELL = "Opus 5.5"

ZAUN = (150, 85, 25)
WACH = 178                                      # da kracht das Schwein in den Zaun
START = (4, 44, 84)                             # die drei Schafe


def hinten(bild, f, leer):
    if f < WACH:                                # Zaun
        for x in (40, 44, 48):
            bild.rechteck(x, 8, 1, 6, ZAUN)
        bild.rechteck(39, 9, 11, 1, ZAUN)
        bild.rechteck(39, 11, 11, 1, ZAUN)
    else:
        bild.rechteck(36, 13, 9, 1, ZAUN)
        bild.linie(47, 13, 51, 10, ZAUN)


def extra(bild, f, leer):
    hoch = 0 if f < WACH else 3 if f < WACH + 10 else 2
    w = FIGUREN["wichtel"]
    bild.figur(3, 6 - hoch, w["haltungen"]["steht"][0][:6], w["farben"])
    if f < WACH:                                # Augen zu
        for dx, c in enumerate(w["haltungen"]["steht"][0][2]):
            if c == "k":
                bild.setze(3 + dx, 8, (200, 140, 100))
    bild.rechteck(0, 7, 1, 7, HELLBRAUN)        # Bett
    bild.rechteck(1, 10, 2, 2, WEISS)
    bild.rechteck(3, 10, 11, 3, (0, 70, 200))
    bild.rechteck(1, 12, 14, 1, HELLBRAUN)
    bild.rechteck(14, 9, 1, 5, HELLBRAUN)
    zahl = sum(f >= t + 18 for t in START)
    if zahl and f < 160:
        klein_text(bild, 25, 1, str(zahl), GELB)
    elif WACH <= f < 240:
        klein_text(bild, 25, 1, "4", ROT if f // 5 % 2 else GELB)
    if f < WACH:
        schnarchen(bild, f, 9, 3)


def schaf(t):
    return fig("schaf", P(t, 68), P(t + 14, 53, bogen=7), P(t + 30, 33), P(t + 42, 23, bogen=8), P(t + 58, -6))


bilder = szene("schneefeld", [*map(schaf, START),
    fig("schwein", P(128, 74), P(150, 60, **L), P(166, 60, bogen=2, **L), P(WACH, 46, bewegung="wackeln", **L), P(202, 46, **L), P(230, 26, **L), P(254, 26))],
    [eff("frage", WACH, 62, 31, 1), eff("ausruf", WACH, 24, 11, 1), eff("herz", 226, 28, 33, 4)], hinten=hinten, extra=extra)

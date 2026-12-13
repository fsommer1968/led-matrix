"""Am Weihnachtsmorgen landet der leere Schlitten am Nordpol, und die Wichtel jubeln. Der Weihnachtsmann schafft es noch ein paar Schritte – dann schläft er im Stehen ein."""
from szene import P, R, L, eff, fig, gestalt, schnarchen, szene
from _winterbild import winterhimmel

NAME = "wm_heimkehr"
TITEL = "Heimkehr am Weihnachtsmorgen"
MODELL = "Opus 5.5"

LANDUNG, AUSSTIEG, SCHLAF = 70, 95, 140


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
        b.rechteck(0, 13, 64, 1, (255, 255, 255))
        b.rechteck(50, 6, 13, 7, (130, 70, 30))        # Werkstatt
        for d in range(5):
            b.rechteck(49 + d, 5 - d, 15 - 2 * d, 1, (200, 20, 30))
        b.rechteck(55, 9, 3, 4, (70, 35, 10))
        b.rechteck(51, 8, 2, 2, (255, 210, 80))
        b.rechteck(60, 8, 2, 2, (255, 210, 80))
    if f >= AUSSTIEG:
        bild.figur(12, 4, LEER, _F, False)


_Z, _F = gestalt("weihnachtsschlitten")
LEER = [("".join("." if c in "wrha" else c for c in z)) if i < 5 else z for i, z in enumerate(_Z)]   # ohne Fahrer


def extra(bild, f, leer):
    if f >= SCHLAF:
        schnarchen(bild, f, 33, 0)


W = dict(haltung="jubelt")
bilder = szene("kammer", [
    fig("weihnachtsschlitten", P(0, -12, y=2, **R), P(LANDUNG, 18, **R), P(AUSSTIEG, 18, **R)),
    fig("wichtel", P(0, 40), P(LANDUNG, 40, **W), P(LANDUNG + 40, 40, **W), P(SCHLAF + 10, 40, **L), P(SCHLAF + 30, 42, **L), P(240, 42, **L)),
    fig("wichtel", P(0, 46, **L), P(LANDUNG + 4, 46, **W), P(LANDUNG + 44, 46, **W), P(SCHLAF + 14, 46, **L), P(SCHLAF + 34, 47, **L), P(240, 47, **L)),
    fig("wichtel", P(0, 34), P(LANDUNG + 2, 34, **W), P(LANDUNG + 42, 34, **W), P(SCHLAF + 12, 34, **L), P(SCHLAF + 32, 38, **L), P(240, 38, **L)),
    fig("weihnachtsmann", P(AUSSTIEG, 17, **R), P(AUSSTIEG + 30, 31, **R), P(240, 31, **R))],
    [eff("stern", LANDUNG, 12, 18, 8), eff("note", LANDUNG + 5, 30, 40, 3), eff("frage", SCHLAF + 30, 30, 40, 0), eff("herz", 200, 30, 38, 2)],
    ende=240, hinten=hinten, extra=extra)

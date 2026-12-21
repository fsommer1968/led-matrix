"""Der Schwan schläft auf dem Teich, beim ersten Knall flattert er auf und fliegt mitten durch das Feuerwerk. Als er wieder landet, schimmert sein Gefieder in allen Farben."""
from szene import blume, eff, gestalt, schnarchen, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "bunter_schwan"
TITEL = "Der bunte Schwan"
MODELL = "Opus 5.5"

WASSER, WELLE = (0, 30, 100), (40, 90, 170)
TL, TR = 8, 56                                      # Teich von TL bis vor TR
STEHT, SF = gestalt("schwan", "steht")
SCHWIMMT = STEHT[:9]                                # ohne Füße, sie sind unter Wasser
SCHLAEFT = ["..........", "......aa..", "......abcc", "..a..aaaa.", "..aaaddddaaa", "..aaaaaaaaa", "...aaaaaaa"]
FLIEGT = [gestalt("schwan", "fliegt", k)[0] for k in range(2)]
SX = 24                                             # Platz auf dem Teich
# Flug (Bild, x, y der linken oberen Ecke) und die Knalle, durch die er fliegt
WEG = [(48, SX, 2), (76, 42, 0), (90, 44, 0), (124, 6, 0), (136, 6, 0), (160, SX, 2)]
KNALLE = ((40, 50, 3, (255, 200, 0)), (70, 50, 4, (255, 0, 160)), (98, 32, 3, (0, 200, 255)),
          (116, 14, 4, (0, 230, 80)))
BUNT = ((255, 0, 0), (255, 140, 0), (255, 220, 0), (0, 220, 60), (0, 150, 255), (170, 70, 255), (255, 0, 160))


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=12)
        b.rechteck(TL, 12, TR - TL, 4, WASSER)
    for x in range(TL + 3, TR - 2, 8):
        bild.rechteck(x + (f // 18) % 2, 14, 2, 1, WELLE)


def farben(f):
    """Je mehr Knalle er durchflogen hat, desto mehr Zeilen schimmern bunt (von unten nach oben)."""
    n = sum(1 for t, *_ in KNALLE[1:] if f >= t + 8)
    if f >= 164:
        n = 4
    return n


def bunt_malen(bild, x0, y0, zeilen, n, f, spiegeln=False):
    """Zeichnet den Schwan und färbt die untersten Zeilen seines Gefieders bunt."""
    hoehe = len(zeilen)
    for i, z in enumerate(zeilen):
        farbe = dict(SF)
        if i >= hoehe - 2 * n:                      # zwei Zeilen je Knall
            farbe["a"] = BUNT[(i + f // 10) % len(BUNT)]
            farbe["d"] = BUNT[(i + 3 + f // 10) % len(BUNT)]
        bild.figur(x0, y0 + i, [z], farbe, spiegeln=spiegeln)


def extra(bild, f, leer):
    for t, x, y, c in KNALLE:
        blume(bild, f, t, x, y, c, 4)
    if f < WEG[0][0]:                               # schläft, bis es knallt
        if f < 40:
            bild.figur(SX, 5, SCHLAEFT, SF)
            schnarchen(bild, f, SX + 11, 2)
        else:                                       # wach! hebt den Hals und flattert
            bild.figur(SX, 3 - (f // 3) % 2, SCHWIMMT, SF)
    elif f < WEG[-1][0]:
        x, y = pfad(f, WEG)
        links = 90 <= f < 136
        bunt_malen(bild, round(x), round(y), FLIEGT[(f // 4) % 2], farben(f), f, spiegeln=links)
    else:
        bunt_malen(bild, SX, 3, SCHWIMMT, 4 if f >= 164 else farben(f), f)


bilder = szene("kammer", [],
    [eff("ausruf", 40, 12, SX + 8, 0), eff("herz", 176, 30, SX + 14, 0), eff("stern", 196, 20, SX - 4, 1)],
    ende=240, hinten=hinten, extra=extra)

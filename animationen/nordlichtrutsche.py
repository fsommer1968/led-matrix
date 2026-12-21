"""Der Pinguin hüpft auf das tief hängende grüne Band des Nordlichts und wird langsam hinaufgetragen. Oben angekommen rutscht er auf dem Bauch den langen Bogen hinunter, genau zu den staunenden anderen Pinguinen."""
import math

from szene import eff, gestalt, szene
from _winterbild import winterhimmel

NAME = "nordlichtrutsche"
TITEL = "Die Nordlichtrutsche"
MODELL = "Opus 5.5"

GRUEN, DUNKEL, HELL = (0, 170, 70), (0, 70, 40), (150, 255, 180)
LINKS, RECHTS = 10, 44                              # Fußpunkte des Lichtbands
STEHT, PF = gestalt("pinguin", "steht")
JUBEL = [gestalt("pinguin", "jubelt", k)[0] for k in range(2)]
BAUCH, _ = gestalt("pinguin", "rutscht")


def band_y(x):
    return 12 - 9 * math.sin(math.pi * (x - LINKS) / (RECHTS - LINKS))


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        for x in range(LINKS, RECHTS + 1):
            y = round(band_y(x))
            b.rechteck(x, y, 1, 1, GRUEN)
            if y < 12:
                b.rechteck(x, y + 1, 1, 1, DUNKEL)
    for x in range(LINKS + (f // 3) % 6, RECHTS, 6):   # Funkeln wandert das Band entlang
        bild.setze(x, round(band_y(x)), HELL)


def bauch(bild, cx):
    """Der Pinguin liegt auf dem Bauch und schmiegt sich Spalte für Spalte an die Krümmung des Bandes."""
    x0 = round(cx) - 6
    for c in range(12):
        x = min(RECHTS, max(LINKS, x0 + c))
        bild.figur(x0 + c, round(band_y(x)) - 4, [z[c] for z in BAUCH], PF)


def rutscher(f):
    """Mitte des Pinguins auf dem Band: hinauf getragen, dann hinunter gerutscht."""
    if f < 130:
        return 13 + 14 * max(0, f - 44) / 86
    p = min(1, (f - 130) / 32)
    return 27 + (RECHTS - 2 - 27) * p * p


def extra(bild, f, leer):
    # die beiden Zuschauer rechts, sie schauen zum Band
    for x, k in ((56, 1), (48, 0)):
        if f >= 166:
            bild.figur(x, 3, JUBEL[(f // 6 + k) % 2], PF, spiegeln=True)
        else:
            bild.figur(x, 3, STEHT, PF, spiegeln=True)
    if f < 30:                                      # steht unten und schaut hinauf
        bild.figur(1, 3, STEHT, PF)
    elif f < 44:                                    # Hüpfer auf das Bandende
        p = (f - 30) / 14
        x = 1 + 6 * p
        y = 3 - 6 * 4 * p * (1 - p)
        bild.figur(round(x), round(y + (band_y(13) - 13) * p), STEHT, PF)
    elif f < 166:
        bauch(bild, rutscher(f))
    else:
        if f < 176:
            bild.figur(37, 3, STEHT, PF)
        else:
            bild.figur(37, 3, JUBEL[(f // 6) % 2], PF)


bilder = szene("kammer", [],
    [eff("ausruf", 20, 14, 3, 0), eff("frage", 120, 20, 56, 0), eff("stern", 164, 18, 42, 2),
     eff("herz", 190, 26, 52, 0)],
    ende=240, hinten=hinten, extra=extra)

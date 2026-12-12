"""Hoch über den Wolken muss das Rentier niesen. Der Schlitten macht einen Satz, drei Päckchen purzeln heraus – und das Rentier bekommt einen warmen Schal."""
from basis import WEISS
from szene import P, R, eff, fig, szene, zwischen

NAME = "rentier_niest"
TITEL = "Hatschi!"
MODELL = "Opus 5.5"

NIES, SCHAL = 96, 150
FARBEN = [(220, 30, 40), (40, 90, 255), (255, 200, 0)]


def satz(f):
    u = f - NIES
    return -round(4 * (1 - abs(u - 6) / 6)) if 0 <= u < 12 else 0


def extra(bild, f, leer):
    dy = satz(f)
    x = round(zwischen(f, 0, 40, -24, 0))
    bild.linie(x + 26, 6 + dy, x + 31, 5 + dy, (200, 160, 90))   # die Zügel
    if NIES - 10 <= f < NIES:                           # Anlauf zum Niesen
        bild.setze(x + 41, 3, WEISS)
    if NIES <= f < NIES + 10:                           # Hatschi
        for k in range(6):
            bild.setze(x + 42 + k + (f - NIES) // 2, 3 + (k % 3) - 1, WEISS)
    for i in range(3):                                  # die Päckchen fallen
        u = f - NIES - 2 - 3 * i
        if 0 <= u < 30:
            bild.rechteck(x + 14 + 4 * i - u // 6, 4 + u // 2, 3, 3, FARBEN[i])
            bild.setze(x + 15 + 4 * i - u // 6, 4 + u // 2, (255, 230, 120))
    if f >= SCHAL:                                      # der Schal
        bild.rechteck(x + 36, 4 + dy, 3, 1, (220, 20, 40))
        bild.setze(x + 36, 5 + dy, WEISS)
        bild.setze(x + 35, 5 + dy + (f // 6) % 2, (220, 20, 40))


SCHW = dict(bewegung="schweben")
bilder = szene("himmel", [
    fig("weihnachtsschlitten", P(0, -4, **SCHW, **R), P(40, 20, **SCHW, **R), P(NIES, 20, **SCHW, **R), P(NIES + 1, 20, y=6, **R), P(NIES + 8, 20, **SCHW, **R), P(244, 20, **SCHW, **R)),
    fig("rentier", P(0, 13, **SCHW, **R), P(40, 37, **SCHW, **R), P(NIES, 37, bewegung="wackeln", **R), P(NIES + 12, 37, **SCHW, **R), P(244, 37, **SCHW, **R))],
    [eff("ausruf", NIES + 2, 14, 20, 0), eff("frage", NIES + 20, 24, 37, 0), eff("herz", SCHAL + 6, 30, 38, 0), eff("stern", SCHAL + 20, 24, 24, 0)],
    wetter="sternschnuppen", ende=244, extra=extra)

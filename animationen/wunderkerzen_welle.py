"""Fünf Kinder stehen in der Silvesternacht in einer Reihe. Eins nach dem anderen zündet seine Wunderkerze an, und eine Funkenwelle läuft hin und her."""
from szene import P, R, fig, szene
from _winterbild import winterhimmel

NAME = "wunderkerzen_welle"
TITEL = "Die Wunderkerzen-Welle"
MODELL = "Opus 5.5"

KINDER = (("kind_rot", 8), ("kind_pink", 20), ("kind_gelb", 32), ("kind_rot", 44), ("kind_pink", 56))
START = 40


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def extra(bild, f, leer):
    if f < START:
        return
    welle = ((f - START) // 6) % 8
    welle = welle if welle < 5 else 8 - welle
    for i, (_, x) in enumerate(KINDER):
        oben = 3
        bild.rechteck(x + 3, oben + 1, 1, 4, (150, 150, 160))
        if i != welle:
            bild.setze(x + 3, oben, (180, 120, 60))
            continue
        for k in range(9):
            if (f // 2 + k + i) % 3:
                bild.setze(x + 3 + (k * 5 + f) % 7 - 3, oben + (k * 3 + f) % 5 - 2, ((255, 230, 120), (255, 255, 255))[k % 2])


bilder = szene("kammer", [fig(n, P(0, x, haltung="jubelt" if i % 2 else "steht", **R), P(240, x, haltung="jubelt" if i % 2 else "steht", **R)) for i, (n, x) in enumerate(KINDER)],
               ende=240, hinten=hinten, extra=extra)

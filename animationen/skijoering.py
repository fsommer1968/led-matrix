"""Das Pferd zieht den Skifahrer durch den Schnee. Auf dem Rückweg hat es keine Lust mehr und lässt sich selber ziehen."""
from basis import GELB, WEISS
from szene import L, P, R, eff, fig, gestalt, szene, zwischen

NAME = "skijoering"
TITEL = "Skijöring"
MODELL = "Opus 5.5"

HIN, RUECK = (6, 96), (128, 246)


def extra(bild, f, leer):
    pferd, pf = gestalt("pferd", "geht" if HIN[0] < f < HIN[1] else "steht", f // 4 % 2 if HIN[0] < f < HIN[1] else 0)
    ski, sf = gestalt("skifahrer", "tief")
    steht, stf = gestalt("skifahrer", "steht")
    if f < HIN[1] + 4:
        x = round(zwischen(f, *HIN, -44, 72))
        px = x + 26
        hopp = f // 4 % 2
        bild.figur(px, 14 - len(pferd) - hopp, pferd, pf)
        bild.linie(x + 6, 10, px + 1, 9, (255, 200, 0))
        bild.figur(x, 14 - len(ski), ski, sf)
        for k in range(5):
            bild.setze(x - 2 - k * 2, 13 - (f + k * 2) % 4, WEISS)
            bild.setze(px - 1 + k, 13 - (f + k) % 3, WEISS)
    elif f >= RUECK[0]:                         # jetzt zieht der Skifahrer das Pferd auf dem Schlitten
        x = round(zwischen(f, *RUECK, 68, -34))
        ruck = f // 8 % 2
        bild.figur(x + ruck, 14 - len(steht), steht, stf, spiegeln=True)
        sx = x + 13
        bild.linie(x + 6, 10, sx, 11, (255, 200, 0))
        bild.figur(sx + 1, 11 - len(pferd) + 1, pferd, pf, spiegeln=True)
        bild.rechteck(sx, 11, 18, 1, (225, 30, 40))
        bild.rechteck(sx, 13, 18, 1, (180, 120, 50))
        for k in (2, 15):
            bild.setze(sx + k, 12, (180, 120, 50))
        if f // 5 % 2:                          # Schweißtropfen
            bild.setze(x + 5, 7, (120, 200, 255))
        bild.setze(x + 7, 6 + f // 4 % 3, (120, 200, 255))


bilder = szene("schneefeld", [], [eff("frage", 104, 20, 32, 2), eff("note", 152, 24, 60, 1), eff("note", 190, 24, 46, 1), eff("stern", 176, 14, 34, 2)], wetter="mond", ende=250, extra=extra)

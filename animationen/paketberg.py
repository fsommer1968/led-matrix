"""Die Wichtel türmen Pakete auf den Schlitten, bis der Stapel ganz hoch ist. Da zieht das Rentier an, alle Pakete purzeln herunter, und das oberste landet genau auf der Mütze des Wichtels."""
from szene import eff, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "paketberg"
TITEL = "Der Paketberg"
MODELL = "Opus 5.5"

WICHTEL, WF = gestalt("wichtel", "steht")
WIRFT = [gestalt("wichtel", "jubelt", k)[0] for k in range(2)]
SCHLITTEN, SF = gestalt("schlitten")
RENTIER, RF = gestalt("rentier", "steht")
SEIL = (150, 150, 170)
PAKETE = (((230, 0, 40), (255, 210, 0)), ((0, 90, 255), (255, 210, 0)), ((0, 170, 50), (255, 0, 60)))
WX = 5                                              # Wichtel
LEGT = (20, 46, 72)                                 # wann welches Paket hinaufgeworfen wird
RUCK = 104                                          # das Rentier zieht an
SWEG = [(0, 14, 0), (RUCK, 14, 0), (RUCK + 6, 21, 0), (240, 21, 0)]
# wo die Pakete nach dem Ruck landen: (x, y)
LANDET = ((12, 10), (19, 10), (WX, 2))


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)


def paket(bild, x, y, farben):
    grund, band = farben
    bild.rechteck(x, y, 5, 3, grund)
    bild.rechteck(x + 2, y, 1, 3, band)


def extra(bild, f, leer):
    sx = round(pfad(f, SWEG)[0])
    rx = sx + 17
    bild.figur(sx, 7, SCHLITTEN, SF)
    bild.linie(sx + 10, 10, rx + 1, 10, SEIL)
    gerissen = f >= RUCK + 26
    bild.figur(rx, 3, RENTIER, RF, spiegeln=gerissen)
    for i, t in enumerate(LEGT):
        ziel = (sx + 3, 6 - 3 * i)
        u = f - t
        if u < 0:
            continue
        if f < RUCK:                                # fliegt im Bogen hinauf und bleibt liegen
            p = min(1, u / 12)
            x = WX + (ziel[0] - WX) * p
            y = 5 + (ziel[1] - 5) * p - 8 * p * (1 - p)
            paket(bild, round(x), round(y), PAKETE[i])
        else:                                       # nach dem Ruck purzeln alle nach hinten
            p = min(1, (f - RUCK) / (14 + 4 * i))
            x0, y0 = 17, 6 - 3 * i
            lx, ly = LANDET[i]
            x = x0 + (lx - x0) * p
            y = y0 + (ly - y0) * p - 5 * p * (1 - p)
            paket(bild, round(x), round(y), PAKETE[i])
    werfen = any(t - 4 <= f < t + 4 for t in LEGT)
    bild.figur(WX, 5, WIRFT[(f // 4) % 2] if werfen else WICHTEL, WF)


bilder = szene("kammer", [],
    [eff("ausruf", RUCK + 2, 12, 14, 0), eff("frage", RUCK + 30, 24, 40, 0), eff("stern", RUCK + 26, 14, 7, 0)],
    ende=240, hinten=hinten, extra=extra)

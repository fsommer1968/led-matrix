"""Der Fuchs hört die Maus unter dem Schnee und springt im hohen Bogen kopfüber hinein. Doch hinter ihm schaut die Maus aus einem ganz anderen Loch und huscht davon."""
from szene import eff, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "mausesprung"
TITEL = "Der Mäusesprung"
MODELL = "Opus 5.5"

SCHNEE, KANTE, LOCH = (200, 215, 240), (240, 245, 255), (60, 70, 110)
GEHT = [gestalt("fuchs", "geht", k)[0] for k in range(2)]
FF = gestalt("fuchs")[1]
LAUSCHT, _ = gestalt("fuchs", "lauscht")
ABSPRUNG, _ = gestalt("fuchs", "absprung")
FLUG, _ = gestalt("fuchs", "flug")
KOPFUEBER, _ = gestalt("fuchs", "kopfueber")
STRAMPELT = [gestalt("fuchs", "strampelt", k)[0] for k in range(3)]
SITZT, _ = gestalt("fuchs", "sitzt")
SCHUETTELT = [gestalt("fuchs", "schuettelt", k)[0] for k in range(2)]
MAUS, MF = gestalt("maeuschen", "steht")
LAUSCHEN, SPRUNG, DRIN, RAUS, MAUS_T = 36, 74, 94, 160, 112
ZIEL = 40                                           # wo der Fuchs eintaucht
LOCH_X = 6                                          # wo die Maus herausschaut


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
    if MAUS_T <= f:
        bild.rechteck(LOCH_X, 13, 5, 1, LOCH)
    if f >= DRIN:
        bild.rechteck(ZIEL, 13, 6, 1, LOCH)


def extra(bild, f, leer):
    if f < LAUSCHEN:                                # trottet herein
        x = round(-14 + 34 * f / LAUSCHEN)
        bild.figur(x, 6, GEHT[(f // 4) % 2], FF)
    elif f < SPRUNG - 6:                            # lauscht mit gespitzten Ohren
        bild.figur(20, 5, LAUSCHT, FF)
    elif f < SPRUNG:
        bild.figur(22, 4, ABSPRUNG, FF)
    elif f < DRIN:                                  # hoher Bogen
        p = (f - SPRUNG) / (DRIN - SPRUNG)
        x = 22 + (ZIEL - 6 - 22) * p
        y = 4 - 8 * p * (1 - p) * 2
        bild.figur(round(x), round(y), FLUG, FF)
    elif f < RAUS:                                  # steckt kopfüber im Schnee und strampelt
        if f < DRIN + 14:
            bild.figur(ZIEL, 4, KOPFUEBER, FF)
        else:                                       # nur Hinterbeine und Schwanz zappeln heraus
            bild.figur(ZIEL - 1, 7, STRAMPELT[(f // 5) % 3], FF)
    elif f < RAUS + 30:                             # zieht sich heraus und schüttelt den Schnee ab
        bild.figur(ZIEL - 4, 5, SCHUETTELT[(f // 3) % 2], FF)
    else:
        bild.figur(ZIEL - 4, 5, SITZT, FF, spiegeln=True)
    # der Schnee verdeckt den Kopf des Fuchses
    if DRIN <= f < RAUS:
        bild.rechteck(ZIEL - 2, 13, 10, 3, SCHNEE)
        bild.rechteck(ZIEL - 2, 13, 10, 1, KANTE)
        bild.rechteck(ZIEL, 13, 6, 1, LOCH)
    # die Maus schaut hinten aus einem anderen Loch und huscht davon
    if MAUS_T <= f < 196:
        if f < 176:
            h = min(4, 1 + (f - MAUS_T) // 3)
            bild.figur(LOCH_X, 13 - h, MAUS[:h], MF)
        else:
            x = round(LOCH_X - (f - 176) * 0.8)
            bild.figur(x, 7, MAUS, MF, spiegeln=True)


bilder = szene("kammer", [],
    [eff("note", 50, 20, 34, 6), eff("stern", DRIN, 12, ZIEL + 3, 6), eff("herz", MAUS_T + 20, 30, LOCH_X + 3, 2),
     eff("frage", RAUS + 32, 30, ZIEL - 2, 0)],
    ende=240, hinten=hinten, extra=extra)

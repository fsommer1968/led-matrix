"""Der Pinguin wagt sich wackelig aufs Eis und rudert mit den Flossen, bis die Robbe ihn sanft anschiebt. Dann gleitet er übers Eis und dreht zum Schluss elegante Pirouetten."""
from szene import eff, gestalt, szene
from _pfad import pfad

NAME = "pinguin_eislauf"
TITEL = "Eislauf mit Anschub"
MODELL = "Opus 5.5"

HIMMEL, UFER, EIS, GLANZ, SPUR = (110, 160, 220), (225, 235, 250), (150, 210, 240), (215, 245, 255), (110, 170, 215)
PING, PF = gestalt("pinguin", "steht")
JUBEL = [gestalt("pinguin", "jubelt", k)[0] for k in range(2)]
ROBBE, RF = gestalt("robbe", "steht")
RGEHT = [gestalt("robbe", "geht", k)[0] for k in range(2)]
PWEG = [(0, 20, 0), (96, 20, 0), (100, 21, 0), (150, 46, 0), (240, 46, 0)]
RWEG = [(0, -18, 0), (70, -18, 0), (90, 3, 0), (100, 5, 0), (120, 0, 0), (240, 0, 0)]
WACKELT, SCHUBS, DREHT = 16, 96, 156


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 12, HIMMEL)
        b.rechteck(0, 12, 64, 4, EIS)
        b.rechteck(0, 12, 64, 1, UFER)
        for x in (8, 30, 50):
            b.rechteck(x, 14, 4, 1, GLANZ)


def wackelig(zeilen, f):
    """Der Oberkörper schwankt hin und her."""
    d = (f // 5) % 4
    d = (0, 1, 0, -1)[d]
    return [("." * max(0, d) + z)[: len(z)] if d > 0 else (z[-d:] + "." * (-d)) if d < 0 else z
            for z in zeilen[:6]] + zeilen[6:]


def extra(bild, f, leer):
    x = round(pfad(f, PWEG)[0])
    if 100 < f < 150:                               # Kufenspur
        bild.rechteck(22, 13, x - 20, 1, SPUR)
    if WACKELT <= f < SCHUBS + 4:
        bild.figur(x, 2, wackelig(JUBEL[(f // 5) % 2], f), PF)
    elif f >= DREHT:                                # Pirouetten: dreht sich schnell hin und her
        bild.figur(x, 2 - (1 if (f // 3) % 4 == 0 else 0), PING if (f // 6) % 4 else JUBEL[0], PF, spiegeln=(f // 3) % 2 == 1)
    else:
        bild.figur(x, 2, PING, PF)
    rx = round(pfad(f, RWEG)[0])
    laeuft = pfad(f + 1, RWEG)[0] != pfad(f, RWEG)[0]
    zurueck = 100 <= f < 120
    if laeuft:
        bild.figur(rx, 7, RGEHT[(f // 6) % 2], RF, spiegeln=zurueck)
    else:
        bild.figur(rx, 5, ROBBE, RF, spiegeln=False)


bilder = szene("kammer", [],
    [eff("frage", 30, 20, 24, 0), eff("ausruf", SCHUBS, 10, 24, 0), eff("stern", DREHT + 4, 20, 50, 1),
     eff("stern", DREHT + 30, 20, 44, 0), eff("herz", DREHT + 50, 30, 10, 2)],
    ende=240, hinten=hinten, extra=extra)

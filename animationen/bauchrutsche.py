"""Die Robbe rutscht auf dem Bauch die Eisscholle hinunter ins Wasser, und ein Pinguin macht es ihr nach. Der zweite bleibt oben kleben, bis der erste zurückwatschelt und ihn anschubst."""
from szene import eff, gestalt, szene
from _pfad import pfad

NAME = "bauchrutsche"
TITEL = "Die Bauchrutsche"
MODELL = "Opus 5.5"

HIMMEL, EIS, EIS_S, WASSER, WELLE, GISCHT = (110, 160, 220), (225, 240, 255), (150, 190, 230), (0, 40, 120), (60, 110, 190), (255, 255, 255)
PLATEAU, HANG_E, WASSER_X = 16, 34, 46               # Eisscholle: oben flach, Hang, unten flach, dann Wasser
ROBBE, RF = gestalt("robbe", "liegt")
ROBBE_KOPF, _ = gestalt("robbe", "vorn")
PING, PF = gestalt("pinguin", "steht")
GEHT = [gestalt("pinguin", "geht", k)[0] for k in range(2)]
JUBEL = [gestalt("pinguin", "jubelt", k)[0] for k in range(2)]
BAUCH, _ = gestalt("pinguin", "rutscht")
GRUEN = dict(PF, m=(0, 190, 60))                    # der zweite Pinguin trägt eine grüne Mütze
# Robbe (Bild, x linke Kante), Pinguin 1 und der hängende Pinguin 2
RWEG = [(0, 0, 0), (20, 0, 0), (50, 44, 0)]
P1 = [(60, 2, 0), (90, 26, 0)]                      # rutscht hinab bis auf die untere Fläche
P1_ZURUECK = [(110, 30, 0), (146, 0, 0)]            # watschelt zurück hinauf (linke Kante, aufrecht)
P2_START, SCHUBS = 96, 152


def boden_y(x):
    """Oberkante des Eises an Spalte x."""
    if x < PLATEAU:
        return 6
    if x < HANG_E:
        return 6 + (x - PLATEAU) * 6 // (HANG_E - PLATEAU)
    return 12


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        for x in range(WASSER_X):
            y = boden_y(x)
            b.rechteck(x, y, 1, 16 - y, EIS_S)
            b.setze(x, y, EIS)
        b.rechteck(WASSER_X, 12, 64 - WASSER_X, 4, WASSER)
    for x in range(WASSER_X + 3, 64, 7):
        bild.rechteck(x + (f // 14) % 2, 13 + (x // 7) % 2, 2, 1, WELLE)


def bauchlage(bild, zeilen, farben, x0):
    """Liegende Figur, die sich spaltenweise an das Eis schmiegt (x0 = linke Kante)."""
    hoehe = len(zeilen)
    for c in range(len(zeilen[0])):
        x = x0 + c
        bild.figur(x, boden_y(min(WASSER_X - 1, max(0, x))) - hoehe, [z[c] for z in zeilen], farben)


def platsch(bild, f, t, x):
    u = f - t
    if 0 <= u < 14:
        for dx, h in ((-3, 3), (0, 5), (3, 3)):
            bild.setze(x + dx, 11 - max(0, h - abs(u - 5) * h // 6), GISCHT)


def extra(bild, f, leer):
    # Robbe: rutscht hinab und taucht dann mit dem Kopf aus dem Wasser
    if f < 50:
        bauchlage(bild, ROBBE, RF, round(pfad(f, RWEG)[0]))
    else:
        bild.figur(52, 12 - min(4, (f - 54) // 3) if f >= 54 else 12, ROBBE_KOPF[:4], RF)
        bild.rechteck(50, 12, 12, 1, WASSER)
    platsch(bild, f, 50, 52)
    # Pinguin 2 (grüne Mütze): liegt oben und zappelt, bis er angeschubst wird
    if f >= P2_START:
        if f < SCHUBS:
            x2 = 4 + ((f // 4) % 2 if f >= 110 else 0)
        else:
            p = min(1, (f - SCHUBS) / 26)
            x2 = 4 + (WASSER_X - 4 - 2) * p * p
        if f < SCHUBS + 26:
            bauchlage(bild, BAUCH, GRUEN, round(x2))
        else:                                       # im Wasser: nur der Kopf schaut heraus
            bild.figur(WASSER_X + 1, 12 - min(4, (f - SCHUBS - 26) // 3), PING[:4], GRUEN)
            bild.rechteck(WASSER_X, 12, 10, 1, WASSER)
        platsch(bild, f, SCHUBS + 26, WASSER_X + 3)
    elif f >= P2_START - 14:                        # watschelt oben herein und legt sich hin
        x = round(-8 + 12 * (f - P2_START + 14) / 14)
        bild.figur(x, boden_y(0) - 10, GEHT[(f // 4) % 2], GRUEN)
    # Pinguin 1 (rote Mütze)
    if f < 30:
        pass                                        # kommt erst, wenn die Robbe weg ist
    elif f < 44:
        bild.figur(round(-8 + 10 * (f - 30) / 14), boden_y(0) - 10, GEHT[(f // 4) % 2], PF)
    elif f < 60:
        bild.figur(2, boden_y(0) - 10, PING, PF)
    elif f < 90:
        bauchlage(bild, BAUCH, PF, round(pfad(f, P1)[0]))
    elif f < 110:
        bild.figur(30, boden_y(34) - 10, PING, PF, spiegeln=True)
    elif f < 146:
        x = round(pfad(f, P1_ZURUECK)[0])
        bild.figur(x, boden_y(x + 4) - 10 - (f // 4) % 2, GEHT[(f // 4) % 2], PF, spiegeln=True)
    elif f < SCHUBS + 4:
        bild.figur(1 if f >= SCHUBS else 0, boden_y(0) - 10, PING, PF)
    else:
        bild.figur(0, boden_y(0) - 10, JUBEL[(f // 5) % 2], PF)


bilder = szene("kammer", [],
    [eff("frage", 116, 20, 10, 0), eff("ausruf", SCHUBS - 2, 10, 3, 0), eff("herz", SCHUBS + 40, 30, 54, 0)],
    ende=240, hinten=hinten, extra=extra)

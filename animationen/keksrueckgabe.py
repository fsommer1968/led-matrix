"""Die Maus schleicht zum Keksteller und nimmt einen Keks, da blinzelt die Katze, und schnell legt die Maus ihn zurück und tut ganz unschuldig. Kaum schläft die Katze wieder, trägt die Maus gleich zwei Kekse davon."""
from szene import eff, gestalt, schnarchen, szene
from _pfad import pfad

NAME = "keksrueckgabe"
TITEL = "Die Keksrückgabe"
MODELL = "Opus 5.5"

WAND, LEISTE, BODEN, LOCH = (45, 20, 55), (80, 40, 90), (33, 11, 0), (0, 0, 0)
TELLER, KEKS, KRUEMEL = (220, 220, 235), (230, 150, 40), (150, 90, 20)
MAUS, MF = gestalt("maeuschen", "steht")
GEHT = [gestalt("maeuschen", "geht", k)[0] for k in range(2)]
KATZE, KF = gestalt("katze", "lauert")
SCHLAEFT = [z.replace("a", "c") for z in KATZE]     # Augen zu
TX = 26                                             # Teller von TX bis TX+11
KATZE_X = 46
# Maus (Bild, x linke Kante)
WEG = [(0, -8, 0), (10, -8, 0), (40, 18, 0), (100, 18, 0), (140, -8, 0), (240, -8, 0)]
NIMMT, BLINZELT, LEGT_ZURUECK, AUGEN_ZU, ZWEI = 46, 56, 66, 84, 98


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, WAND)
        b.rechteck(0, 11, 64, 2, LEISTE)
        b.rechteck(0, 13, 64, 3, BODEN)
        b.rechteck(1, 8, 4, 5, LOCH)                # Mauseloch
        b.rechteck(2, 7, 2, 1, LOCH)
        b.rechteck(TX, 12, 12, 1, TELLER)
        b.rechteck(TX + 1, 13, 10, 1, (150, 150, 170))


def kekse(bild, n):
    for i in range(n):
        bild.rechteck(TX + 1 + 4 * i, 10, 3, 2, KEKS)
        bild.setze(TX + 2 + 4 * i, 10, KRUEMEL)


def extra(bild, f, leer):
    # was auf dem Teller liegt
    if f < NIMMT or LEGT_ZURUECK <= f < ZWEI:
        kekse(bild, 3)
    elif f < LEGT_ZURUECK:
        kekse(bild, 2)
    else:
        kekse(bild, 1)
    # die Katze schläft rechts, nur kurz blinzelt sie
    wach = BLINZELT <= f < AUGEN_ZU
    bild.figur(KATZE_X, 8, KATZE if wach and (f // 4) % 4 else SCHLAEFT, KF, spiegeln=True)
    if not wach:
        schnarchen(bild, f, KATZE_X + 1, 2)
    # die Maus
    x = round(pfad(f, WEG)[0])
    laeuft = pfad(f + 1, WEG)[0] != pfad(f, WEG)[0]
    links = 100 <= f < 140
    zeilen = GEHT[(f // 3) % 2] if laeuft else MAUS
    bild.figur(x, 7, zeilen, MF, spiegeln=links)
    mx = x - 3 if links else x + 7                  # vor dem Maul
    if NIMMT <= f < LEGT_ZURUECK:
        bild.rechteck(mx, 10, 3, 2, KEKS)
    elif ZWEI <= f < 140:
        bild.rechteck(mx, 10, 3, 2, KEKS)
        bild.rechteck(mx, 8, 3, 2, KEKS)
    if f < 8 or f >= 148:                           # Augen im dunklen Mauseloch
        if (f // 20) % 5:
            bild.setze(2, 10, (255, 255, 255))
            bild.setze(4, 10, (255, 255, 255))


bilder = szene("kammer", [],
    [eff("ausruf", BLINZELT + 2, 12, 22, 2), eff("note", LEGT_ZURUECK + 2, 18, 22, 2),
     eff("herz", 160, 30, 4, 2)],
    ende=240, hinten=hinten, extra=extra)

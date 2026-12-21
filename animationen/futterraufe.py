"""Opa füllt Heu in die Futterraufe am Waldrand, und kaum ist er fort, kommen Reh, Hase und Eichhörnchen zum Fressen. Als Opa noch einmal zurückschaut, erstarren alle, und erst als er geht, fressen sie weiter."""
from szene import eff, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "futterraufe"
TITEL = "An der Futterraufe"
MODELL = "Opus 5.5"

HOLZ, DACH, HEU, HEU_D = (90, 40, 10), (240, 245, 255), (230, 190, 60), (160, 120, 30)
OPA, OF = gestalt("opa", "steht")
OGEHT = [gestalt("opa", "geht", k)[0] for k in range(2)]
REH, RF = gestalt("reh", "steht")
RFRISST, _ = gestalt("reh", "frisst")
HASE, HF = gestalt("hase", "steht")
HFRISST = [gestalt("hase", "frisst", k)[0] for k in range(2)]
HSATZ = [gestalt("hase", "satz", k)[0] for k in range(2)]
EICH, EF = gestalt("eichhoernchen", "steht")
EGEHT = [gestalt("eichhoernchen", "geht", k)[0] for k in range(2)]
RX = 24                                             # Raufe von RX bis RX+11
OWEG = [(0, -4, 0), (24, 20, 0), (54, 20, 0), (78, -6, 0), (130, -6, 0), (138, 1, 0), (160, 1, 0), (172, -6, 0), (240, -6, 0)]
FUELLT, SCHAUT, WEG = 30, 138, 172
REH_WEG = [(0, 70, 0), (84, 70, 0), (104, 37, 0), (240, 37, 0)]
HASE_WEG = [(0, 72, 0), (96, 72, 0), (116, 50, 0), (240, 50, 0)]
EICH_WEG = [(0, -14, 0), (106, -14, 0), (126, 11, 0), (240, 11, 0)]


def raufe(b, voll):
    b.rechteck(RX, 4, 1, 9, HOLZ)
    b.rechteck(RX + 11, 4, 1, 9, HOLZ)
    for i in range(3):
        b.rechteck(RX - 1 + 2 * i, 3 - i, 14 - 4 * i, 1, DACH)
    for x in range(RX + 1, RX + 11, 2):             # Gitter
        b.rechteck(x, 5, 1, 4, HOLZ)
    b.rechteck(RX + 1, 9, 10, 1, HOLZ)
    if voll:
        for x in range(RX + 2, RX + 11, 2):
            b.rechteck(x, 5, 1, 4, HEU)
            b.setze(x, 4, HEU_D)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
        raufe(b, False)
    raufe(bild, f >= FUELLT + 14)


def bewegt(f, weg):
    return pfad(f + 1, weg)[0] != pfad(f, weg)[0]


def extra(bild, f, leer):
    starr = SCHAUT <= f < WEG                       # Opa schaut zurück: alle erstarren
    # Reh
    rx = round(pfad(f, REH_WEG)[0])
    if bewegt(f, REH_WEG):
        bild.figur(rx, 4, REH, RF, spiegeln=True)
    elif f >= 104:
        if starr:
            bild.figur(rx, 4, REH, RF, spiegeln=True)
        else:
            bild.figur(rx - 1, 8, RFRISST, RF, spiegeln=True)
    # Hase
    hx = round(pfad(f, HASE_WEG)[0])
    if bewegt(f, HASE_WEG):
        bild.figur(hx, 7 - (1 if f % 8 < 4 else 0), HSATZ[(f // 4) % 2], HF, spiegeln=True)
    elif f >= 116:
        bild.figur(hx, 5, HASE if starr else HFRISST[(f // 6) % 2], HF, spiegeln=True)
    # Eichhörnchen
    ex = round(pfad(f, EICH_WEG)[0])
    if bewegt(f, EICH_WEG):
        bild.figur(ex, 7, EGEHT[(f // 4) % 2], EF)
    elif f >= 126:
        bild.figur(ex, 5 + (0 if starr else (f // 5) % 2), EICH, EF)
    # Opa: bringt das Heu, geht, schaut noch einmal herein, geht
    ox = round(pfad(f, OWEG)[0])
    gehen = bewegt(f, OWEG)
    links = 54 <= f < SCHAUT or f >= 160
    bild.figur(ox, 3 - (1 if gehen and (f // 6) % 2 else 0), OGEHT[(f // 6) % 2] if gehen else OPA, OF, spiegeln=links)
    if f < FUELLT + 6:                              # das Heubündel unter dem Arm
        bild.rechteck(ox + 3, 7, 3, 3, HEU)
    elif f < FUELLT + 14:                           # wird hineingestopft
        bild.rechteck(RX + 2, 4, 4, 2, HEU)


bilder = szene("kammer", [],
    [eff("ausruf", SCHAUT + 2, 14, 40, 0), eff("frage", SCHAUT + 4, 16, 4, 0), eff("herz", WEG + 16, 36, 46, 0)],
    ende=240, hinten=hinten, extra=extra)

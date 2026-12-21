"""Beim Versteckspiel duckt sich der Pinguin hinter einen kleinen Eisberg, während die Robbe mit dem Rücken zu ihm zählt. Doch der Eisberg treibt langsam davon, bis der Pinguin ohne Deckung dasteht und die Robbe ihn sofort findet."""
from szene import eff, gestalt, szene
from _pfad import pfad

NAME = "eisberg_versteck"
TITEL = "Das treibende Versteck"
MODELL = "Opus 5.5"

HIMMEL, SCHNEE, KANTE = (60, 110, 190), (200, 215, 240), (240, 245, 255)
WASSER, WELLE = (0, 30, 100), (40, 90, 170)
EIS, EIS_S = (190, 235, 255), (90, 160, 220)
UFER = 30                                           # ab hier liegt vorn Wasser
PING, PF = gestalt("pinguin", "steht")
JUBEL = [gestalt("pinguin", "jubelt", k)[0] for k in range(2)]
ROBBE, RF = gestalt("robbe", "steht")
RGEHT = [gestalt("robbe", "geht", k)[0] for k in range(2)]
# Wege (Bild, x linke Kante, 0)
PWEG = [(0, 22, 0), (24, 22, 0), (70, 41, 0), (240, 41, 0)]
EWEG = [(0, 38, 0), (110, 38, 0), (200, 66, 0), (240, 66, 0)]
RWEG = [(0, 2, 0), (172, 2, 0), (212, 22, 0), (240, 22, 0)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 12, HIMMEL)
        b.rechteck(0, 12, 64, 4, SCHNEE)
        b.rechteck(0, 12, 64, 1, KANTE)
        b.rechteck(UFER, 13, 34, 3, WASSER)
        for x in range(UFER + 2, 64, 7):           # kleine Wellen
            b.rechteck(x + (f // 20) % 3, 14, 2, 1, WELLE)


def eisberg(bild, x):
    for y, (a, w) in enumerate(((3, 4), (2, 6), (1, 8), (1, 9), (0, 10), (0, 11), (0, 11), (0, 12), (0, 12), (0, 12))):
        bild.rechteck(x + a, 3 + y, w, 1, EIS)
        bild.setze(x + a + w - 1, 3 + y, EIS_S)    # Schattenkante rechts
    bild.rechteck(x, 13, 12, 1, EIS_S)               # unter Wasser
    bild.rechteck(x + 1, 14, 10, 1, (30, 70, 140))


def extra(bild, f, leer):
    # Robbe: zählt mit dem Rücken zum Spiel, dreht sich um und robbt hin
    rx, _ = pfad(f, RWEG)
    if 172 <= f < 212:
        bild.figur(round(rx), 8, RGEHT[(f // 6) % 2], RF)
    else:
        zaehlt = 20 <= f < 160
        bild.figur(round(rx), 6, ROBBE, RF, spiegeln=zaehlt)
    # Pinguin
    px, _ = pfad(f, PWEG)
    if f >= 214:
        bild.figur(round(px), 3, JUBEL[(f // 6) % 2], PF, spiegeln=True)
    elif 24 <= f < 70:
        bild.figur(round(px), 3 - (f // 5) % 2, PING, PF)
    else:
        bild.figur(round(px), 3, PING, PF, spiegeln=f >= 150)
    eisberg(bild, round(pfad(f, EWEG)[0]))


bilder = szene("kammer", [],
    [eff("note", 30, 30, 6, 0), eff("note", 80, 30, 8, 0), eff("note", 130, 26, 6, 0),
     eff("frage", 146, 20, 45, 0), eff("ausruf", 162, 16, 12, 0), eff("herz", 216, 22, 34, 0)],
    ende=240, hinten=hinten, extra=extra)

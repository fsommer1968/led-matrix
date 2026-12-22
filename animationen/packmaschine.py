"""Durch die große Packmaschine laufen Ball, Eisenbahn und Teddy und kommen als bunte Päckchen mit Schleife wieder heraus. Da schläft der Kater auf dem Band ein, und am anderen Ende kommt ein Päckchen mit Ohren und wedelndem Schwanz heraus."""
import math

from szene import eff, szene
from _buehne import scheibe
from _figurinen import paket, schlaf, zittern
from _form import mal, strich
from _stell import zu

NAME = "packmaschine"
TITEL = "Die Packmaschine"
MODELL = "Opus 5.6"

WAND = (52, 30, 84)
BLECH, BLECH_H, BLECH_D = (40, 150, 165), (110, 215, 220), (20, 90, 110)
GOLD = (255, 210, 70)
LOK = ["rrrr..yy.", "rwwr..bb.", "rwwr..bb.", "rrrrbbbbb", "rrrrbbbbb", "yyyyyyyyy", ".ww...ww."]
LC = {"r": (240, 60, 60), "b": (70, 140, 250), "y": GOLD, "w": (215, 225, 245)}
TEDDY = [".b...b.", ".bbbbb.", ".bkbkb.", ".bbobb.", "bbbbbbb", "b.ooo.b", "..ooo..", ".bb.bb."]
TC = {"b": (205, 125, 60), "o": (250, 205, 150), "k": (20, 10, 20)}
KATER = [".........o..o", "..oooooo.oooo", ".oodoodooeoeo", "ooodoodoooooo", "tttooooowwwoo"]
KOPF = ["o...o", "ooooo", "okoko", "owpwo", ".www."]
KC = {"o": (255, 145, 40), "d": (205, 90, 20), "e": (120, 50, 20), "w": (255, 240, 220), "t": (205, 90, 20), "k": (20, 40, 30), "p": (255, 120, 140)}
PACK = ((8, 7, (240, 60, 85), GOLD), (9, 6, (70, 130, 250), (255, 255, 255)), (7, 8, (60, 195, 95), (240, 60, 70)))
MX = 31                                                 # Mitte der Maschine
START, TEMPO = (0, 36, 72, 112), 0.95
KDRIN, KRAUS, HAELT, ENDE = 152, 186, 208, 252


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 13, 64, 1, (130, 136, 165))       # das Band
        b.rechteck(0, 14, 64, 1, (52, 54, 80))
        b.rechteck(0, 15, 64, 1, (90, 60, 50))
        maschine(b, f, False)
    lauf = min(f, HAELT)
    for x in range(-8, 64, 8):
        bild.rechteck(x + round(lauf * TEMPO) % 8, 13, 2, 1, (70, 74, 104))


def maschine(b, f, arbeitet, dx=0):
    for x in (MX - 10, MX + 9):                         # die beiden Öffnungen
        b.rechteck(x + dx, 4, 2, 9, BLECH_D)
    b.rechteck(MX - 8 + dx, 2, 17, 11, BLECH)
    b.rechteck(MX - 8 + dx, 2, 17, 1, BLECH_H)
    b.rechteck(MX - 8 + dx, 12, 17, 1, BLECH_D)
    # ein Päckchen als Zeichen vorn drauf
    b.rechteck(MX - 3 + dx, 6, 7, 5, (235, 60, 80))
    b.rechteck(MX + dx, 6, 1, 5, GOLD)
    b.rechteck(MX - 3 + dx, 8, 7, 1, GOLD)
    b.rechteck(MX - 2 + dx, 5, 2, 1, GOLD)
    b.rechteck(MX + 1 + dx, 5, 2, 1, GOLD)
    for k in range(3):                                  # Lämpchen
        an = arbeitet and (f // 4 + k) % 3 == 0
        b.rechteck(MX - 6 + 5 * k + dx, 1, 2, 1, ((255, 90, 90), (255, 225, 90), (110, 255, 120))[k] if an else (70, 60, 100))


def extra(bild, f, leer):
    arbeitet = False
    for n, t in enumerate(START):                       # links hinein
        x = -7 + TEMPO * (f - t)
        if f >= t and x < MX:
            if n == 0:
                scheibe(bild, x, 10, 2.4, (240, 60, 70))
                bild.rechteck(round(x) - 2, 10, 5, 1, (255, 255, 255))
                bild.setze(round(x) - 1, 8, (255, 190, 190))
            elif n == 1:
                mal(bild, x, 12, LOK, LC)
            elif n == 2:
                mal(bild, x, 12, TEDDY, TC)
            else:
                mal(bild, x, 12, KATER, KC)
                if x < MX - 14:
                    schlaf(bild, f, round(x) + 5, 6)
        if MX - 8 < x < MX + 8 and n < 3:
            arbeitet = True
        if n < 3 and MX <= x < 74:                      # rechts als Päckchen heraus
            paket(bild, x, 12, *PACK[n])
    if KDRIN <= f < KRAUS:
        arbeitet = True
    if f >= KRAUS:                                      # und dieses hat Ohren und einen Schwanz
        x = MX + 21 * min(1, (f - KRAUS) / (HAELT - KRAUS))
        wedelt = 2 * math.sin(f * (0.5 if f > HAELT else 0.2))
        strich(bild, [(x - 5, 11), (x - 7, 9), (x - 7 + wedelt * 0.6, 6)], KC["o"])
        paket(bild, x, 12, 9, 7, (245, 105, 190), GOLD)
        k = list(KOPF)
        if f < HAELT + 4 or zu(f, 40, 24):
            k[2] = "oeoeo"
        mal(bild, x + 6, 11 - (1 if f > HAELT + 24 and (f // 8) % 2 else 0), k, KC)
    ruck = zittern(f) if arbeitet else 0
    if KDRIN + 8 <= f < KRAUS:                          # der Brocken macht ihr zu schaffen
        ruck = (f % 3) - 1
    maschine(bild, f, arbeitet, ruck)


bilder = szene("kammer", [], [eff("rauch", KDRIN + 2, 34, 24, 0), eff("rauch", KDRIN + 6, 30, 39, 0), eff("ausruf", HAELT + 4, 16, 62, 2), eff("herz", HAELT + 24, 22, 50, 2)], ende=ENDE, hinten=hinten, extra=extra)

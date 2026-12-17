"""Der Fuchs jagt den Hasen durch den Winterwald, springt ihm über eine Schneewehe nach und steckt plötzlich kopfüber im Schnee fest. Ausgerechnet der Hase kommt zurück und zieht ihn am Schwanz heraus, und beide purzeln rückwärts in den Schnee."""
import math

from szene import eff, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "hase_hilft"
TITEL = "Ausgerechnet der Hase"
MODELL = "Opus 5.5"

SCHNEE, KANTE, WALD = (200, 215, 240), (240, 245, 255), (0, 38, 16)
WX = 46                                             # Mitte der Schneewehe
TAUCHT, ZURUECK, ZIEHT, PLOPP, LIEGEN, SITZEN = 70, 96, 116, 150, 166, 204
FUCHS = gestalt("fuchs")[1]
HASE = gestalt("hase")[1]
# Hase: (Bild, linke Kante, Fußzeile)
HASENWEG = [(0, -12, 13), (56, 30, 13), (66, 53, 13), (ZURUECK, 53, 13), (106, 18, 13), (108, 18, 13)]


def drehen(zeilen):
    """Um 90° gegen den Uhrzeigersinn: was oben war, zeigt nach links."""
    breit = max(map(len, zeilen))
    zeilen = [z.ljust(breit, ".") for z in zeilen]
    return ["".join(z[breit - 1 - i] for z in zeilen) for i in range(breit)]


def wehe(b):
    for x in range(WX - 7, WX + 8):
        h = max(0, 4 - abs(x - WX) // 2)
        if h:
            b.rechteck(x, 13 - h, 1, h + 3, SCHNEE)
            b.setze(x, 13 - h, KANTE)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        for wx in (2, 9, 20, 31, 58):                  # ferner Waldrand
            for k in range(3):
                b.rechteck(wx - k, 10 + k, 2 * k + 1, 1, WALD)
    wehe(leer)


def puff(bild, f, t, x, y):
    u = f - t
    if 0 <= u < 12:
        for k in range(6):
            r = 1 + u // 2
            bild.setze(round(x + r * math.cos(k + 0.3)), round(y - r * abs(math.sin(k + 0.3))), KANTE)


def fuchs(bild, f):
    if f < 60:                                          # rennt hinterher
        x = round(pfad(f, [(0, -34, 0), (60, 20, 0)])[0])
        bild.figur(x, 7, gestalt("fuchs", "geht", (f // 3) % 2)[0], FUCHS)
    elif f < 64:
        bild.figur(20, 5, gestalt("fuchs", "absprung")[0], FUCHS)
    elif f < TAUCHT:
        p = (f - 64) / (TAUCHT - 64)
        bild.figur(round(22 + 12 * p), round(3 + 3 * p), gestalt("fuchs", "flug")[0], FUCHS)
    elif f < PLOPP:                                     # steckt fest, wird Stück für Stück herausgezogen
        x = 36 - min(2, max(0, (f - ZIEHT) // 12))
        if f < ZURUECK and (f // 3) % 2:                # strampelt
            x += 1
        bild.figur(x, 7, gestalt("fuchs", "sturz")[0], FUCHS)
    elif f < PLOPP + 8:                                 # fliegt rückwärts heraus
        p = (f - PLOPP) / 8
        bild.figur(round(34 - 4 * p), round(7 - 8 * p), gestalt("fuchs", "sturz")[0], FUCHS)
    elif f < LIEGEN:                                    # dreht sich in der Luft und plumpst auf den Rücken
        p = (f - PLOPP - 8) / (LIEGEN - PLOPP - 8)
        bild.figur(round(28 - 14 * p), round(-1 + 8 * p - 4 * math.sin(math.pi * p)), gestalt("fuchs")[0][::-1], FUCHS)
    elif f < SITZEN:                                    # liegt auf dem Rücken und strampelt vor Lachen
        bild.figur(14, 7, gestalt("fuchs", "geht", (f // 5) % 2)[0][::-1], FUCHS)
    else:
        bild.figur(20, 6, gestalt("fuchs", "sitzt")[0], FUCHS, spiegeln=True)


def hase(bild, f):
    if f < 108:
        x, y = pfad(f, HASENWEG)
        if 56 <= f < 66:                                # Satz über die Wehe
            y -= 7 * math.sin(math.pi * (f - 56) / 10)
        elif ZURUECK <= f < 108:                        # zurück über den Fuchs
            y -= 9 * math.sin(math.pi * min(1, (f - ZURUECK) / 10))
        elif f < 56:
            y -= 2 * abs(math.sin(math.pi * f / 8))
        if f < 66 or f >= ZURUECK:
            bild.figur(round(x), round(y) - 4, gestalt("hase", "satz", (f // 4) % 2)[0], HASE, spiegeln=f >= ZURUECK)
        elif f < 80:
            bild.figur(55, 6, gestalt("hase")[0], HASE, spiegeln=True)
        else:
            bild.figur(56, 4, gestalt("hase", "maennchen")[0], HASE, spiegeln=True)
    elif f < PLOPP:                                     # packt den Schwanz und zieht
        x = min(30, 22 + (f - 108)) if f < ZIEHT else 30 - min(2, (f - ZIEHT) // 12) - ((f - ZIEHT) % 12 < 6)
        bild.figur(x, 4, gestalt("hase", "maennchen")[0], HASE)
    elif f < LIEGEN - 2:                                # kugelt rückwärts davon
        p = (f - PLOPP) / (LIEGEN - 2 - PLOPP)
        zeilen = gestalt("hase")[0]
        for _ in range(1 + (f - PLOPP) // 3 % 4):
            zeilen = drehen(zeilen)
        bild.figur(round(24 - 22 * min(1, p * 1.6)), 14 - len(zeilen), zeilen, HASE)
    elif f < SITZEN:                                    # liegt auf dem Rücken
        zeilen = drehen(gestalt("hase", "maennchen")[0])
        bild.figur(2, 14 - len(zeilen) - ((f // 5) % 2), zeilen, HASE)
    else:
        bild.figur(6, 4, gestalt("hase", "maennchen")[0], HASE)


def extra(bild, f, leer):
    fuchs(bild, f)
    wehe(bild)
    hase(bild, f)
    puff(bild, f, TAUCHT, WX, 9)
    puff(bild, f, PLOPP, WX - 4, 9)


bilder = szene("kammer", [],
    [eff("ausruf", TAUCHT + 4, 12, 58, 0), eff("frage", 84, 12, 59, 0), eff("ausruf", PLOPP - 2, 8, 30, 0),
     eff("herz", LIEGEN + 8, 30, 12, 2), eff("herz", SITZEN + 10, 30, 16, 1)],
    ende=240, extra=extra, hinten=hinten)

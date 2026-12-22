"""Der Hase steckt bis zum Hals im tiefen Schnee, da packt er sich selbst an den langen Ohren und zieht, Stück für Stück kommt er heraus, zieht immer weiter und schwebt auf einmal hoch über dem Boden. Die Maus schaut mit offenem Mund zu, packt sich am eigenen Schwanz, und nun schweben beide."""
import math

from szene import szene
from _beiwerk import ausruf, frage, tropfen
from _buehne import weich
from _form import mal
from _gestalten import MF, maus
from _manege import herzen
from _raffen import gerafft
from _stell import zu

NAME = "ohrenzieher"
TITEL = "An den eigenen Ohren herausgezogen"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, KANTE, TIEF = (44, 96, 204), (226, 234, 252), (255, 255, 255), (176, 194, 236)
BODEN = 13                                              # erste Zeile Schnee
HASE = [".ww...ww.", ".wp...pw.", ".wp...pw.", "..wwwww..", "..kwwwk..", "..wwpww..", "..wwwww..", "..wwwww..", "..ww.ww.."]
HF = {"w": (250, 250, 255), "p": (255, 150, 180), "k": (20, 15, 40), "a": (214, 220, 250)}
MAUSHOCH = [".aa...", ".bbbb.", ".bbkba", ".bbbb.", "..b.b."]
HX, MX = 24, 46
PACKT, ZIEHT, RAUS, HOCH, SCHAUT, MPACKT, MHOCH, ENDE = 36, 48, 110, 136, 146, 160, 188, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, BODEN, HIMMEL)
        b.rechteck(52, 1, 8, 2, (170, 206, 250))
        b.rechteck(5, 3, 7, 1, (170, 206, 250))
        schnee(b, False)


def schnee(b, loch):
    b.rechteck(0, BODEN, 64, 1, KANTE)
    b.rechteck(0, BODEN + 1, 64, 1, SCHNEE)
    b.rechteck(0, BODEN + 2, 64, 1, TIEF)
    if loch:                                            # das Loch, aus dem er kam
        b.rechteck(HX - 4, BODEN, 9, 1, TIEF)


def extra(bild, f, leer):
    # der Hase: Höhe der Füße
    ruck = (f - ZIEHT) % 12 < 5 if ZIEHT <= f < RAUS else False
    stufe = min(5, max(0, (f - ZIEHT) // 12 + 1)) if f >= ZIEHT else 0
    fuss = 15 - stufe * 0.5
    if f >= RAUS:
        fuss = 12.4 - 4 * weich(f, RAUS, HOCH)
    y = fuss
    x = HX
    if f >= HOCH:                                       # er schwebt
        y = 8.6 + 0.9 * math.sin(f * 0.13)
    if f >= MHOCH + 8:
        x += 3 * weich(f, MHOCH + 8, MHOCH + 30)
    hat = f >= PACKT
    z = list(HASE)
    if ZIEHT <= f < RAUS and ruck:
        z[4] = "..wwwww.."                              # er kneift die Augen zu
    elif zu(f, 50, 12) or f > MHOCH + 10 and (f // 9) % 2:
        z[4] = "..wwwww.."
    if f > RAUS and (f // 6) % 2:                       # er strampelt
        z[-1] = ".ww...ww."
    unten = round(y)
    mal(bild, x + 0.5, unten, z, HF)
    kopf = unten - 8
    if hat:                                             # die Arme greifen nach oben an die Ohren
        z0 = 0 if not ruck else -1
        for s in (-1, 1):
            for k in range(7):
                bild.setze(round(x) + s * 4, kopf + 1 + k + z0, HF["a"])
            bild.rechteck(round(x) + (s * 3 if s > 0 else -4), kopf + z0, 2, 1, HF["a"])
    # die Maus
    if f < MPACKT:
        schreck = f > RAUS - 10
        mx = MX + 22 * (1 - weich(f, 6, 26))
        maus(bild, mx, BODEN - 1 - (1 if f < 26 and (f // 4) % 2 else 0), f, links=True)
        if schreck:                                     # mit offenem Mund
            bild.setze(round(mx) - 3, BODEN - 2, (150, 30, 70))
    else:
        p = weich(f, MPACKT + 8, MHOCH)
        my = BODEN - 1 - 4 * p + (0.9 * math.sin(f * 0.13 + 2) if f > MHOCH else 0)
        mx = MX - 4 * weich(f, MHOCH + 8, MHOCH + 30)
        z = list(MAUSHOCH)
        if (f // 9) % 2 and f > MHOCH or MPACKT + 8 < f < MHOCH and (f // 6) % 2:
            z[2] = ".bbbba"
        if p and (f // 6) % 2:
            z[-1] = ".b..b."
        yy = round(my)
        mal(bild, mx, yy, z, MF, True)
        # der Schwanz geht steil nach oben, die Pfote hält ihn fest
        for k in range(5):
            bild.setze(round(mx) + 4, yy - k - 1, MF["a"])
        bild.setze(round(mx) + 3, yy - 2, MF["b"])
        bild.rechteck(round(mx) + 3, yy - 4, 1, 2, MF["b"])
        bild.setze(round(mx) + 5, yy - 5, MF["a"])
    schnee(bild, f >= RAUS)
    for t0 in range(ZIEHT, RAUS, 12):                   # bei jedem Ruck stiebt der Schnee
        if t0 <= f < t0 + 7:
            for k in (-1, 1):
                bild.setze(HX + k * (6 + (f - t0) // 2), BODEN - 1 - (f - t0) // 2, KANTE)
                bild.setze(HX + k * (5 + (f - t0) // 3), BODEN - 1, KANTE)
    if ZIEHT <= f < RAUS:
        tropfen(bild, f, HX + 7, 3)
    if 12 <= f < PACKT:
        frage(bild, HX - 9, 2)
    if HOCH - 6 <= f < SCHAUT + 8:
        ausruf(bild, MX - 8, 1)
    if f > MHOCH + 14:
        herzen(bild, f, MHOCH + 14, ((35, 5), (55, 6)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

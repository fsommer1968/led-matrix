"""Die Prinzessin findet im Schnee einen Frosch im Eisblock und gibt ihm einen Kuss, und das Eis schmilzt. Der Frosch küsst sie dankbar zurück, und mit einem Puff ist sie selbst ein Frosch mit Krone, und beide hüpfen vergnügt davon."""
import math

from szene import eff, szene
from _buehne import draussen, scheibe, weich
from _form import mal
from _stell import platzer, zu

NAME = "froschkuss"
TITEL = "Der Froschkuss"
MODELL = "Opus 5.6"

HIMMEL = (24, 34, 110)
EIS, EIS_H, EIS_D = (110, 175, 245), (225, 245, 255), (70, 125, 215)
# Prinzessin, Blick nach rechts
PRINZ = ["..y.y.y..", "..yyyyy..", ".ohhhhh..", ".oohhhh..", ".oohhkh..", ".oohhhh..", ".oo.hh...", "..pppppp.", "..ppppphh", "..pppp...", ".pppppp..", ".pPpPpp..", "ppppppppp"]
C = {"y": (255, 215, 50), "o": (255, 170, 30), "h": (240, 195, 165), "k": (20, 30, 90), "z": (180, 120, 90), "p": (255, 80, 160), "P": (255, 170, 215), "r": (240, 50, 80)}
# Frosch, Blick nach links
FROSCH = [".gg..gg..", "gwkggwkg.", "ggggggggg", "grrrrrggg", ".ggbbbggg", ".gbbbbgg.", "gg.g.g.gg"]
FC = {"g": (60, 200, 80), "w": (255, 255, 255), "k": (10, 20, 10), "b": (205, 245, 140), "r": (190, 40, 70)}
FC2 = {**FC, "g": (110, 225, 70), "r": (255, 60, 110)}
FX, PX = 42, 17
KOMMT, FINDET, KUSS1, TAUT, FREI, KUSS2, PUFF, FROH, WEG, ENDE = 4, 34, 58, 72, 108, 122, 136, 150, 184, 240


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)


def eisblock(bild, f):
    p = weich(f, TAUT, FREI)
    if p >= 1:
        return
    hoch, halb = round(11 * (1 - p)), round(7 - 2 * p)
    for y in range(14 - hoch, 14):
        for x in range(FX - halb, FX + halb + 1):
            alt = bild.hole(x, y)
            rand = y == 14 - hoch or x in (FX - halb, FX + halb)
            if rand:
                bild.setze(x, y, EIS_H if y == 14 - hoch else EIS)
            elif alt == HIMMEL:
                bild.setze(x, y, EIS_D)
            elif alt:                                   # der Frosch schimmert bläulich durch
                bild.setze(x, y, tuple((a + b) // 2 for a, b in zip(alt, EIS)))
    if hoch > 4:
        for k in range(3):                              # Glanzlicht
            bild.setze(FX + 4 - k, 14 - hoch + 2 + k, EIS_H)
    if f >= TAUT:                                       # Tropfen und eine Pfütze
        bild.rechteck(FX - 7 - round(2 * p), 14, 15 + round(4 * p), 1, EIS)
        for k in range(3):
            u = (f + 6 * k) % 18
            if u < 10:
                bild.setze(FX - halb - 1 + (2 * halb + 2) * (k % 2), 14 - hoch + u, EIS_H)


def prinzessin(bild, f):
    if f < KOMMT or f >= PUFF + 4:
        return
    x = -8 + (PX + 8) * weich(f, KOMMT, FINDET)
    x += (FX - 16 - PX) * (weich(f, KUSS1 - 10, KUSS1) - weich(f, KUSS1 + 14, KUSS1 + 24))
    hub = (f // 4) % 2 if f < FINDET or KUSS1 - 10 <= f < KUSS1 else 0
    z = list(PRINZ)
    if zu(f, 50) or KUSS1 <= f < KUSS1 + 10 or KUSS2 <= f < PUFF:
        z[4] = z[4].replace("k", "z")
    if KUSS1 <= f < KUSS1 + 12:
        z[5] = ".oohhhhr."
    mal(bild, x, 13 - hub, z, C)


def quak(bild, x, y, farben, krone, links, f, kuss=False, zwinkert=False):
    z = list(FROSCH)
    if zwinkert or zu(f, 42):
        z[1] = z[1].replace("wk", "gg")
    mal(bild, x, y, z, farben, links=not links)
    if krone:
        xx = round(x - 4.5)
        bild.rechteck(xx + 2, round(y) - 7, 5, 1, C["y"])
        for k in (0, 2, 4):
            bild.setze(xx + 2 + k, round(y) - 8, C["y"])


def froesche(bild, f):
    # der Frosch aus dem Eis
    if f < FREI:
        quak(bild, FX, 13, FC, False, True, 20)
        return
    if f < KUSS2 - 10:                                  # er schüttelt sich vor Freude
        hub = round(3 * abs(math.sin((f - FREI) * 0.4)))
        quak(bild, FX, 13 - hub, FC, False, True, f)
    elif f < PUFF + 6:                                  # hopp, zu ihr hin
        p = weich(f, KUSS2 - 10, KUSS2)
        quak(bild, FX - 14 * p, 13 - 24 * p * (1 - p), FC, False, True, f, zwinkert=f >= KUSS2)
    elif f < WEG:
        p = weich(f, PUFF + 6, PUFF + 14)
        quak(bild, FX - 14 + 6 * p, 13 - (2 * abs(math.sin(f * 0.35)) if f >= FROH + 14 else 0), FC, False, True, f)
    if f >= PUFF + 4 and f < WEG:                       # und aus der Prinzessin wird eine Froschdame
        y = 13
        if FROH <= f < FROH + 14:
            y = 13 - round(4 * math.sin(math.pi * (f - FROH) / 14))
        quak(bild, PX + 1, y, FC2, True, False, f)
    if f >= WEG:                                        # beide hüpfen nach rechts davon
        for n, (x0, c, kr) in enumerate(((PX + 1, FC2, True), (FX - 8, FC, False))):
            u = max(0, f - WEG - (0 if n else 5))
            x = x0 + 0.95 * u
            y = 13 - round(5 * abs(math.sin(math.pi * u / 13)))
            quak(bild, x, y, c, kr, False, f)


def puff(bild, f):
    u = f - PUFF
    if 0 <= u < 14:
        r = 3 + u * 0.4
        for k, (dx, dy) in enumerate(((0, 0), (-4, -3), (4, -2), (-3, 3), (4, 3), (0, -5))):
            if u < 9 or (k + u) % 2:
                scheibe(bild, PX + dx * (1 + u * 0.05), 8 + dy, max(0.5, r - u * 0.35), (255, 225, 245) if k % 2 else (255, 170, 220))


def extra(bild, f, leer):
    froesche(bild, f) if f < FREI else None
    eisblock(bild, f)
    prinzessin(bild, f)
    froesche(bild, f) if f >= FREI else None
    puff(bild, f)
    platzer(bild, f, PUFF + 8, PX, 7, C["y"], 9, 10)


bilder = szene("kammer", [], [eff("ausruf", FINDET, 14, 25, 1), eff("herz", KUSS1 + 2, 22, 33, 3), eff("herz", KUSS2 + 2, 12, 28, 3), eff("ausruf", PUFF + 16, 12, 28, 2), eff("herz", FROH + 16, 24, 26, 3)],
              ende=ENDE, hinten=hinten, extra=extra)

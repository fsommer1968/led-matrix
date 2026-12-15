"""Der Eisvogel wartet geduldig am Eisloch und späht nach einem Fisch. Als endlich einer aus dem Wasser springt, taucht ein Otter aus dem Loch auf und schnappt ihn ihm vor dem Schnabel weg."""
from szene import P, R, eff, fig, szene

NAME = "eisloch_otter"
TITEL = "Der Fisch im Eisloch"
MODELL = "Opus 5.5"

LX, VX, BLITZ, AUF, OBEN, AB = 36, 22, 100, 110, 118, 176
HIMMEL, EIS, KANTE, WASSER = (110, 160, 220), (150, 185, 230), (230, 240, 255), (0, 25, 90)
FISCH, FLOSSE = (200, 210, 230), (255, 100, 0)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, HIMMEL)
        b.rechteck(0, 13, 64, 3, EIS)
        b.rechteck(0, 13, 64, 1, KANTE)
        b.rechteck(LX - 5, 13, 10, 3, WASSER)           # das Eisloch
        for x in range(44, 64):                         # verschneites Ufer hinten
            b.rechteck(x, 12 - (x - 44) // 7, 1, 1 + (x - 44) // 7, KANTE)


def fisch(bild, x, y):
    bild.rechteck(x - 2, y, 5, 1, FISCH)               # ein dicker kleiner Fisch
    bild.rechteck(x - 1, y - 1, 3, 3, FISCH)
    bild.setze(x - 1, y, (0, 0, 0))
    bild.setze(x + 3, y - 1, FLOSSE)
    bild.setze(x + 3, y + 1, FLOSSE)


def extra(bild, f, leer):
    if BLITZ <= f < OBEN:                               # der Fisch springt aus dem Loch
        p = (f - BLITZ) / (OBEN - BLITZ)
        fisch(bild, LX - 1, round(14 - 9 * 4 * p * (1 - p) - 3 * p))
    elif OBEN <= f < AB + 10:                           # und landet im Maul des Otters
        fisch(bild, LX + 3, 11 + max(0, f - AB))
    if AUF <= f < AB + 10:                              # was unter dem Eis ist, bleibt verdeckt
        bild.rechteck(0, 14, LX - 5, 2, EIS)
        bild.rechteck(LX + 5, 14, 64 - LX - 5, 2, EIS)


bilder = szene("kammer", [
    fig("eisvogel", P(0, VX, **R), P(40, VX, haltung="nickt", **R), P(70, VX, **R),
        P(BLITZ + 2, VX, haltung="nickt", **R), P(AUF + 4, VX, **R), P(AB + 20, VX, **R),
        P(AB + 30, VX, haltung="nickt", **R), P(240, VX, haltung="nickt", **R)),
    fig("otter", P(AUF, LX, y=19, haltung="vorn"), P(OBEN, LX, y=13, haltung="vorn"),
        P(OBEN + 8, LX, y=13, haltung="vorn", bewegung="wackeln"), P(AB - 10, LX, y=13, haltung="vorn"),
        P(AB, LX, y=13, haltung="vorn"), P(AB + 8, LX, y=20, haltung="vorn"), P(AB + 10, LX, y=20, haltung="vorn"))],
    [eff("ausruf", BLITZ, 16, VX + 2, 0), eff("frage", OBEN + 12, 44, VX + 1, 0)],
    ende=240, hinten=hinten, extra=extra)

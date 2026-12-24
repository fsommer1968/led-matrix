"""Auf dem Türchen steht eine große 20. Die 2 hüpft in den Schnee und ist ein Schwan, und die 0 plumpst hinterher und ist ein Ei. Da setzt sich der Schwan darauf und brütet, bis es knackt, und heraus schaut eine winzige 2, und auch aus der wird ein kleiner Schwan."""
from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _figurinen import bogen, zittern
from _form import mal
from _fundstuecke import SCHWAN, SCHWANF, ZWEI, hoch_dann_rueber, malfest
from _krimskrams import schneestaub
from _raffen import gerafft
from _setzkasten import herzchen, nacht, tuerchen, wird
from _stell import zu
from _stoeberkiste import EI, KSCHWAN, KZWEI, NULL

NAME = "schwanenei"
TITEL = "Die Zwanzig schlüpft"
MODELL = "Opus 5.6"

STERNE = ((3, 2), (19, 1), (36, 2))
FB = {**SCHWANF, "e": (255, 240, 206), "s": (240, 176, 120)}
A0, B0 = 43, 51                                         # linke Spalten der Ziffern auf dem Türchen
SX, EX = 9, 27                                          # hier steht der Schwan, hier liegt das Ei
AB2, DA2, WANDEL, AB0, DA0, HAUF, SITZT, KNACK, RUNTER, PLATZT, KUCKT, KLEIN, HUPF, ENDE = 20, 38, 44, 70, 88, 112, 128, 158, 166, 184, 190, 202, 226, 288


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def schwan(b, x, y, f, rechts=False, zu_=False):
    z = list(SCHWAN)
    if zu_ or zu(f, 50, 12):
        z[1] = z[1].replace("k", "w")
    mal(b, x + 0.5, y, z, SCHWANF, rechts)


def extra(bild, f, leer):
    tuerchen(bild, 40, 62, 1, 13)
    # die 0 fällt herunter und wird zum Ei
    if f < AB0:
        malfest(bild, B0 + (zittern(f) if f >= AB0 - 12 else 0), 12, NULL, SCHWANF)
    elif f < DA0:
        x, y = bogen((f - AB0) / (DA0 - AB0), B0, 12, EX - 3, 13, 1.5)
        malfest(bild, x, max(9, y), NULL, SCHWANF)
    elif f < PLATZT:
        p = (f - DA0) / 14
        wackelt = zittern(f) if KNACK - 14 <= f < RUNTER or f >= PLATZT - 8 else 0
        if SITZT - 3 <= f < RUNTER + 3:                 # der obere Teil steckt unter den Federn
            mal(bild, EX + 0.5 + wackelt, 13, EI[4:], FB)
        else:
            wird(bild, EX + 0.5 + wackelt, 13, NULL, EI, FB, p)
        if f >= KNACK:                                  # der Riss läuft im Zickzack um das Ei
            for k in range(min(7, (f - KNACK) // 2 + 1)):
                bild.setze(EX - 3 + k + wackelt, 8 + (k % 4 in (1, 2)), (176, 106, 90))
    else:                                               # die untere Hälfte bleibt stehen, die obere fliegt davon
        mal(bild, EX + 0.5, 13, ["e.e.e.e"] + EI[6:], FB)
        u = (f - PLATZT) / 14
        if u < 1:
            x, y = bogen(u, EX, 7, EX + 8, 13, 2)
            mal(bild, x + 0.5, y, EI[1:4], FB)
        else:
            mal(bild, EX + 8.5, 13, EI[1:4], FB)
    # das Küken: erst eine winzige 2, dann ein kleiner Schwan
    if f >= PLATZT:
        if f < HUPF:
            y = 13 - 5 * weich(f, PLATZT, KUCKT + 4)
            if y < 13:
                wird(bild, EX + 0.5, y, KZWEI, KSCHWAN, FB, (f - KLEIN) / 12)
                mal(bild, EX + 0.5, 13, ["e.e.e.e"] + EI[6:], FB)
        else:
            x, y = bogen((f - HUPF) / 12, EX, 8, EX - 9, 13, 1.5)
            z = list(KSCHWAN)
            if zu(f, 50, 30):
                z[1] = "owww..."
            mal(bild, x + 0.5, y - ((f // 6) % 2 if f > HUPF + 30 else 0), z, FB)
    # die 2 hüpft in den Schnee und wird zum Schwan
    if f < AB2:
        malfest(bild, A0 - (zittern(f) if f >= AB2 - 12 else 0), 12, ZWEI, SCHWANF)
    elif f < DA2:
        x, y = bogen((f - AB2) / (DA2 - AB2), A0, 12, SX - 2, 13, 1.5)
        malfest(bild, x, max(9, y), ZWEI, SCHWANF)
    elif f < WANDEL + 18:
        wird(bild, SX + 3.5, 13, [z.ljust(11, ".") for z in ZWEI], SCHWAN, SCHWANF, (f - WANDEL) / 18)
    else:
        x, y, hin = SX + 3, 13, f >= DA0 - 10
        if f >= HAUF:
            x, y = hoch_dann_rueber((f - HAUF) / (SITZT - HAUF), SX + 3, 13, EX, 9, 0)
        if f >= RUNTER:
            x, y = hoch_dann_rueber(1 - (f - RUNTER) / 14, SX - 3, 13, EX, 9, 0)
        if f >= HUPF + 26:
            x = SX - 3 + 3 * weich(f, HUPF + 26, HUPF + 36)
        if KNACK - 14 <= f < RUNTER:
            x += zittern(f)
        schwan(bild, x, y, f, rechts=hin, zu_=SITZT + 4 <= f < KNACK - 14 and (f // 14) % 3 < 2 or f > HUPF + 36 and (f // 12) % 3 == 0)
    if SITZT + 6 <= f < KNACK - 4:
        herzchen(bild, 13, 2 + (f // 8) % 2)
    if KNACK <= f < RUNTER:
        ausruf(bild, 14, 2)
    if DA0 <= f:
        schneestaub(bild, EX, 13, f - DA0, 4)
    if f >= HUPF + 34:
        herzchen(bild, 24, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 215)

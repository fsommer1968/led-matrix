"""Oben auf der Treppe steht der Keksteller, doch jede Stufe klingt wie ein Glöckchen, sobald die Maus darauftritt, und unten blinzelt schon der Kater mit einem Auge. Da hüpft sie auf den Stufen hin und her und spielt ihm ein Schlaflied, bis er wieder tief und fest schläft, und dann holt sie sich den Keks."""
from szene import szene
from _beiwerk import ausruf, zzz
from _figurinen import bogen
from _form import mal
from _fundgrube import LF, LIEGT, kleinkeks
from _gestalten import huepft, maus
from _manege import note
from _raffen import gerafft
from _stell import zimmer

NAME = "klangtreppe"
TITEL = "Das Schlaflied auf der Treppe"
MODELL = "Opus 5.6"

WAND = (44, 40, 116)
FARBEN = ((255, 90, 110), (255, 190, 60), (90, 220, 120), (90, 180, 255))
X0, BREIT = 24, 8                                       # erste Stufe, Breite je Stufe
# (Bild, Stufe) – auf welcher Stufe die Maus wann landet; -1 = Boden
SCHRITTE = ((0, -1), (20, 0), (34, 1), (60, 1), (72, 0), (82, 1), (92, 2), (102, 1), (112, 0), (122, 1), (132, 2), (142, 1), (152, 0), (168, 1), (182, 2), (198, 3), (254, 3))
WACH, MUEDE, SCHLAEFT, ENDE = 38, 100, 148, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (232, 160, 116), (156, 90, 96))


def ort(k):
    return (18, 13) if k < 0 else (X0 + BREIT * k + 3.5 + (4 if k == 3 else 0), 13 - 2 * (k + 1))


def extra(bild, f, leer):
    # wo ist die Maus gerade?
    x, y = ort(-1)
    klingt = {}
    for (t0, a), (t1, z) in zip(SCHRITTE, SCHRITTE[1:]):
        if t0 <= f < t1 and a != z:
            x, y = bogen((f - t1 + 8) / 8, *ort(a), *ort(z), 1.6)
        elif t0 <= f < t1:
            x, y = ort(a)
        if a != z and z >= 0 and 0 <= f - t1 < 14:
            klingt[z] = f - t1
    if f >= ENDE:
        x, y = ort(3)
    links = any(t0 <= f < t1 and z < a for (t0, a), (t1, z) in zip(SCHRITTE, SCHRITTE[1:])) and f < SCHLAEFT + 4 or WACH <= f < 66
    # die Treppe, die angeschlagene Stufe leuchtet
    for k, c in enumerate(FARBEN):
        breit = 64 - X0 - BREIT * k
        hell = k in klingt and klingt[k] < 9
        bild.rechteck(X0 + BREIT * k, 12 - 2 * k, breit, 2, tuple(min(255, v + 90) for v in c) if hell else c)
        bild.rechteck(X0 + BREIT * k, 13 - 2 * k, breit, 1, tuple(round(v * 0.6) for v in c))
    # der Teller mit den Keksen
    bild.rechteck(57, 5, 7, 1, (240, 244, 255))
    if f < 208:
        kleinkeks(bild, 60, 3)
    elif f < 246:
        if (f // 5) % 2 == 0 or f < 214:
            kleinkeks(bild, x + 5 if f < 218 else x + 4, y - 1)
    # die Noten schweben zum Kater hinüber
    for k, u in klingt.items():
        note(bild, 21 - u // 2, 4 - u // 5, FARBEN[k])
    # der Kater: ein Auge geht auf, dann werden die Lider wieder schwer
    z = list(LIEGT)
    if WACH <= f < SCHLAEFT:
        if f < MUEDE:
            z[2] = "gkogkoooooo" if f >= WACH + 14 else "ookgkoooooo"
        else:
            z[2] = "ookgkoooooo" if (f - MUEDE) % 24 < 14 else "ookkooooooo"
    elif (f // 14) % 2:
        z[1] = ".oooooooooo"
    mal(bild, 7, 13, z, LF, True)
    if WACH <= f < WACH + 20:
        ausruf(bild, 5, 2)
    if f < WACH - 4 or f >= SCHLAEFT + 6:
        zzz(bild, f, 9, 4)
    maus(bild, x, y - (huepft(f, 1, 8) if f > 224 else 0), f, links=links, zu_=f > 224 and (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 220)

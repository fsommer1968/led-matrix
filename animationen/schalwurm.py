"""Das Rotkehlchen findet im Schnee ein rotes Wurmende und zieht, und der Wurm wird länger und länger und bekommt Streifen. Da kommt am anderen Ende der verschlafene Bär aus dem Schneehaufen, denn es war sein Schal."""
import math

from szene import eff, schnarchen, szene
from _buehne import draussen, weich
from _form import mal
from _stell import platzer, stell, zu

NAME = "schalwurm"
TITEL = "Der Schalwurm"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE = (52, 92, 160), (225, 232, 250)
ROT, GELB, WEISS = (235, 25, 55), (255, 210, 60), (255, 255, 255)
BAER = [".bb....bb.", ".bbbbbbbb.", ".bkbbbbkb.", ".bbmmmmbb.", ".bbmkkmbb.", "..bmmmmb..", ".bbbbbbbb.", "bbbmmmmbbb", "bbbmmmmbbb", ".bbmmmmbb.", ".bbbbbbbb.", ".ddd..ddd."]
BC = {"b": (112, 56, 20), "m": (214, 160, 105), "k": (15, 8, 8), "d": (80, 38, 12)}
HX = 54                                                 # Mitte des Schneehaufens
RING = (ROT, ROT, ROT, GELB, GELB, WEISS)
FINDET, ZIEHT, LANG, RUMPELT, BAER_DA, STAUNT, WICKELT, FREUT, ENDE = 26, 40, 134, 140, 152, 156, 180, 204, 246


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    haufen(leer)
    if f < BAER_DA:
        haufen(bild, (f // 2) % 2 if f >= RUMPELT else 0)


def haufen(b, dx=0):
    for k, halb in enumerate((3, 5, 7, 8, 9, 9, 9)):
        b.rechteck(HX - halb + dx, 7 + k, 2 * halb + 1, 1, SCHNEE if k else WEISS)


def schnabel(f):
    """Wo das Rotkehlchen den Schal hält (Schnabelspitze); der Vogel blickt nach rechts."""
    if f < ZIEHT:
        return 40
    p = (f - ZIEHT) / (LANG - ZIEHT)
    ruck = 0.8 * math.sin(f * 0.5)                      # es stemmt sich ruckweise nach hinten
    return 40 - 26 * min(1, p) + (ruck if p < 1 else 0)


def schal(bild, f):
    if f >= WICKELT:
        return
    a, b = round(schnabel(f)), HX - 8 if f < BAER_DA else HX - 4
    if f >= STAUNT + 8:                                 # losgelassen, er sinkt zu Boden
        a = 17
    for x in range(a, b):
        y = 11 if f < STAUNT + 8 else 12
        farbe = ROT if x - a < 6 else RING[(x - a) // 2 % 6]    # erst weiter hinten Streifen
        d = 1 if x - a < 2 else 2
        w = round(0.6 * math.sin(x * 0.5 + f * 0.3)) if ZIEHT <= f < LANG else 0
        bild.rechteck(x, y + w, 1, d, farbe)


def baer(bild, f):
    if f < BAER_DA:
        return
    p = weich(f, BAER_DA, BAER_DA + 10)
    z = list(BAER)
    y = 13 + round(6 * (1 - p))
    if f < STAUNT + 6 or zu(f, 40):                     # noch ganz verschlafen
        z[2] = z[2].replace("k", "d")
    hub = (f // 9) % 2 if f >= FREUT else 0
    mal(bild, HX, y - hub, z, BC)
    if y > 13:
        bild.rechteck(HX - 9, 14, 19, 1, SCHNEE)
        bild.rechteck(HX - 9, 15, 19, 1, (120, 136, 192))
    if f >= WICKELT:                                    # der Schal sitzt wieder, und ein Ende ist für den Vogel
        w = weich(f, WICKELT, WICKELT + 12)
        for k in range(round(10 * w)):
            bild.rechteck(HX - 5 + k, 7 - hub, 1, 2, RING[(k // 2) % 6])
        if w >= 1:
            bild.rechteck(HX - 4, 9 - hub, 2, 3, ROT)
            bild.rechteck(HX - 4, 12 - hub, 2, 1, GELB)
    # ein bisschen Schnee bleibt auf dem Kopf
    if f < FREUT:
        bild.rechteck(HX - 2, y - 11 - hub, 4, 1, WEISS)


def vogel(bild, f):
    if f < 6:
        return
    if f < FINDET:                                      # hüpft heran
        x = -6 + 41 * weich(f, 6, FINDET)
        stell(bild, "rotkehlchen", x, 13 - round(2 * abs(math.sin(f * 0.5))), "steht")
        return
    if f < STAUNT:
        x = schnabel(f) - 4
        y = 13
        stell(bild, "rotkehlchen", x, y, "steht")
        if ZIEHT <= f < LANG and (f // 6) % 2:          # Schweißtropfen
            bild.setze(x - 3, 5, WEISS)
            bild.setze(x + 1, 4, WEISS)
        return
    if f < STAUNT + 12:                                 # huch, es purzelt nach hinten
        p = (f - STAUNT) / 12
        stell(bild, "rotkehlchen", 10 - 3 * p, 13 - 12 * p * (1 - p), "fliegt", f // 2)
        return
    if f < WICKELT + 12:
        stell(bild, "rotkehlchen", 7, 13, "steht")
        return
    p = weich(f, WICKELT + 12, FREUT)                   # dann fliegt es zu ihm und kuschelt sich an
    x, y = 7 + 32 * p, 13 - 20 * p * (1 - p)
    if p < 1:
        stell(bild, "rotkehlchen", x, y, "fliegt", f // 3)
    else:
        stell(bild, "rotkehlchen", x, 13 - (f // 9 + 1) % 2, "steht")
        for k in range(6):                              # auch das Rotkehlchen bekommt ein Stück Schal
            bild.rechteck(43 + k, 9 + (k > 2), 1, 2, RING[(k // 2 + 2) % 6])


def extra(bild, f, leer):
    schal(bild, f)
    if f < RUMPELT:
        schnarchen(bild, f, HX - 2, 3, (230, 240, 255))
    baer(bild, f)
    platzer(bild, f, BAER_DA, HX, 9, WEISS, 11, 12)
    platzer(bild, f, BAER_DA + 3, HX, 8, WEISS, 8, 10)
    vogel(bild, f)


bilder = szene("kammer", [], [eff("ausruf", FINDET + 2, 12, 34, 1), eff("frage", 92, 14, 22, 1), eff("ausruf", STAUNT + 4, 16, 14, 1), eff("herz", FREUT + 4, 30, 44, 2)], ende=ENDE, hinten=hinten, extra=extra)

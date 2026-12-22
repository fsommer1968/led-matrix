"""Der Zauberer zieht mit großer Gebärde den Hasen aus dem Zylinder und verbeugt sich, da schnappt sich der Hase den Zauberstab und tippt ihn an. Mit einem Puff ist der Zauberer weg, der Hase greift in den Hut und zieht ihn am Bart wieder heraus."""
import math

from szene import eff, szene
from _buehne import scheibe, weich
from _form import mal, strich
from _gestalten import wurf
from _stell import platzer, zimmer, zu

NAME = "hasenzauber"
TITEL = "Der Hase zaubert"
MODELL = "Opus 5.6"

WAND = (8, 74, 92)
MANN = ["..hhhh...", ".hhssss..", ".hsksks..", ".ssssss..", "..wwwww..", "..rwwwr..", ".vvwwvvv.", "vvvgwvvvv", "svvvgvvvs", ".vvvvvvv.", ".vvvvvvv.", ".kk...kk."]
MC = {"h": (120, 60, 40), "s": (245, 200, 165), "k": (15, 12, 30), "w": (255, 255, 255), "r": (255, 60, 80), "v": (170, 60, 220), "g": (255, 215, 70)}
HASE = ["..b.b.", "..b.b.", "..bbb.", "..bcbb", "..bbb.", ".bbbb.", ".bbb..", "bbbb..", "bbbbb."]
HC = {"b": (250, 250, 255), "c": (15, 15, 30)}
HUT, HUT_H, BAND = (24, 20, 46), (150, 154, 196), (255, 60, 80)
HX, MX = 33, 13                                         # Zylinder und Zauberer
WEDELT, TIPPT, STEIGT, SPRINGT, DA, VERBEUGT, SCHNAPPT, HAT, ZIELT, PUFF, HIN, ZIEHT, KOPF, LACHT, ENDE = 6, 32, 38, 56, 70, 76, 104, 116, 124, 132, 146, 158, 178, 190, 246


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (165, 95, 45), (105, 55, 28))
    for b in (bild, leer):                              # Bühnenvorhang links und rechts
        for x, c in ((0, 1), (1, 0), (2, 1), (61, 1), (62, 0), (63, 1)):
            b.rechteck(x, 0, 1, 14, (205, 30, 60) if c else (130, 10, 40))


def tisch(bild):
    bild.rechteck(HX - 6, 10, 13, 1, (255, 255, 255))   # Tischchen mit goldenem Tuch
    bild.rechteck(HX - 5, 11, 11, 3, (240, 180, 50))


def hut(bild, f):
    ruckt = (f // 2) % 2 if TIPPT + 2 <= f < STEIGT or ZIEHT <= f < KOPF else 0
    x = HX + ruckt
    bild.rechteck(x - 5, 5, 11, 1, HUT_H)               # er steht auf dem Kopf, die Krempe ist oben
    bild.rechteck(x - 3, 6, 7, 4, HUT)
    bild.rechteck(x - 3, 6, 7, 1, BAND)


def stab(bild, x, y, w):
    """Zauberstab von der Hand (x, y) aus im Winkel w."""
    strich(bild, [(x, y), (x + 5 * math.cos(w), y + 5 * math.sin(w))], (235, 238, 255))
    bild.rechteck(round(x + 5 * math.cos(w)) - 1, round(y + 5 * math.sin(w)), 2, 2, (255, 215, 70))


def mann(bild, f):
    if f >= PUFF + 2:
        return
    x, tief = MX, 0
    if VERBEUGT <= f < SCHNAPPT:                        # zweimal tief verbeugt
        tief = round(3 * abs(math.sin((f - VERBEUGT) * math.pi / 14)))
    z = list(MANN)
    if zu(f, 46) or tief > 1:
        z[2] = z[2].replace("k", "h")
    if tief:
        z = z[:6] + z[6 + min(3, tief):]
    mal(bild, x + (1 if tief > 1 else 0), 13, z, MC)
    if f < SCHNAPPT:                                    # der Arm mit dem Stab
        if f < TIPPT:
            w = -0.5 + 0.7 * math.sin((f - WEDELT) * 0.35)
        elif f < STEIGT:
            w = 0.15
        else:
            w = -1.1
        ay = 8 + tief
        bild.rechteck(x + 4, ay, 3, 2, MC["v"])
        stab(bild, x + 8, ay, w)


def hase(bild, f):
    if f < STEIGT:
        return
    if f < SPRINGT:                                     # erst die Ohren, dann der ganze Hase
        p = weich(f, STEIGT, SPRINGT - 4)
        n = max(1, round(6 * p))
        for dy, r in enumerate(HASE[:n]):
            bild.figur(HX - 3, 5 - n + dy, [r], HC, spiegeln=True)
        return
    if f < DA:
        x, y = wurf((f - SPRINGT) / (DA - SPRINGT), HX, 8, 48, 13, 1.5)
    elif f < HIN:
        x, y = 48, 13
        if VERBEUGT + 6 <= f < VERBEUGT + 20:           # er macht die Verbeugung nach
            y = 14
    else:
        x, y = 48 - 5 * weich(f, HIN, HIN + 8), 13
        if HIN <= f < HIN + 8:
            y -= round(3 * math.sin(math.pi * (f - HIN) / 8))
        if ZIEHT <= f < KOPF:                           # hau ruck
            x += 2 * weich(f % 10, 0, 6)
        if f >= LACHT:
            x, y = 45, 13 - round(2 * abs(math.sin(f * 0.22)))
    z = list(HASE)
    if zu(f, 50, 20) or f >= LACHT and (f // 9) % 2:
        z[3] = z[3].replace("c", "b")
    mal(bild, x, y, z, HC, links=True)
    if HAT <= f < HIN:                                  # jetzt hat er den Stab
        w = math.pi - 0.2 if ZIELT + 4 <= f else math.pi + 0.9 + 0.3 * math.sin(f * 0.5)
        stab(bild, x - 4, 9, w)
        bild.rechteck(round(x) - 4, 9, 2, 1, HC["b"])


def stabflug(bild, f):
    if SCHNAPPT <= f < HAT:
        p = (f - SCHNAPPT) / (HAT - SCHNAPPT)
        x, y = wurf(p, MX + 8, 8, 44, 9, 1.8)
        stab(bild, x, y, -1.1 - 6 * p)


def bart(bild, f):
    """Am Bart zieht er ihn heraus, erst nur die Spitze, dann den ganzen Kopf."""
    if f < ZIEHT - 4:
        return
    if f < KOPF:
        p = weich(f, ZIEHT, KOPF)
        zug = 2 * weich(f % 10, 0, 6) if f >= ZIEHT else 0
        strich(bild, [(HX, 5), (HX + 2, 4 - round(2 * p)), (39 + zug, 9)], (255, 255, 255), 2)
        return
    p = min(1, (f - KOPF) / 6)
    n = max(1, round(6 * p))
    z = list(MANN[:6])
    if f < LACHT and (f // 5) % 2 or f >= LACHT and (f // 9) % 2:
        z[2] = z[2].replace("k", "h")
    if f >= LACHT:
        z[4] = "..wkkkw.."
    for dy, r in enumerate(z[:n]):
        bild.figur(HX - 4, 5 - n + dy, [r], MC)
    strich(bild, [(HX + 2, 4), (HX + 4, 6), (HX + 7 if f >= LACHT else HX + 6, 9)], (255, 255, 255), 2)


def puff(bild, f):
    u = f - PUFF
    if 0 <= u < 16:
        for k, (dx, dy) in enumerate(((0, 0), (-5, -3), (5, -2), (-4, 4), (5, 4), (0, -6))):
            r = 3.4 - u * 0.16
            if r > 0.6:
                scheibe(bild, MX + dx * (1 + u * 0.05), 8 + dy - u * 0.15, r, (235, 215, 255) if k % 2 else (205, 160, 250))


def extra(bild, f, leer):
    tisch(bild)
    mann(bild, f)
    bart(bild, f)
    if f < SPRINGT:
        hase(bild, f)
    hut(bild, f)
    if f >= SPRINGT:
        hase(bild, f)
    stabflug(bild, f)
    puff(bild, f)
    platzer(bild, f, STEIGT - 2, HX, 4, (255, 225, 80), 7, 9)
    if ZIELT + 4 <= f < PUFF:                           # ein Funke springt hinüber
        p = (f - ZIELT - 4) / (PUFF - ZIELT - 4)
        x = 39 - (39 - MX) * p
        bild.rechteck(round(x) - 1, 8, 3, 1, (255, 235, 110))
        bild.rechteck(round(x), 7, 1, 3, (255, 235, 110))
    platzer(bild, f, KOPF, HX, 4, (255, 225, 80), 8, 10)


bilder = szene("kammer", [], [eff("ausruf", DA, 14, 56, 2), eff("frage", PUFF + 4, 14, 56, 2), eff("herz", LACHT + 6, 30, 54, 4), eff("herz", LACHT + 26, 26, 20, 5)], ende=ENDE, hinten=hinten, extra=extra)

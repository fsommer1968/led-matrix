"""Das Kind wirft einen Schneeball weit nach rechts aus dem Bild, da kommt er von links wieder herein und trifft es am Hinterkopf, verdutzt dreht es sich um, wirft nach links, und er trifft wieder. Beim dritten Mal duckt es sich, und der Ball saust rundherum, bis der Hund ihn schnappt."""
import math

from szene import eff, szene
from _buehne import draussen, huepft
from _form import mal
from _raffen import gerafft
from _stell import stell, zu

NAME = "rundumball"
TITEL = "Der Rundumball"
MODELL = "Opus 5.6"

TAG, SCHNEE, SCHATTEN = (70, 150, 235), (240, 246, 255), (170, 196, 240)
KIND = ["..ww....", ".rrrr...", "rrrrrr..", "hhhkhk..", "hhhhhh..", ".bbbbb..", ".bbbbbh.", ".bbbbb..", ".dd.dd.."]
AUSHOLEN = ["..ww....", ".rrrr...", "rrrrrr..", "hhhkhk..", "hhhhhh..", "hbbbbb..", ".bbbbb..", ".bbbbb..", ".dd.dd.."]
WURF = ["..ww....", ".rrrr...", "rrrrrr..", "hhhkhk..", "hhhhhhhh", ".bbbbbb.", ".bbbbb..", ".bbbbb..", ".dd.dd.."]
AUTSCH = ["........", "...ww...", ".rrrrr..", "rrrrrr..", "hhkhkh..", "hhhhhh..", ".bbbbbh.", ".bbbbb..", ".dd.dd.."]
DUCKT = ["...ww...", ".rrrrr..", "hhhkhk..", "hbbbbbh.", ".dd.dd.."]
KF = {"w": (255, 255, 255), "r": (235, 45, 60), "h": (250, 205, 170), "k": (24, 18, 44), "b": (255, 190, 40), "d": (80, 60, 130)}
KX, HX = 30, 52                                         # Kind und Hund
# (Wurf, verlässt das Bild, kommt wieder herein, trifft, Richtung)
WUERFE = ((24, 38, 50, 62, 1), (98, 110, 122, 136, -1), (164, 176, 188, 999, 1))
SCHNAPPT, ENDE = 232, 254
HOCH = 7                                                # Flughöhe: genau der Hinterkopf


def hinten(bild, f, leer):
    draussen(bild, leer, TAG, SCHNEE, SCHATTEN)
    for b in (bild, leer):
        b.rechteck(6, 2, 9, 1, (225, 238, 255))
        b.rechteck(4, 3, 12, 1, (225, 238, 255))
        b.rechteck(40, 1, 8, 1, (225, 238, 255))
        b.rechteck(42, 2, 10, 1, (225, 238, 255))


def schneeball(bild, x, y, r):
    """Der Ball fliegt nach rechts (r = 1) oder links, mit kurzem Schweif."""
    x, y = round(x), round(y)
    bild.rechteck(x - 1, y - 1, 3, 3, (255, 255, 255))
    bild.setze(x - r, y + 1, (190, 212, 250))
    for k in (3, 5):
        bild.setze(x - r * k, y, (200, 225, 255))


def klecks(bild, u, x, y, r):
    """Der Ball zerplatzt am Kopf."""
    if 0 <= u < 3:
        bild.rechteck(x - 1, y - 1, 3, 3, (255, 255, 255))
    elif u < 12 and u > 0:
        for k in range(7):
            w = math.pi / 2 + k * math.pi / 6
            bild.setze(x - r * abs(math.cos(w)) * (1 + u * 0.5) , y + math.sin(w) * (1 + u * 0.45) + u * u * 0.03, (255, 255, 255))


def extra(bild, f, leer):
    # die Bahn des Balls
    for n, (t, raus, rein, trifft, r) in enumerate(WUERFE):
        if n < 2:
            if t <= f < raus:                           # hinaus
                p = (f - t) / (raus - t)
                schneeball(bild, KX + r * (5 + 36 * p), HOCH + 1 - 6 * p * (1 - p), r)
            elif rein <= f < trifft:                    # von der anderen Seite herein
                p = (f - rein) / (trifft - rein)
                schneeball(bild, (-3 if r > 0 else 66) + ((KX - 5) + 3 if r > 0 else (KX + 5) - 66) * p, HOCH, r)
            klecks(bild, f - trifft, KX - r * 4, HOCH, r)
    t = WUERFE[2][0]
    if t <= f < SCHNAPPT:                               # der dritte saust immer wieder rundherum
        weg = KX + 5 + 3.1 * (f - t)
        x = (weg + 4) % 74 - 4
        letzte = weg > 3 * 74 - 10 + HX
        schneeball(bild, x, 5 if not letzte else 7, 1)
    # der Hund rechts liegt da und wartet, bis er springt
    if f < SCHNAPPT - 8:
        stell(bild, "hund", HX, 13, haltung="liegt", links=True)
    else:
        u = f - SCHNAPPT + 8
        hopp = 5 * math.sin(math.pi * min(1, u / 16))
        stell(bild, "hund", HX, 13 - hopp if u < 16 else 13 - huepft(f, 2, 8), links=True)
        if u >= 8:
            h = hopp if u < 16 else huepft(f, 2, 8)
            schneeball_y = 13 - h - 5
            bild.rechteck(HX - 9, round(schneeball_y), 3, 3, (255, 255, 255))
    # das Kind
    z, r, y, x = KIND, 1, 13, KX
    if f >= WUERFE[0][3] + 14:
        r = -1
    if f >= WUERFE[1][3] + 14:
        r = 1
    for t, raus, rein, trifft, _ in WUERFE:
        if t - 14 <= f < t:
            z = AUSHOLEN
        elif t <= f < t + 8:
            z = WURF
        elif trifft <= f < trifft + 12:
            z, x = AUTSCH, KX + r * (2 if f < trifft + 5 else 1)
    if WUERFE[2][2] - 8 <= f < SCHNAPPT + 4:
        z = DUCKT
    froh = f >= SCHNAPPT + 4
    if froh:
        y -= huepft(f, 2, 8)
    z = list(z)
    if zu(f, 54, 20) or froh and (f // 9) % 2:
        z = [q.replace("k", "h") for q in z]
    mal(bild, x, y, z, KF, links=r < 0)
    for t, _, _, _, r2 in WUERFE:                       # der Ball in der Hand beim Ausholen
        if t - 14 <= f < t:
            bild.rechteck(KX - 6 if r2 > 0 else KX + 3, 6, 3, 3, (255, 255, 255))


bilder = gerafft(szene("kammer", [], [eff("frage", WUERFE[0][3] + 14, 18, KX, 0), eff("ausruf", WUERFE[1][3] + 4, 14, KX + 8, 0)], ende=ENDE, hinten=hinten, extra=extra), 236)

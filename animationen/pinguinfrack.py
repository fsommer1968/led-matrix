"""Der Pinguin knöpft seinen schwarzen Frack auf, hängt ihn an einen Haken und springt im geringelten Badeanzug ins Wasser. Da schlüpft die Robbe in den Frack und stolziert davon."""
import math

from szene import eff, szene
from _buehne import weich

NAME = "pinguinfrack"
TITEL = "Der Pinguinfrack"
MODELL = "Opus 5.6"

HIMMEL, EIS, EIS_D, WELLE, WASSER, WASSER_D = (90, 170, 240), (240, 246, 255), (165, 190, 235), (190, 235, 255), (25, 120, 200), (15, 85, 160)
SCHWARZ, WEISS, SCHNABEL, ROT, HOLZ, GRAU = (18, 20, 44), (255, 255, 255), (255, 145, 0), (235, 40, 60), (150, 85, 40), (150, 156, 190)
P = {"b": SCHWARZ, "w": WEISS, "k": SCHWARZ, "o": SCHNABEL, "r": ROT, "g": (120, 128, 165), "h": (205, 212, 232), "y": (255, 215, 60)}
KOPF = ["..bbbbb..", ".bbbbbbb.", ".bwwbwwb.", ".bwkbkwb.", ".bwooowb."]
IM_FRACK = ["bbbwowbbb", "bbwwwwwbb", "bbwwwwwbb", "bbwwwwwbb", ".bbwwwbb.", ".boo.oob."]
IM_ANZUG = [".hrrrrrh.", "h.wwwww.h", "h.rrrrr.h", "..wwwww..", "..rrrrr..", "..oo.oo.."]
FRACK = ["..bbb..", ".bbbbb.", "bbbwbbb", "bbbybbb", "bbbybbb", ".bbybb.", ".bb.bb.", ".b...b."]
ROBBE = ["..ggggg..", ".ggggggg.", ".gkkgkkg.", ".gkwgkwg.", ".ghhkhhg.", ".hhhhhhh."]
ROBBE_FRACK = ["bbbrwrbbb", "bbwwwwwbb", "bbwwwwwbb", "bbwwwwwbb", ".bbwwwbb.", ".bgg.ggb."]
ROBBE_NACKT = [".ggggggg.", "gghhhhhgg", "g.hhhhh.g", "..hhhhh..", ".ggggggg.", "gggg.gggg"]
UFER, HAKEN, SEE = 41, 27, 12                           # Ende des Eises, Kleiderhaken, Wasserlinie
KNOEPFT, AUS, HAENGT, ANLAUF, SPRINGT, PLATSCH, KOMMT, DA, TRAEGT, GEHT, ENDE = 14, 40, 54, 60, 74, 90, 98, 130, 148, 168, 246


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        b.rechteck(0, 13, UFER, 1, EIS)
        b.rechteck(0, 14, UFER, 2, EIS_D)
        b.rechteck(UFER, SEE, 64 - UFER, 1, WELLE)
        b.rechteck(UFER, SEE + 1, 64 - UFER, 1, WASSER)
        b.rechteck(UFER, SEE + 2, 64 - UFER, 2, WASSER_D)
        b.rechteck(HAKEN, 1, 1, 12, HOLZ)               # der Garderobenständer
        b.rechteck(HAKEN - 1, 1, 3, 1, HOLZ)
        b.rechteck(HAKEN - 2, 12, 5, 1, HOLZ)


def pinguin(bild, f):
    if f < ANLAUF:
        x, y = 12, 12
    elif f < SPRINGT:                                   # hinter dem Ständer vorbei zum Ufer
        x, y = 12 + 26 * (f - ANLAUF) / (SPRINGT - ANLAUF), 12 - (f // 3) % 2
    elif f < PLATSCH:
        p = (f - SPRINGT) / (PLATSCH - SPRINGT)
        x, y = 38 + 14 * p, 12 + 5 * p - 16 * p * (1 - p)
    else:
        x, y = 52, 17 + ((f // 12) % 2)
    x, y = round(x), round(y)
    if f < AUS:
        z = KOPF + IM_FRACK
        if (f // 5) % 2 and f > KNOEPFT:                # die Flossen nesteln an den Knöpfen
            z = KOPF + [IM_FRACK[0], ".bbwwwbb.", "bbbwwwbbb", *IM_FRACK[3:]]
    else:
        z = KOPF + IM_ANZUG
        if f >= PLATSCH and (f // 8) % 2 or SPRINGT <= f < PLATSCH:
            z = KOPF + ["h.rrrrr.h", ".hwwwwwh.", *IM_ANZUG[2:]]
    z = list(z)
    if f % 54 in (6, 7, 8) or f > PLATSCH + 6 and f < DA and (f // 14) % 2:
        z[2], z[3] = ".bbbbbbb.", ".bwwbwwb."
    for dy, r in enumerate(z):
        yy = y - len(z) + 1 + dy
        if f < PLATSCH - 2 or yy <= SEE:
            bild.figur(x - 4, yy, [r], P)
    if f < AUS:                                         # goldene Knöpfe, einer nach dem anderen geht auf
        for k in range(3):
            if f < KNOEPFT + 8 * k + 4:
                bild.setze(x, y - 4 + k, P["y"])


def frack(bild, f):
    if AUS <= f < HAENGT:
        p = (f - AUS) / (HAENGT - AUS)
        x, y = 12 + (HAKEN - 12) * p, 5 - 3 * p - 8 * p * (1 - p)
    elif HAENGT <= f < TRAEGT:
        x, y = HAKEN, 2
    else:
        return
    schaukelt = 1 if HAENGT <= f < HAENGT + 12 and (f // 3) % 2 else 0
    bild.figur(round(x) - 3 + schaukelt, max(0, round(y)), FRACK, P)


def robbe(bild, f):
    if f < KOMMT:
        return
    if f < DA:
        x = -6 + 22 * (f - KOMMT) / (DA - KOMMT)
    elif f < TRAEGT:
        x = 16 + 4 * weich(f, DA + 6, TRAEGT)
    elif f < GEHT:
        x = 20
    else:                                               # und stolziert davon, einmal hin und her
        u = (f - GEHT) / (ENDE - 8 - GEHT)
        x = 20 - 30 * max(0, u - 0.25) / 0.75 if u > 0.25 else 20
    geht = f < DA or f >= GEHT + 18
    hop = (f // 5) % 2 if geht else 0
    x, y = round(x) + (hop if f >= GEHT + 18 else 0), 12 - hop
    z = ROBBE + (ROBBE_FRACK if f >= TRAEGT else ROBBE_NACKT)
    if f >= TRAEGT + 6:                                 # stolz geschlossene Augen, Nase hoch
        z = [z[0], z[1], ".ggggggg.", ".gkkgkkg.", ".ghhkhhg.", *z[5:]]
    bild.figur(x - 4, y - len(z) + 1, z, P)


def extra(bild, f, leer):
    if f < PLATSCH:
        pinguin(bild, f)
        frack(bild, f)
    else:
        frack(bild, f)
        pinguin(bild, f)
    robbe(bild, f)
    u = f - PLATSCH
    if 0 <= u < 18:
        for s in (-1, 1):
            for k in range(4):
                bild.setze(52 + s * (4 + 2 * k + u * 0.3), SEE - 1 - (5 - k) * u * 0.28 + u * u * 0.075, WEISS)


bilder = szene("kammer", [], [eff("herz", PLATSCH + 14, 20, 59, 4), eff("frage", DA - 4, 16, 34, 3), eff("ausruf", TRAEGT + 4, 22, 59, 2), eff("frage", GEHT + 24, 30, 60, 2)], ende=ENDE, hinten=hinten, extra=extra)

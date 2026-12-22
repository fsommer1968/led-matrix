"""Der kleine Löwe hat noch keine Mähne und schämt sich neben dem großen. Da platzt um Mitternacht genau hinter seinem Kopf die größte Rakete, für einen Augenblick trägt er die prächtigste Mähne der Welt, und als sie verglüht, wächst ihm ein allererstes Haarbüschel."""
import math

from basis import mischen
from szene import eff, gestalt, szene
from _buehne import draussen, rakete, scheibe, weich

NAME = "loewenmaehne"
TITEL = "Die Löwenmähne"
MODELL = "Opus 5.6"

HIMMEL = (16, 22, 84)
FELL, FELL_H, SCHNAUZE, NASE, AUGE, WEISS, MAEHNE, MAEHNE_D = (255, 190, 70), (255, 215, 120), (255, 235, 195), (120, 50, 40), (20, 14, 30), (255, 255, 255), (205, 90, 25), (150, 58, 20)
FARBEN = [(255, 70, 60), (255, 215, 60), (255, 120, 210), (90, 210, 255)]
KX, KY = 35, 7                                          # der Kopf des Kleinen
SCHAUT, TRAURIG, STEIGT, PLATZT, VOLL, WEG, FLAUM, ENDE = 12, 34, 64, 80, 92, 152, 162, 208


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    rakete(bild, f, 6, 55, 4, FARBEN[3], 3)
    rakete(bild, f, 38, 57, 4, FARBEN[2], 3)


def gesicht(bild, x, y, f, blick=0, traurig=False, zu=False, stolz=False):
    for s in (-1, 1):
        ax = x - 3 if s < 0 else x + 2
        if zu:
            bild.rechteck(ax, y, 2, 1, AUGE)
        else:
            bild.rechteck(ax, y - 1, 2, 2, WEISS)
            bild.setze(ax + (0 if blick < 0 else 1 if blick > 0 else (1 if s < 0 else 0)), y - (0 if traurig else 1 if stolz else 0), AUGE)
    bild.rechteck(x - 2, y + 2, 5, 2, SCHNAUZE)
    bild.rechteck(x - 1, y + 1, 3, 1, NASE)
    if stolz:
        bild.rechteck(x - 1, y + 3, 3, 1, (200, 50, 60))
    elif traurig:
        bild.rechteck(x - 1, y + 3, 3, 1, (150, 90, 70))


def grosser(bild, f):
    """Der große Löwe mit seiner Mähne, links."""
    x, y = 11, 7
    bild.rechteck(x - 5, 11, 11, 3, FELL)
    scheibe(bild, x, y, 6.6, MAEHNE)
    for k in range(10):
        w = k * math.pi / 5
        bild.setze(x + 5 * math.cos(w), y + 5 * math.sin(w), MAEHNE_D)
    scheibe(bild, x, y, 4.1, FELL)
    staunt = PLATZT <= f < WEG + 10
    gesicht(bild, x, y, f, blick=1 if f > SCHAUT or staunt else 0, zu=f % 60 in (20, 21, 22))
    if staunt:
        bild.rechteck(x - 1, y + 3, 3, 2, (90, 20, 30))


def maehne(bild, f):
    """Die Funken stehen als Strahlenkranz um den kleinen Kopf."""
    if not PLATZT <= f < WEG + 8:
        return
    weit = 5 + 4.4 * weich(f, PLATZT, VOLL)
    hell = 1 - 0.8 * weich(f, WEG - 10, WEG + 8)
    if hell < 0.25:
        return
    hell = round(hell * 4) / 4
    for k in range(20):
        w = k * math.pi / 10 + 0.05
        lang = weit - (1.4 if k % 2 else 0)
        c = FARBEN[(k + f // 16) % 4]
        r = 4.6
        while r <= lang:
            bild.setze(KX + r * math.cos(w), KY + r * math.sin(w), mischen(HIMMEL, c if r < lang - 1 else WEISS, hell))
            r += 0.6


def kleiner(bild, f):
    x, y = KX, KY
    ohr = 1 if TRAURIG <= f < PLATZT else 0             # hängende Ohren
    bild.rechteck(x - 3, 11, 7, 3, FELL)
    bild.rechteck(x - 4, 13, 9, 1, FELL_H)
    wedel = (0, 1, 2, 1)[(f // 5) % 4] if f >= VOLL else 0
    bild.rechteck(x + 5, 12, 2, 1, FELL)
    bild.rechteck(x + 7, 11 - wedel, 1, 2 + wedel, FELL)
    bild.rechteck(x + 7, 10 - wedel, 2, 1, MAEHNE)
    scheibe(bild, x, y, 4.1, FELL)
    for s in (-1, 1):
        ex = x - 5 if s < 0 else x + 4
        bild.rechteck(ex, y - 4 + 2 * ohr, 2, 2, FELL_H)
        bild.setze(ex + (1 if s < 0 else 0), y - 3 + 2 * ohr, (255, 150, 130))
    if f >= FLAUM:                                      # das erste Büschel
        h = min(2, (f - FLAUM) // 6 + 1)
        bild.rechteck(x - 1, y - 4 - h, 1, h, MAEHNE)
        bild.rechteck(x + 1, y - 4 - h, 1, h, MAEHNE)
        bild.rechteck(x, y - 4 - h, 1, h, (255, 120, 40))
    traurig = TRAURIG <= f < PLATZT
    zu = f % 58 in (30, 31, 32) or VOLL <= f < WEG and (f // 18) % 3 == 0
    gesicht(bild, x, y, f, blick=-1 if SCHAUT < f < TRAURIG else 0, traurig=traurig, zu=zu, stolz=f >= PLATZT)


def maus(bild, f):
    x = 57
    beugt = VOLL + 8 <= f < WEG - 6 and ((f - VOLL) // 14) % 2
    z, c = gestalt("maeuschen", "steht")
    if beugt:                                           # sie verbeugt sich vor dem König
        for dy, r in enumerate([".........", "...aa....", "..bbbbb..", ".bbbbcbba", "abbbbbb.."]):
            bild.figur(x - 5, 9 + dy, [r], c, spiegeln=True)
    else:
        hop = 1 if f >= FLAUM and (f // 6) % 2 else 0
        bild.figur(x - 4, 14 - len(z) - hop, z, c, spiegeln=True)


def extra(bild, f, leer):
    grosser(bild, f)
    if STEIGT <= f < PLATZT:                            # die größte Rakete steigt genau hinter ihm auf
        h = round(13 - 14 * (f - STEIGT) / (PLATZT - STEIGT))
        for k, c in enumerate((WEISS, (255, 200, 60), (190, 100, 20))):
            if 0 <= h + k < 14:
                bild.setze(KX, h + k, c)
    maehne(bild, f)
    kleiner(bild, f)
    maus(bild, f)


bilder = szene("kammer", [], [eff("herz", FLAUM + 14, 28, 47, 4)], ende=ENDE, hinten=hinten, extra=extra)

"""Der kleine Koala möchte im Schnee etwas umarmen, doch die Tanne pikst, die Laterne ist rutschig und der Schneemann viel zu kalt. Da nimmt ihn das Kind auf den Arm, und er schläft an seiner Schulter ein."""
import math

from szene import eff, szene
from _buehne import draussen, weich
from _figurinen import kind, schlaf
from _form import mal, tannenbaum
from _raffen import gerafft
from _stell import zu

NAME = "koalabaum"
TITEL = "Der Koala sucht etwas zum Umarmen"
MODELL = "Opus 5.6"

HIMMEL = (20, 32, 108)
KOALA = ["gg...gg", "gpgggpg", ".ggggg.", ".kgngk.", ".ggngg.", "..ggg..", ".gwwwg.", ".gg.gg."]
UMARMT = ["gg..gg.", "gpggpg.", ".ggggg.", ".gkggnn", ".ggggnn", ".gggggg", ".ggg...", ".gggggg"]
KF = {"g": (176, 184, 214), "p": (255, 170, 200), "k": (24, 20, 46), "n": (60, 44, 84), "w": (246, 246, 255)}
MANN = ["...kkkk...", "...kkkk...", "..kkkkkk..", "...wwww...", "...wbwb...", "...wwwoo..", "..rrrrrr..", "..wwwwww..", ".wwwwwwww.", ".wwwwwwww.", ".wwwwwwww.", "..wwwwww.."]
MF = {"k": (70, 60, 130), "w": (250, 252, 255), "b": (20, 16, 40), "o": (255, 140, 40), "r": (235, 45, 60)}
TANNE_X, LAMPE_X, MANN_X, KIND_X = 14, 28, 43, 56
A, PIKST, B, RUTSCHT, C, KALT, D, ARM, SCHLAEFT, ENDE = 18, 32, 52, 64, 98, 112, 142, 164, 184, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    tannenbaum(bild, TANNE_X, 3, 12)
    # Laterne mit warmem Licht
    bild.rechteck(LAMPE_X, 4, 1, 10, (150, 160, 205))
    bild.rechteck(LAMPE_X - 1, 13, 3, 1, (150, 160, 205))
    bild.rechteck(LAMPE_X - 1, 1, 3, 3, (255, 225, 110))
    bild.rechteck(LAMPE_X - 1, 0, 3, 1, (150, 160, 205))
    mal(bild, MANN_X, 13, MANN, MF)


def koala(bild, x, y, f, z=KOALA, links=False, geht=False, zu_=False):
    z = list(z)
    if zu_ or zu(f, 49, 20):
        z[3] = z[3].replace("k", "g")
    if geht and (f // 4) % 2:
        y -= 1
    mal(bild, x, y, z, KF, links)


def extra(bild, f, leer):
    halten = f >= ARM
    # das Kind kommt am Ende dazu
    kx = KIND_X + 14 * (1 - weich(f, C + 6, C + 28))
    if f >= C + 6:
        kind(bild, kx, 13, f, links=True, geht=f < C + 28, froh=halten and f < SCHLAEFT)
    if f < A:
        koala(bild, -5 + 12 * f / A, 13, f, geht=True)
    elif f < PIKST:                                     # umarmt die Tanne
        koala(bild, 7 + 1 * weich(f, A, A + 6), 13, f, UMARMT)
    elif f < PIKST + 8:                                 # au!
        u = f - PIKST
        koala(bild, 8 - 2 * math.sin(u * math.pi / 8), 13 - 3 * math.sin(u * math.pi / 8), f)
    elif f < B:                                         # läuft vor der Tanne vorbei zur Laterne
        koala(bild, 8 + 16 * weich(f, PIKST + 8, B), 13, f, geht=True)
    elif f < RUTSCHT:                                   # klettert hoch …
        koala(bild, 25, 13 - 5 * weich(f, B, RUTSCHT), f, UMARMT)
    elif f < RUTSCHT + 22:                              # … und rutscht wieder herunter
        koala(bild, 25, 8 + 5 * weich(f, RUTSCHT + 4, RUTSCHT + 20), f, UMARMT)
    elif f < C:
        koala(bild, 25 + 10.5 * weich(f, RUTSCHT + 22, C), 13, f, geht=True)
    elif f < KALT + 14:                                 # der Schneemann ist zu kalt: er bibbert blau
        z = f >= KALT and (f // 2) % 2
        koala(bild, 35.5 + (1 if z else 0), 13, f, UMARMT)
        if f >= KALT:
            for k in range(3):
                bild.setze(31 - (f // 3 + k) % 2, 6 + 2 * k, (150, 220, 255))
    elif f < D:                                         # traurig weiter, am Schneemann vorbei
        koala(bild, 35.5 + 14.5 * weich(f, KALT + 14, D), 13, f, geht=True)
    elif f < ARM:                                       # schaut hinauf zum Kind
        koala(bild, 50, 13, f)
    else:                                               # und hinauf auf den Arm
        p = weich(f, ARM, ARM + 8)
        koala(bild, 50 + 1.5 * p, 13 - 3 * p, f, UMARMT, zu_=f >= SCHLAEFT)
        bild.rechteck(round(kx) - 6, 11, 4, 1, (50, 130, 245))
        bild.setze(round(kx) - 7, 11, (245, 200, 165))
        if f >= SCHLAEFT:
            schlaf(bild, f, 59, 4)


bilder = gerafft(szene("kammer", [], [eff("ausruf", PIKST, 12, 5, 0), eff("frage", RUTSCHT + 22, 10, 33, 0), eff("herz", ARM + 8, 24, 58, 3)], ende=ENDE, hinten=hinten, extra=extra), 226)

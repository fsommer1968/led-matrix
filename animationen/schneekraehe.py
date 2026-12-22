"""Drei Krähen stibitzen dem Schneemann erst den Hut, dann die Möhre und zuletzt den Schal, traurig schaut er ihnen nach. Doch auf dem Hügel haben sie sich damit eine riesige Schneekrähe gebaut, und zum Dank bringen sie dem Schneemann eine Feder für den Kopf."""
import math

from szene import szene
from _beiwerk import herz
from _buehne import huepft, weich
from _form import mal, oval
from _raffen import gerafft
from _schwenk import Blick, flaeche

NAME = "schneekraehe"
TITEL = "Die Schneekrähe"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCH_D = (104, 168, 236), (240, 246, 255), (160, 184, 232)
W, KANTE, KOHLE, MOEHRE, ROT, HUT = (255, 255, 255), (196, 212, 246), (24, 18, 50), (255, 130, 20), (230, 30, 60), (96, 50, 140)
KR, KR_H = (44, 34, 84), (92, 80, 160)
FLUG = (["..kk......", "..kkk.....", "...kkkkk..", "kkkkkkkwkg", ".kkhhkkk.."], ["..........", ".....kkk..", "kkkkkkkwkg", ".kkhhhkk..", "...kkk....", "..kkk....."])
SITZT = ["...kkk.", "...kwkg", "..kkkk.", ".kkhkk.", "kkhhk..", "k..g.g."]
KF = {"k": KR, "h": KR_H, "w": (255, 255, 255), "g": (255, 190, 60), "o": KOHLE}
SX, BX = 15, 86                                         # Schneemann, Schneekrähe
RAUB = (16, 48, 80)                                     # Hut, Möhre, Schal
HIN, STAUNT, BRINGT, DA, ENDE = 118, 146, 184, 208, 254


def hinten(bild, f, leer):
    flaeche(leer, HIMMEL)
    bild.rechteck(0, 0, 64, 16, HIMMEL)


def hut(b, x, y):
    """Zylinder, unterste Zeile y."""
    x, y = round(x), round(y)
    b.rechteck(x - 3, y, 7, 1, HUT)
    b.rechteck(x - 2, y - 3, 5, 3, HUT)
    b.rechteck(x - 2, y - 1, 5, 1, (255, 215, 60))


def moehre(b, x, y, links=False):
    b.rechteck(round(x), round(y), 4, 1, MOEHRE)


def schal(b, x, y):
    x, y = round(x), round(y)
    b.rechteck(x - 3, y, 7, 1, ROT)
    b.rechteck(x + 2, y + 1, 2, 2, ROT)


def feder(b, x, y):
    """Prächtige blaue Feder, der Kiel steht bei (x, y)."""
    x, y = round(x), round(y)
    for k, (dx, br, c) in enumerate(((0, 1, (255, 215, 60)), (0, 2, (50, 80, 235)), (0, 3, (40, 60, 210)), (1, 2, (170, 60, 230)))):
        b.rechteck(x + dx, y - k, br, 1, c)


def schneemann(b, f):
    x = SX
    oval(b, x, 10.5, 4.5, 3, KANTE)
    oval(b, x, 10.2, 4.2, 2.8, W)
    oval(b, x, 5.5, 3, 2.6, W)
    traurig = RAUB[0] + 10 < f < DA
    if not (f % 50 in (8, 9, 10)):
        b.setze(x - 1, 5, KOHLE)
        b.setze(x + 2, 5, KOHLE)
    if traurig:
        b.rechteck(x, 7, 2, 1, KOHLE)
        b.setze(x - 1, 8, KOHLE)
        b.setze(x + 2, 8, KOHLE)
    else:
        b.setze(x - 1, 7, KOHLE)
        b.setze(x + 2, 7, KOHLE)
        b.rechteck(x, 8, 2, 1, KOHLE)
    if f < RAUB[0]:
        hut(b, x, 3)
    if f < RAUB[1]:
        moehre(b, x + 1, 6)
    if f < RAUB[2]:
        schal(b, x, 9)
    if f >= DA:
        feder(b, x, 3)


def schneekraehe(b, f):
    """Riesige Krähe aus Schnee mit Hut, Möhrenschnabel und Schal."""
    x = BX
    for k in range(5):                                  # Schwanz links
        b.rechteck(x - 13 + k, 9 - k // 2, 3, 2, W)
    oval(b, x - 3, 9.4, 7.5, 4, KANTE)
    oval(b, x - 3, 9, 7.3, 3.8, W)
    oval(b, x + 4, 6, 3.6, 3, W)
    for k in range(6):                                  # Flügel
        b.rechteck(x - 8 + k, 8 + k // 3, 1, 3 - k // 3, KANTE)
    b.setze(x + 5, 5, KOHLE)
    b.rechteck(x + 8, 6, 4, 1, MOEHRE)
    b.rechteck(x + 8, 7, 2, 1, MOEHRE)
    b.rechteck(x + 1, 9, 7, 1, ROT)
    b.rechteck(x + 2, 10, 2, 2, ROT)
    hut(b, x + 4, 3)


def kraehe(b, x, y, f, links=False, n=0):
    schlag = (f // 4 + n) % 2
    mal(b, x, y + (1 if schlag else 0), FLUG[schlag], KF, links)


def extra(bild, f, leer):
    blick = 48 * weich(f, HIN, STAUNT - 4) - 48 * weich(f, BRINGT - 2, BRINGT + 22)
    b = Blick(bild, blick)
    for x in range(round(blick) - 1, round(blick) + 66):    # Wiese, zum Hügel hin ansteigend
        b.setze(x, 13, SCHNEE)
        b.setze(x, 14, SCHNEE)
        b.setze(x, 15, SCH_D)
    for x0, y in ((34, 2), (66, 4)):                    # Wölkchen
        b.rechteck(x0, y, 8, 2, (206, 226, 252))
        b.rechteck(x0 + 2, y - 1, 4, 1, (206, 226, 252))
    schneemann(b, f)
    schneekraehe(b, f)
    # die drei Räuberinnen
    beute = ((SX, -0.5), (SX + 4, 3.5), (SX + 1, 6))
    for n, t in enumerate(RAUB):
        u = f - t
        if -16 <= u < 0:                                # kommt von rechts geflogen
            p = 1 + u / 16
            x0, y0 = beute[n]
            kraehe(b, 58 + (x0 + 7 - 58) * p, 5 + (y0 + 4 - 5) * p, f, True, n)
        elif 0 <= u < 34:                               # und davon mit der Beute
            x = beute[n][0] + 7 + 1.9 * u
            y = max(5, beute[n][1] + 4 + 3 * math.sin(u * 0.1) - 0.06 * u)
            if n == 0:
                hut(b, x + 5, y + 4)
            elif n == 1:
                moehre(b, x + 5, y - 1 + 1)
            else:
                schal(b, x + 6, y)
            kraehe(b, x, y, f, False, n)
    # auf dem Hügel hüpfen sie stolz um ihr Werk
    if HIN <= f < BRINGT + 30:
        for n, x in enumerate((64, 104, 111)):
            if n == 0 and f >= BRINGT - 8:
                continue
            mal(b, x, 12 - huepft(f + 5 * n, 2, 9), SITZT, KF, links=n > 0)
    if BRINGT - 8 <= f < DA:                            # eine bringt zum Dank die Feder
        p = weich(f, BRINGT - 8, DA)
        x, y = 64 + (SX + 8 - 64) * p, 8 - 3 * math.sin(math.pi * p) - 3 * p
        feder(b, x - 7, y + 1)
        kraehe(b, x, y, f, True)
    elif DA <= f:                                       # und setzt sich daneben
        p = weich(f, DA, DA + 16)
        x, y = SX + 8 + 11 * p, 5 + 7 * p
        if p < 1:
            kraehe(b, x, y, f, True)
        else:
            mal(b, x, 12 - huepft(f, 2, 9), SITZT, KF, links=True)
        if f >= DA + 12:
            herz(b, 26, 1 + (f // 12) % 2, (230, 20, 70))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 216)

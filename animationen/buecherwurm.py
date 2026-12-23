"""Drei dicke Bücher stehen nebeneinander, eines mit einem Schiff, eines mit einer Burg und eines mit einer Rakete, da frisst sich der grüne Bücherwurm ins erste hinein und kommt mit einem Piratenhut wieder heraus. Aus dem zweiten kommt er mit einer Krone, und aus dem dritten schießt er im Raumhelm auf einer Rakete heraus und fliegt davon."""
import math

from szene import szene
from _buehne import weich
from _form import mal
from _pfad import pfad
from _raffen import gerafft
from _sammelsurium import mond
from _schwenk import Blick
from _stell import zu

NAME = "buecherwurm"
TITEL = "Der Bücherwurm"
MODELL = "Opus 5.6"

WAND, BRETT, BRETT_D = (52, 58, 140), (220, 140, 86), (150, 86, 56)
GRUEN, GRUEN_D, BLASS = (120, 224, 80), (70, 170, 60), (255, 255, 255)
BUECHER = ((16, (40, 130, 235), (20, 80, 170)), (56, (225, 60, 80), (160, 30, 60)), (96, (130, 70, 220), (84, 40, 160)))
BREIT = 18
SCHIFF = ["....w....", "....ww...", "....www..", "....wwww.", "....w....", "bbbbbbbbb", ".bbbbbbb."]
BURG = ["g.g...g.g", "ggg.g.ggg", "ggggggggg", "gkggggkgg", "ggggkgggg", "gggkkkggg", "gggkkkggg"]
RAKETE = ["....r....", "...rrr...", "...www...", "...wcw...", "...www...", "..rwwwr..", "...yoy..."]
IF = {"w": (255, 255, 255), "b": (190, 104, 50), "g": (255, 214, 120), "k": (120, 30, 60), "r": (255, 90, 90), "c": (90, 210, 255), "y": (255, 220, 70), "o": (255, 140, 40)}
BILDER = (SCHIFF, BURG, RAKETE)
REIN1, RAUS1, STOLZ1, REIN2, RAUS2, STOLZ2, REIN3, START, ENDE = 20, 46, 56, 78, 102, 112, 134, 164, 254
Y = 12                                                  # unterste Zeile des Wurms


def spalte(f, punkte):
    """Ort auf einem Weg aus (Bild, x)."""
    return pfad(f, [(t, x, 0) for t, x in punkte])[0]


def kopfort(f):
    return spalte(f, ((0, -8), (REIN1, 14), (RAUS1, 34), (STOLZ1, 45), (REIN2 - 6, 45), (REIN2, 54), (RAUS2, 74), (STOLZ2, 85), (REIN3 - 6, 85), (REIN3, 94), (START, 104)))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, BRETT)
        b.rechteck(0, 15, 64, 1, BRETT_D)


def buch(b, x, y, k, f, wackelt):
    x0, farbe, dunkel = BUECHER[k]
    x0 += (f // 2) % 2 if wackelt else 0
    b.rechteck(x0, 1, BREIT, 13, farbe)
    b.rechteck(x0, 1, 2, 13, dunkel)
    b.rechteck(x0 + 2, 1, BREIT - 2, 1, (255, 246, 220))   # die Seiten schauen oben heraus
    b.rechteck(x0 + BREIT - 1, 2, 1, 12, dunkel)
    mal(b, x0 + 10, 9, BILDER[k], IF)


def loch(b, x):
    b.rechteck(x, Y - 3, 1, 4, (24, 16, 60))


def hut(b, x, y, art):
    if art == 1:                                        # Piratenhut
        mal(b, x + 0.5, y, ["..kkk..", ".kkwkk.", "kkwkwkk", "ww...ww"][:3], {"k": (26, 18, 40), "w": (255, 255, 255)})
        b.rechteck(x - 3, y + 1, 7, 1, (255, 200, 60))
    elif art == 2:
        mal(b, x + 0.5, y + 1, ["y.y.y", "yyyyy", "yryby"], {"y": (255, 215, 50), "r": (255, 70, 110), "b": (90, 170, 255)})


def kopf(b, x, y, f, art, zu_=False):
    """Kopf 5×5, blickt nach rechts, unterste Zeile y."""
    x, y = round(x), round(y)
    b.rechteck(x - 2, y - 4, 5, 5, GRUEN)
    b.rechteck(x - 2, y, 5, 1, GRUEN_D)
    if zu_ or zu(f, 48, 6):
        b.rechteck(x, y - 3, 2, 1, GRUEN_D)
    else:
        b.rechteck(x, y - 4, 2, 2, BLASS)
        b.setze(x + 1, y - 3, (20, 20, 50))
    b.rechteck(x + 1, y - 1, 2, 1, (190, 50, 80))
    if art == 3:                                        # der runde Raumhelm
        mal(b, x + 0.5, y + 1, ["..wwwww..", ".w.....w.", "w.......w", "w.......w", "w.......w", "w.......w", ".w.....w.", "..wwwww.."], {"w": (235, 240, 255)})
    elif art:
        hut(b, x, y - 6, art)


def extra(bild, f, leer):
    kx = kopfort(f)
    blick = spalte(f, ((0, 0), (REIN1 + 4, 0), (RAUS1, 18), (REIN2 + 4, 20), (RAUS2, 58), (REIN3 + 6, 60), (START - 4, 84)))
    if f >= START:                                      # der Blick fliegt mit durch den Sternenhimmel
        blick = 84 + 175 * ((f - START) / (ENDE - START)) ** 1.35
    b = Blick(bild, blick)
    if blick > 54:                                      # hier endet das Regal
        b.rechteck(118, 0, 260, 16, WAND)
    for k in range(34):
        x, y = 119 + (k * 37) % 230, (k * 7) % 15
        b.setze(x, y, (200, 206, 255) if k % 3 else (255, 230, 140))
    mond(b, 238, 6, 5, f, blick=-1, mund="froh")
    art = 0 if f < REIN1 + 8 else 1 if f < REIN2 + 8 else 2 if f < REIN3 + 8 else 3
    if f < START:
        for k in range(1, 17):                          # der Leib ringelt sich
            x = round(kx) - 2 - k
            y = Y - round(0.8 * abs(math.sin(k * 0.45 - f * 0.25)))
            b.rechteck(x, y - 2, 1, 3, GRUEN if (k // 2) % 3 else (180, 244, 110))
        kopf(b, kx, Y, f, art)
    if f >= START:                                      # mit der Rakete davon
        x = round(108 + (blick - 84) + 12 * weich(f, START, START + 26))
        y = 11 - round(1.2 + 1.2 * math.sin((f - START) * 0.09 - 1.5))
        for q in range(12):                             # Feuerschweif
            if (f + q) % 4:
                b.rechteck(x - 9 - q, y + (1 if q > 5 else 0), 1, 2 if q < 6 else 1, ((255, 240, 140), (255, 190, 60), (255, 110, 50))[min(2, q // 4)])
        b.rechteck(x - 7, y - 1, 14, 4, (240, 244, 255))
        b.rechteck(x + 7, y, 2, 2, (255, 70, 80))
        b.rechteck(x - 8, y - 2, 3, 1, (255, 70, 80))
        b.rechteck(x - 8, y + 3, 3, 1, (255, 70, 80))
        b.rechteck(x + 4, y, 2, 2, (90, 200, 255))
        kopf(b, x - 1, y - 3, f, 3)
    for k, (t0, t1) in enumerate(((REIN1, RAUS1), (REIN2, RAUS2), (REIN3, START))):
        buch(b, 0, 0, k, f, t0 + 4 <= f < t1 - 4 or k == 2 and START - 14 <= f < START)
        x0 = BUECHER[k][0]
        if f >= t0 - 2:                                 # das Loch links und rechts
            loch(b, x0)
        if f >= t1 - 2:
            loch(b, x0 + BREIT - 1)
        if t0 - 2 <= f < t0 + 12:                       # Papierschnipsel fliegen
            for q in range(5):
                u = (f + 3 * q) % 8
                b.setze(x0 - 1 - u * 0.8, Y - 4 - q + u * u * 0.12, (255, 250, 230))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

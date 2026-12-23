"""Der Hase steht vor der tiefen Schlucht, und drüben wartet die warme Hütte, doch seine Skier sind viel zu kurz, da streicht er sie mit dem Skiwachs ein, und sie wachsen, noch ein Strich, und sie wachsen weiter, bis die Spitzen drüben auf dem Schnee liegen. Stolz will er losgehen, da laufen schon die Mäuse über seine Skier hinüber, und er schnallt sie ab und spaziert hinterher."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import huepft, weich
from _figurinen import hase
from _gestalten import maus
from _manege import funkeln, herzen
from _raffen import gerafft

NAME = "skiwachs"
TITEL = "Das Skiwachs"
MODELL = "Opus 5.6"

HIMMEL, BERG, SCHLUCHT = (54, 116, 220), (84, 146, 236), (36, 40, 120)
SCHNEE, FELS, FELS_D = (240, 246, 255), (110, 120, 200), (76, 84, 164)
SKI, SKI_H = (255, 70, 60), (255, 190, 90)
TOPF, WACHS = (50, 190, 90), (190, 255, 130)
B = 9                                                   # Zeile des Schneebodens
L, R = 21, 43                                           # Rand der Schlucht links und rechts
SIEHT, STRICHE, STOLZ, MAEUSE, AB, DRUEBEN, FEST, ENDE = 6, (30, 54, 78, 102), 124, 136, 186, 220, 228, 254
LAENGEN = (0, 8, 19, 30, 38)                            # so weit reicht die Spitze vor den Hasen
HX = 10


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        for x in range(64):                             # ferne Berge
            y = round(5 + 2.2 * math.sin(x * 0.21) + 1.2 * math.sin(x * 0.5 + 1))
            b.rechteck(x, y, 1, B - y, BERG)
        b.rechteck(L, B, R - L, 7, SCHLUCHT)
        b.rechteck(L, 14, R - L, 2, (70, 150, 230))     # unten fließt ein Bach
        for x0, x1 in ((0, L), (R, 64)):
            b.rechteck(x0, B, x1 - x0, 7, FELS)
            b.rechteck(x0, B, x1 - x0, 2, SCHNEE)
        b.rechteck(L - 2, B + 2, 2, 5, FELS_D)
        b.rechteck(R, B + 2, 2, 5, FELS_D)
        # die Hütte
        b.rechteck(60, 0, 2, 3, (170, 80, 80))
        b.rechteck(54, 4, 9, 5, (190, 100, 70))
        for k, w in enumerate((3, 7, 11)):
            b.rechteck(58 - w // 2, 1 + k, w, 1, SCHNEE)
        b.rechteck(56, 5, 3, 2, (255, 225, 110))
        b.rechteck(60, 5, 2, 4, (110, 50, 60))


def spitze(f):
    """So weit reichen die Skier gerade."""
    x = HX + LAENGEN[0]
    for k, t in enumerate(STRICHE):
        x += (LAENGEN[k + 1] - LAENGEN[k]) * weich(f, t + 10, t + 20)
    return x


def extra(bild, f, leer):
    if f > MAEUSE + 44:                                 # sie sitzen schon im Warmen
        bild.rechteck(56, 6 - (f // 8) % 2, 3, 1 + (f // 8) % 2, (150, 150, 190))
        bild.setze(58, 6 - (f // 8) % 2, (18, 12, 34))
    for k in range(3):                                  # Rauch aus dem Schornstein
        u = (f + 12 * k) % 36
        if u < 26 and u > 3:
            bild.setze(62 + u // 14, 1 - u // 14, (250, 250, 255))
    vorn = round(spitze(f))
    # die Skier
    bild.rechteck(HX - 6, B - 1, vorn - HX + 8, 1, SKI)
    bild.rechteck(HX - 6, B - 1, 2, 1, SKI_H)
    bild.setze(vorn + 2, B - 2, SKI)
    for t in STRICHE:                                   # frisch gestrichen glänzen sie
        if t <= f < t + 22:
            u = f - t
            bild.rechteck(HX + 3, B - 1, max(1, min(vorn - HX, u // 2)), 1, WACHS)
            if u > 9:
                funkeln(bild, f, vorn, B - 4, (255, 255, 200), 3)
    # der Topf mit dem Wachs
    bild.rechteck(1, B - 3, 4, 3, TOPF)
    bild.rechteck(1, B - 3, 4, 1, WACHS)
    # der Hase
    streicht = next((t for t in STRICHE if t <= f < t + 18), None)
    if f < AB:
        hoch = huepft(f, 1, 8) if STOLZ <= f < MAEUSE else 0
        hase(bild, HX, B - 2 - hoch, f, froh=STOLZ <= f < MAEUSE)
        if streicht is not None:                        # der Pinsel
            s = round(2 * math.sin((f - streicht) * 0.7))
            bild.linie(HX + 4, B - 4, HX + 6 + s, B - 3, (255, 220, 150))
            bild.setze(HX + 6 + s, B - 2, WACHS)
    else:                                               # er spaziert über seine eigenen Skier
        x = HX + (49 - HX) * weich(f, AB + 6, DRUEBEN)
        auf = 1 if x < 47 else 0
        hoch = huepft(f, 1, 9) if FEST <= f < 246 else 0
        hase(bild, x, B - 1 - auf - hoch, f, geht=AB + 6 <= f < DRUEBEN, froh=f >= FEST)
    if SIEHT + 4 <= f < STRICHE[0] - 4:                 # er träumt von der Hütte
        herzen(bild, f, SIEHT + 4, ((16, 3),), farbe=(255, 70, 110))
    # die Mäuse huschen aus ihrem Loch über die Brücke in die Hütte
    if f < MAEUSE + 34:
        if f >= MAEUSE - 8:
            bild.rechteck(16, B, 4, 1, (60, 50, 130))
    for n in range(3):
        t = MAEUSE + 12 * n
        if t <= f < t + 40:
            u = f - t
            x = 18 + max(0, u - 5) * 1.15
            y = B - 2 + max(0, 5 - u) if x < 46 else B - 1
            if x < 59:
                if u < 5:
                    maus(bild, 18, B + 3 - u, f + 7 * n)
                    bild.rechteck(14, B, 7, 4, SCHNEE)
                    bild.rechteck(14, B + 2, 7, 3, FELS)
                    bild.rechteck(16, B, 4, 1, (60, 50, 130))
                    bild.rechteck(13, B - 1, 9, 1, SKI)
                else:
                    maus(bild, x, y - (f // 3 + n) % 2, f + 7 * n)
    if MAEUSE + 6 <= f < MAEUSE + 26:
        ausruf(bild, HX - 5, 0)
    if f >= FEST:
        herzen(bild, f, FEST, ((43, 3),), farbe=(255, 70, 110))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

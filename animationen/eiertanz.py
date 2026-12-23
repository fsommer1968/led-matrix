"""Zwischen dem kleinen Bären und dem Honigtopf liegen lauter Eier auf dem Boden, da tanzt er auf Zehenspitzen hinüber, mit einem Hüpfer über das erste, mit einer Drehung über das zweite, und auf dem dritten wackelt er bedenklich. Kein einziges geht kaputt, erst als er am Topf schleckt, knacken sie alle zugleich, und drei Küken tanzen ihm den Eiertanz nach."""
import math

from szene import szene
from _figurinen import bogen
from _form import mal
from _raffen import gerafft
from _sammelsurium import BAERCHEN, BCF
from _stell import zimmer, zu

NAME = "eiertanz"
TITEL = "Der Eiertanz"
MODELL = "Opus 5.6"

WAND = (92, 62, 150)
KUEKEN = [".yyy.", "ykyky", "yyoyy", "yyyyy", ".yyy.", ".o.o."]
KF = {"y": (255, 222, 60), "k": (30, 16, 40), "o": (255, 130, 30), "w": (255, 250, 240), "s": (222, 206, 220)}
EI = [".ww.", "wwww", "wwww", "wwss", ".ss."]
EIER = (12, 25, 38)
TOPF = ["yyyyyyy", ".ttttt.", "tthtttt", "ttttttd", "tttttdd", ".ttttd."]
TF = {"y": (255, 200, 40), "t": (70, 170, 255), "h": (200, 232, 255), "d": (40, 110, 210)}
# Weg des Bären: (Bild, x, y); dazwischen Hüpfer
S1, S2, S3, AB, DA, KNACK, TANZ, ENDE = 24, 58, 92, 128, 146, 172, 188, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (240, 200, 90), (180, 130, 60))
    for b in (bild, leer):
        for x in range(1, 64, 5):
            b.setze(x + (x // 5) % 2, 13, (240, 200, 90))


def schmal(zeilen, breit):
    """Figur waagerecht auf breit Spalten zusammengedrückt, so sieht eine Drehung aus."""
    n = max(map(len, zeilen))
    return ["".join(z.ljust(n, ".")[min(n - 1, int((c + 0.5) * n / breit))] for c in range(breit)) for z in zeilen]


def baer(b, x, y, f, dreh=None, schreck=False, froh=False):
    z = list(BAERCHEN)
    if schreck:
        z[3], z[4] = "bbnnnbb", ".bkkkb."
    if froh and (f // 9) % 2 or zu(f, 52, 14):
        z[2] = "bobbbob"
    if dreh is not None:
        w = (7, 5, 3, 5)[dreh % 4]
        if dreh % 8 in (3, 4, 5):                       # von hinten: kein Gesicht
            z[2], z[3], z[5] = "bbbbbbb", "bbbbbbb", ".bbbbb."
        z = schmal(z, w)
    mal(b, x + 0.5, y, z, BCF)


def kueken(b, x, y, f, k, dreh=None):
    z = list(KUEKEN)
    if zu(f, 40, 7 * k):
        z[1] = "yyyyy"
    if dreh is not None:
        if dreh % 8 in (3, 4, 5):
            z[1], z[2] = "yyyyy", "yyyyy"
        z = schmal(z, (5, 5, 3, 5)[dreh % 4])
    mal(b, x + 0.5, y, z, KF)


def extra(bild, f, leer):
    mal(bild, 57.5, 13, TOPF, TF)
    # die Eier, sie wackeln bei jedem Sprung, dann schlüpft es
    for k, x in enumerate(EIER):
        if f < KNACK:
            dx = 0
            t = (S1 + 10, S2 + 14, S3 + 10)[k]
            if k < 2 and t <= f < t + 8:
                dx = (0, 1, 0, -1)[(f - t) // 2 % 4]
            if k == 2 and S3 + 10 <= f < AB:
                dx = round(0.9 * math.sin((f - S3) * 0.5))
            if f >= KNACK - 12:
                dx = (f // 2 + k) % 2
            mal(bild, x + dx, 13, EI, KF)
            if f >= KNACK - 8:
                for q in range(4):
                    bild.setze(x - 2 + q + dx, 11 - (q + k) % 2, (110, 80, 140))
        else:
            u = f - KNACK
            tanzt = f >= TANZ
            phase = (f - TANZ) % 33
            hoch, dreh = 0, None
            if tanzt:                                   # erst hüpfen, dann drehen, dann wackeln – wie der Bär
                if phase < 11:
                    hoch = round(3 * math.sin(math.pi * phase / 11))
                elif phase < 22:
                    dreh = (phase - 11) * 8 // 11
                else:
                    x = x + round(1.2 * math.sin((phase - 22) * 0.9))
            kueken(bild, x, 13 - hoch - (round(2 * math.sin(math.pi * u / 8)) if u < 8 else 0), f, k, dreh)
            x = EIER[k]
            weit = min(4, 1 + u // 2)
            for s in (-1, 1):                           # die Schalen liegen daneben
                sx = x + s * weit - (1 if s < 0 else 0)
                bild.rechteck(sx if s > 0 else sx, 13, 1, 1, KF["w"])
                bild.rechteck(sx + s, 12, 1, 2, KF["w"])
    # der Bär tanzt hinüber
    dreh, schreck = None, False
    if f < S1:
        x, y = 4, 13
        if f > 10:
            y -= (f // 4) % 2
    elif f < S1 + 12:
        x, y = bogen((f - S1) / 12, 4, 13, 18, 13, 6)
    elif f < S2:
        x, y = 18, 13 - ((f // 4) % 2 if f > S2 - 14 else 0)
    elif f < S2 + 16:                                   # mit einer Drehung über das zweite
        x, y = bogen((f - S2) / 16, 18, 13, 31, 13, 6)
        dreh = (f - S2) // 2
    elif f < S3:
        x, y = 31, 13 - ((f // 4) % 2 if f > S3 - 10 else 0)
    elif f < S3 + 10:
        x, y = bogen((f - S3) / 10, 31, 13, 38, 8, 2)
    elif f < AB:                                        # auf dem dritten wackelt er bedenklich
        x, y = 38 + round(1.6 * math.sin((f - S3) * 0.5)), 8
        schreck = True
    elif f < AB + 12:
        x, y = bogen((f - AB) / 12, 38, 8, 47, 13, 1)
    else:
        x, y = 47, 13
    baer(bild, x, y, f, dreh, schreck, froh=f > DA)
    if DA <= f < KNACK or f > TANZ + 30:                # er schleckt am Honig
        w = (f // 6) % 2
        bild.rechteck(51, 8 - w, 3, 2, BCF["b"])
        bild.rechteck(54, 7 - w, 1, 2, (255, 200, 40))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

"""Drei Mäuse sitzen hoch oben auf dem Ast und trauen sich nicht hinunter, da schweben große Schneeflocken vorbei, jede greift sich eine und segelt wie am Fallschirm zu Boden. Dann versucht es der dicke Bär, und zurück bleibt ein tiefes Loch im Schnee."""
import math

from szene import eff, szene
from _buehne import draussen, weich
from _gestalten import BAER, BF, huepft, maus, wurf
from _stell import platzer

NAME = "flockenschirme"
TITEL = "Die Flockenschirme"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN = (30, 62, 158), (232, 238, 252), (130, 148, 204)
STAMM, STAMM_D, NADEL = (190, 116, 58), (140, 80, 38), (20, 140, 70)
FLOCKE = ["w..w..w", ".w.w.w.", "wwwwwww", ".w.w.w.", "w..w..w"]
SCHAL = [(255, 60, 70), (255, 215, 60), (80, 230, 120)]
AST = [16, 10, 4]                                       # Plätze auf dem Ast
ZIEL = [58, 48, 38]                                     # Landeplätze
GREIFT = [40, 62, 84]
BX = 26                                                 # hier schlägt der Bär ein
SCHATTEN_DA, FAELLT, BUMS, SCHAUT, LACHT, ENDE = 140, 154, 167, 183, 200, 246
SINKT = 44


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL, schnee=SCHNEE, schatten=SCHNEE, boden=13)
    for b in (bild, leer):
        b.rechteck(0, 15, 64, 1, SCHATTEN)
        b.rechteck(0, 0, 3, 13, STAMM)                  # Stamm und Ast mit Schnee
        b.rechteck(0, 0, 1, 13, STAMM_D)
        b.rechteck(3, 6, 18, 1, STAMM)
        b.rechteck(3, 5, 17, 1, SCHNEE)
        for x in (6, 11, 16):                           # Tannennadeln
            b.rechteck(x, 7, 3, 1, NADEL)
            b.rechteck(x + 1, 8, 1, 1, NADEL)


def flocke(bild, x, y):
    bild.figur(round(x) - 3, round(y) - 2, FLOCKE, {"w": (255, 255, 255)})


def bahn(f, n):
    """Mitte der Flocke n: erst schwebt sie allein herein, dann trägt sie die Maus."""
    t = GREIFT[n]
    u = f - t
    if u < 0:
        p = (u + 26) / 26
        return AST[n] + 24 + (1 - p) * 10 + 2 * math.sin(p * 5), -6 + 7 * p
    p = min(1, u / SINKT)
    x0 = AST[n] + 24
    return x0 + (ZIEL[n] - x0) * p + 2.4 * math.sin(p * 9.42) * (1 - p * 0.3), 1 + 4 * p


def maeuse(bild, f):
    for n in range(3):
        t = GREIFT[n]
        if t - 26 <= f < t + SINKT:
            x, y = bahn(f, n)
            flocke(bild, x, y)
        if f < t - 8:                                   # sie bibbern und schauen hinunter
            maus(bild, AST[n] + (1 if (f + 3 * n) % 16 < 8 and (f // 2) % 2 else 0), 4, f, schal=SCHAL[n], versatz=9 * n)
        elif f < t:                                     # hopp, zur Flocke
            zx, zy = bahn(t, n)
            mx, my = wurf((f - t + 8) / 8, AST[n], 4, zx, zy + 7, 1)
            maus(bild, mx, max(5, my), f, schal=SCHAL[n])
        elif f < t + SINKT:
            x, y = bahn(f, n)
            maus(bild, x, y + 7, f, schal=SCHAL[n])
        else:
            hoch = huepft(f, 2, 9, 4 * n) if f < t + SINKT + 20 or f >= LACHT else 0
            maus(bild, ZIEL[n], 12 - hoch, f, links=f >= SCHATTEN_DA, schal=SCHAL[n], versatz=9 * n)


def baer(bild, f):
    if SCHATTEN_DA <= f < BUMS:                         # ein Schatten wächst auf dem Schnee
        p = weich(f, SCHATTEN_DA, FAELLT + 4)
        bild.rechteck(BX - round(6 * p), 13, 2 * round(6 * p) + 1, 1, (120, 136, 196))
    if FAELLT <= f < BUMS:                              # und da kommt er schon
        y = -1 + 15 * ((f - FAELLT) / (BUMS - FAELLT)) ** 1.15
        z = list(BAER)
        z[6] = "..bbbkkkbbb.."
        bild.figur(BX - 6, round(y) - 11, z, BF)
        for s in (-1, 1):                               # die Arme hoch
            bild.rechteck(BX + s * 8 - (s < 0), round(y) - 10, 2, 4, BF["b"])
    if f >= BUMS:
        bild.rechteck(BX - 8, 13, 17, 3, (60, 84, 168)) # das tiefe Loch
        bild.rechteck(BX - 9, 12, 2, 1, SCHNEE)
        bild.rechteck(BX + 8, 12, 2, 1, SCHNEE)
    if f >= SCHAUT:                                     # nur noch der Kopf schaut heraus
        p = weich(f, SCHAUT, SCHAUT + 10)
        oben = 16 - round(8 * p) - (1 if f >= LACHT and (f // 9) % 2 else 0)
        z = list(BAER[:8])
        if f % 50 in (4, 5, 6) or f >= LACHT and (f // 9) % 2:
            z[3] = z[3].replace("k", "o")
        for dy, r in enumerate(z):
            if oben + dy < 16:
                bild.figur(BX - 6, oben + dy, [r], BF)
        bild.rechteck(BX - 3, oben + 1, 7, 1, (255, 255, 255))    # Schnee auf dem Kopf
    if f >= BUMS + 6:                                   # seine Flocke kommt erst jetzt an
        p = min(1, (f - BUMS - 6) / 40)
        y = -4 + 14 * p
        if p < 1:
            flocke(bild, BX + 3 * math.sin(p * 9), y)
        elif f >= LACHT + 6:
            pass


def extra(bild, f, leer):
    maeuse(bild, f)
    baer(bild, f)
    platzer(bild, f, BUMS, BX, 11, SCHNEE, 11, 12)
    platzer(bild, f, BUMS + 1, BX, 12, (255, 255, 255), 7, 10)
    platzer(bild, f, BUMS + 46, BX, 10, (255, 255, 255), 5, 9)


bilder = szene("kammer", [], [eff("ausruf", SCHATTEN_DA + 4, 14, 52, 1), eff("herz", LACHT + 14, 28, 43, 4)], ende=ENDE, hinten=hinten, extra=extra)

"""Der Vogel Strauß erschrickt vor der Maus und steckt den Kopf in den Schnee. Unter dem Schnee wandert ein Buckel immer weiter, bis der Kopf genau hinter der Maus wieder herauskommt und diesmal beide erschrecken."""
import math

from szene import eff, gestalt, szene
from _buehne import weich

NAME = "strausskopf"
TITEL = "Der Straußenkopf"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN, TIEF = (64, 130, 220), (240, 245, 255), (175, 195, 238), (130, 155, 215)
FEDER, FEDER_H, WEISS, HAUT, HAUT_D, SCHNABEL, AUGE = (36, 32, 56), (80, 74, 110), (255, 255, 255), (255, 175, 165), (225, 125, 125), (255, 150, 40), (16, 14, 30)
BODEN = 12                                              # Oberkante des Schnees
LEIB = ["...kkkkkk....", ".kkkkhkkkkk..", "wkkhkkkkhkkk.", "wwkkkkhkkkkk.", "wkkhkkkkkkk..", "..kkkkkkkk..."]
LX, LY = 4, 3                                           # der Leib, linke obere Ecke
ANSATZ, LOCH, MAUS, HERAUS = (15, 5), 25, 42, 53        # Halsansatz, Schneeloch, Platz der Maus, hier kommt der Kopf heraus
KOMMT, SIEHT, STECKT, DRIN, WANDERT, UNTER, DAHINTER, TIPPT, SCHRECK, LACHT, ENDE = 20, 56, 66, 78, 88, 122, 138, 164, 170, 194, 248


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, BODEN, HIMMEL)
        b.rechteck(0, BODEN, 64, 1, SCHNEE)
        b.rechteck(0, BODEN + 1, 64, 1, SCHATTEN)
        b.rechteck(0, BODEN + 2, 64, 2, TIEF)


def kopf(bild, x, y, rechts, augen="auf"):
    """Kopf mit Schnabel; (x, y) = Mitte des Kopfes."""
    s = 1 if rechts else -1
    bild.rechteck(x - 1, y - 1, 3, 3, HAUT)
    bild.rechteck(x - 1, y - 2, 3, 1, HAUT_D)
    bild.rechteck(x + (2 if s > 0 else -4), y, 3, 1, SCHNABEL)
    bild.rechteck(x + (2 if s > 0 else -3), y + 1, 2, 1, SCHNABEL)
    if augen == "auf":
        bild.rechteck(x - (0 if s > 0 else 1), y - 1, 2, 2, WEISS)
        bild.setze(x + (1 if s > 0 else -1), y, AUGE)
    elif augen == "gross":
        bild.rechteck(x - 1, y - 2, 3, 3, WEISS)
        bild.setze(x + (1 if s > 0 else -1) * 0, y - 1, AUGE)
    else:
        bild.rechteck(x - (0 if s > 0 else 1), y, 2, 1, AUGE)


def hals(bild, x0, y0, x1, y1, bauch=0.0):
    """Hals als Bogen vom Ansatz zum Kopf."""
    n = 24
    for k in range(n + 1):
        p = k / n
        x = x0 + (x1 - x0) * p + bauch * math.sin(math.pi * p)
        y = y0 + (y1 - y0) * p
        bild.rechteck(round(x), round(y), 2, 1 if abs(y1 - y0) > abs(x1 - x0) else 2, HAUT)


def strauss(bild, f):
    zittert = (f // 2) % 2 if SIEHT <= f < STECKT or DRIN <= f < DRIN + 12 else 0
    x = LX + zittert
    for bx in (x + 4, x + 8):                           # Beine
        bild.rechteck(bx, LY + 6, 1, 3, HAUT)
        bild.rechteck(bx, 12 - 1, 2, 1, HAUT_D)
    ax, ay = ANSATZ[0] + zittert, ANSATZ[1]
    if f < STECKT:
        kx, ky = 20, 2 + (1 if (f // 14) % 2 and f < SIEHT else 0)
        hals(bild, ax, ay, kx - 1, ky + 1)
        bild.figur(x, LY, LEIB, {"k": FEDER, "h": FEDER_H, "w": WEISS})
        kopf(bild, kx + zittert, ky, True, "gross" if f >= SIEHT else "zu" if f % 40 in (8, 9, 10) else "auf")
        return
    p = weich(f, STECKT, DRIN)
    kx, ky = 20 + (LOCH - 20) * p, 2 + (BODEN - 1) * p
    hals(bild, ax, ay, round(kx) - 1, min(BODEN, round(ky)), 3 * p)
    bild.figur(x, LY, LEIB, {"k": FEDER, "h": FEDER_H, "w": WEISS})
    if ky < BODEN - 1:
        kopf(bild, round(kx), round(ky), True, "gross")
    bild.rechteck(LOCH - 3, BODEN, 7, 1, TIEF)          # das Loch im Schnee
    bild.rechteck(LOCH - 4, BODEN - 1, 2, 1, SCHNEE)
    bild.rechteck(LOCH + 3, BODEN - 1, 2, 1, SCHNEE)
    for r in range(BODEN + 1, 16):
        bild.rechteck(0, r, 64, 1, SCHATTEN if r == BODEN + 1 else TIEF)


def buckel_x(f):
    return LOCH + 4 + (HERAUS - LOCH - 4) * min(1, max(0, (f - WANDERT) / (DAHINTER - WANDERT)))


def buckel(bild, f):
    if not WANDERT <= f < DAHINTER + 4:
        return
    x = round(buckel_x(f))
    bild.rechteck(x - 4, BODEN - 1, 9, 1, SCHNEE)
    bild.rechteck(x - 2, BODEN - 2, 5, 1, SCHNEE)
    bild.rechteck(x - 2, BODEN - 1, 4, 1, SCHATTEN)


def maus(bild, f):
    if f < KOMMT:
        return
    if f < SIEHT - 4:
        x, geht = 68 - (68 - MAUS) * (f - KOMMT) / (SIEHT - 4 - KOMMT), True
    else:
        x, geht = MAUS, False
    y = BODEN - 1
    if WANDERT <= f < DAHINTER + 4:                     # der Buckel hebt sie an
        d = abs(buckel_x(f) - x)
        y -= 2 if d < 4 else 1 if d < 6 else 0
    if SCHRECK <= f < SCHRECK + 14:                     # ein Satz in die Luft
        y -= round(5 * math.sin(math.pi * (f - SCHRECK) / 14))
    if f >= LACHT and (f // 6) % 2:
        y -= 1
    z, c = gestalt("maeuschen", "geht" if geht else "steht", (f // 4) % 2 if geht else 0)
    nach_rechts = f >= TIPPT
    bild.figur(round(x) - 4, y - len(z) + 1, z, c, spiegeln=not nach_rechts)


def zweiter_kopf(bild, f):
    if f < DAHINTER:
        return
    h = 8 * weich(f, DAHINTER, DAHINTER + 14)
    if SCHRECK <= f < SCHRECK + 14:
        h -= 0 if (f // 2) % 2 else 1
    y = round(BODEN + 1 - h)
    tippt = -1 if TIPPT - 8 <= f < TIPPT and (f // 3) % 2 else 0
    x = HERAUS + tippt
    bild.rechteck(HERAUS - 3, BODEN, 7, 1, TIEF)
    if y < BODEN:
        bild.rechteck(HERAUS - 1, y + 1, 2, BODEN - y, HAUT)
        kopf(bild, x, y, False, "gross" if SCHRECK <= f < LACHT else "zu" if f >= LACHT and (f // 12) % 2 else "auf")
    bild.rechteck(HERAUS - 4, BODEN - 1, 2, 1, SCHNEE)
    bild.rechteck(HERAUS + 3, BODEN - 1, 2, 1, SCHNEE)


def extra(bild, f, leer):
    strauss(bild, f)
    buckel(bild, f)
    zweiter_kopf(bild, f)
    maus(bild, f)


bilder = szene("kammer", [], [eff("ausruf", SIEHT, 10, 27, 1), eff("frage", UNTER - 6, 18, 36, 0), eff("ausruf", SCHRECK, 16, 48, 0), eff("ausruf", SCHRECK, 16, 60, 0), eff("herz", LACHT + 8, 26, 47, 4)], ende=ENDE, hinten=hinten, extra=extra)

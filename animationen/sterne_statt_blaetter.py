"""Der große Baum hat im Frühling rosa Blüten und im Sommer grüne Blätter und im Herbst rote, dann bläst der Wind sie alle fort. Nun ist es Winter und Nacht, und er steht ganz kahl im Schnee. Da kommen die Sterne vom Himmel herunter und setzen sich auf seine Zweige, und so schön war er noch nie."""
import math

from szene import szene
from _form import anteil, strich
from _gestalten import huepft, maus
from _kramkiste import winternacht
from _krimskrams import himmelsfarbe, wegpunkt
from _raffen import gerafft

NAME = "sterne_statt_blaetter"
TITEL = "Sterne statt Blätter"
MODELL = "Opus 5.6"

NACHT, SCHNEE, SCHATTEN = (14, 22, 84), (238, 242, 255), (150, 168, 226)
WIESE, WIESE_O = (70, 180, 90), (190, 160, 80)
AST, AST_W = (150, 92, 66), (176, 132, 120)
M = 34
SOMMER, HERBST, WIND, WINTER, STERNE_AB, ALLE, ENDE = 44, 82, 116, 158, 186, 244, 300
#       Äste als Linienzüge, dazu die Enden, an denen etwas wächst
AESTE = (((M, 13), (M, 6), (M, 2)), ((M, 9), (M - 6, 6), (M - 13, 5)), ((M, 8), (M + 7, 5), (M + 14, 4)), ((M, 7), (M - 5, 3), (M - 8, 1)),
         ((M, 6), (M + 4, 2), (M + 8, 1)), ((M - 6, 6), (M - 10, 9), (M - 14, 9)), ((M + 7, 5), (M + 11, 8), (M + 15, 8)))
ORTE = ((-14, 5), (-11, 3), (-8, 1), (-5, 3), (-3, 1), (0, 1), (3, 2), (6, 1), (9, 2), (12, 3), (15, 4), (-15, 9), (-11, 8), (-8, 6), (-4, 5), (4, 4), (8, 5),
        (12, 7), (16, 8), (-1, 4), (10, 9), (-6, 8), (5, 7))
HIMMEL = ((4, 3), (10, 6), (14, 2), (8, 1), (3, 8), (57, 2), (62, 7), (53, 6), (58, 11), (51, 1), (16, 9), (62, 2), (1, 5), (17, 5), (55, 9), (20, 1),
          (61, 12), (52, 12), (6, 5), (59, 5), (13, 8), (18, 12), (56, 6))
GROSS = (0, 3, 5, 8, 9, 10, 15, 16, 17)                 # diese funkeln schon am Himmel als kleine Kreuze


def tupfen(b, x, y, farbe, gross=True):
    """Ein Büschel Blüten oder Blätter: 3 breit und 2 hoch."""
    b.rechteck(x - 1, y, 3, 1, farbe)
    if gross:
        b.rechteck(x - 1 + (x + y) % 2, y - 1, 2, 1, farbe)


def extra(bild, f, leer):
    winternacht(leer, leer, [HIMMEL[k] for k in GROSS], NACHT)
    if f < WIND + 20:
        himmel = himmelsfarbe(((120, 190, 250), (90, 176, 255), (90, 176, 255), (222, 170, 130)), anteil(f, 20, HERBST + 24))
    else:
        himmel = himmelsfarbe(((222, 170, 130), (120, 110, 160), NACHT), anteil(f, WIND + 20, WINTER))
    boden = WIESE if f < HERBST else himmelsfarbe((WIESE, WIESE_O, WIESE_O, SCHNEE), anteil(f, HERBST, WINTER - 4))
    bild.rechteck(0, 0, 64, 14, himmel)
    bild.rechteck(0, 14, 64, 1, boden)
    bild.rechteck(0, 15, 64, 1, SCHATTEN if f >= WINTER - 4 else tuple(v * 3 // 4 for v in boden))
    winter = f >= WINTER - 10
    ast = AST_W if winter else AST
    for a in AESTE:
        strich(bild, a, ast)
    bild.rechteck(M - 1, 9, 3, 5, ast)
    bild.rechteck(M - 2, 13, 5, 1, ast)
    # Blüten, Blätter, Herbstlaub
    for k, (dx, y) in enumerate(ORTE):
        x = M + dx
        if f < WIND + (k * 7) % 24:
            c = (255, 160, 200) if f < SOMMER + (k * 5) % 14 else (60, 190, 80) if f < HERBST + (k * 5) % 14 else ((240, 90, 50), (250, 160, 50), (220, 60, 60))[k % 3]
            wippt = 1 if WIND <= f and (f // 3) % 2 else 0
            tupfen(bild, x + wippt, y, c)
        else:                                           # der Wind bläst das Laub nach rechts fort
            u = f - WIND - (k * 7) % 24
            bx, by = x + 1.7 * u, y + 0.09 * u + 1.2 * math.sin(u * 0.5 + k)
            if bx < 66:
                bild.rechteck(round(bx), round(by), 2, 1, ((240, 90, 50), (250, 160, 50), (220, 60, 60))[k % 3])
    if WIND <= f < WIND + 26:
        for k, y in enumerate((2, 6, 11)):
            x = (f * 3 + 25 * k) % 84 - 12
            if x + 6 < M - 17 or x > M + 17:
                bild.rechteck(x, y, 6, 1, (250, 226, 200))
    # die Sterne kommen vom Himmel und setzen sich auf die Zweige
    if f >= WINTER - 6:
        for k, (dx, y) in enumerate(ORTE):
            t = STERNE_AB + (k * 5) % 23 * 1.7
            p = wegpunkt(f, ((t, 0), (t + 20, 1)))
            hx, hy = HIMMEL[k]
            x, yy = hx + (M + dx - hx) * p, hy + (y - hy) * p - 2 * math.sin(math.pi * p)
            x, yy = round(x), max(0, round(yy))
            an = (f // 12 + k) % 4
            gold = (255, 206, 70) if p > 0 else (196, 156, 70)
            if p > 0 or k in GROSS:                     # unterwegs und auf dem Baum leuchten sie groß und golden
                for ex, ey in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    if an or ex:
                        bild.setze(x + ex, yy + ey, gold)
            bild.setze(x, yy, (255, 252, 220))
    # die Maus kommt und staunt
    if f >= WINTER + 6:
        x = wegpunkt(f, ((WINTER + 6, -6), (STERNE_AB + 6, 7)))
        maus(bild, x, 13 - (huepft(f, 2, 9) if f >= ALLE else 0), f, schal=(255, 70, 100))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 214)

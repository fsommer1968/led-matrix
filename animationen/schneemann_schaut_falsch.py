"""Rechts platzt das Feuerwerk, doch der Schneemann schaut nach links und sieht nichts davon, denn er kann sich nicht umdrehen. Er hört es nur knallen und ist ganz traurig. Da klettert die Maus auf seine Schulter und schiebt ihm die Möhrennase herum, der ganze Kopf dreht sich mit, und nun strahlt er."""
import math

from szene import szene
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _kramkiste import winternacht
from _raffen import gerafft
from _setzkasten import herzchen
from _strahlen import strahlen

NAME = "schneemann_schaut_falsch"
TITEL = "Der Schneemann schaut in die falsche Richtung"
MODELL = "Opus 5.6"

HIMMEL = (14, 22, 84)
WEISS, SCHATTEN, HUT, BAND, NASE, ROT, AST = (250, 252, 255), (180, 198, 244), (122, 80, 216), (255, 196, 60), (255, 130, 30), (236, 60, 90), (150, 92, 70)
M = 29                                                  # der Schneemann
KNALL = ((10, 50, 4, (255, 90, 120)), (32, 58, 6, (110, 220, 255)), (54, 48, 6, (255, 214, 60)), (78, 57, 4, (130, 236, 130)), (102, 49, 5, (255, 130, 220)),
         (126, 58, 6, (255, 150, 60)), (150, 50, 4, (110, 220, 255)), (172, 57, 5, (255, 90, 120)), (192, 48, 5, (255, 214, 60)), (212, 58, 4, (130, 236, 130)), (232, 50, 5, (255, 130, 220)))
KOMMT, HOCH, OBEN, SCHIEBT, HERUM, FROH, ENDE = 70, 100, 114, 124, 160, 168, 262


def schneemann(b, dreh, f, laune, schielt=0):
    """dreh von -1 (schaut nach links) bis 1 (nach rechts); schielt = 1: die Augen wandern nach rechts, der Kopf kann nicht mit."""
    for y, h in ((9, 4), (10, 5), (11, 5), (12, 5), (13, 4)):
        b.rechteck(M - h, y, 2 * h + 1, 1, WEISS)
        b.rechteck(M + h - 1, y, 2, 1, SCHATTEN)
    b.setze(M + round(2 * dreh), 11, (90, 80, 160))
    b.setze(M + round(2 * dreh), 13, (90, 80, 160))
    for s in (-1, 1):                                   # zwei Äste sind die Arme
        b.rechteck(M + s * 9 - 4, 9, 9, 1, AST)
        b.setze(M + s * 13, 8, AST)
    b.rechteck(M - 4, 9, 9, 1, WEISS)
    for y, h in ((4, 3), (5, 4), (6, 4), (7, 4), (8, 3)):
        b.rechteck(M - h, y, 2 * h + 1, 1, WEISS)
    b.rechteck(M - 4, 3, 9, 1, HUT)
    b.rechteck(M - 2, 2, 5, 1, BAND)
    b.rechteck(M - 2, 1, 5, 1, HUT)
    a = M + round(2 * dreh)
    lid = f % 50 in (20, 21, 22) or laune == "froh" and (f // 9) % 2
    for d in (-1, 1):
        x = a + schielt + d * (1 if abs(dreh) > 0.5 else 2)
        if lid:
            b.setze(x, 6, (110, 110, 190))
        else:
            b.rechteck(x, 5, 1, 2, (40, 60, 160))
    lang = 1 + round(4 * abs(dreh))                     # von vorn sieht man die Möhre nur als Punkt
    for q in range(lang):
        b.setze(a + (q + 1 if dreh > 0.2 else -q - 1 if dreh < -0.2 else 0), 7, NASE)
    if laune == "traurig":
        b.rechteck(a - 1, 8, 3, 1, (110, 110, 190))
    else:
        b.rechteck(a - 1, 8, 3, 1, ROT)


def hinten(bild, f, leer):
    winternacht(bild, leer, ((3, 4),))


def extra(bild, f, leer):
    for t, x, y, c in KNALL:
        strahlen(bild, f, t, x, y, ((255, 250, 210), c), 5, HIMMEL, 26)
    bild.rechteck(0, 14, 64, 1, (238, 242, 255))
    froh = f >= FROH
    dreh = wegpunkt(f, ((SCHIEBT, -1), (HERUM, 1)))
    knallt = any(t + 4 <= f < t + 20 for t, *_ in KNALL)
    schneemann(bild, dreh, f, "froh" if froh else "traurig", 1 if knallt and f < KOMMT + 10 else 0)
    # die Maus klettert auf seine Schulter
    if f < HOCH:
        x, y = wegpunkt(f, ((KOMMT, -6), (HOCH - 4, 13))), 13
        hop = (f // 3) % 2 if f < HOCH - 4 else 0
    elif f < OBEN:
        p = (f - HOCH) / (OBEN - HOCH)
        x, y, hop = 13 + 5 * p, 13 - 5 * p - 3 * math.sin(math.pi * p), 0
    elif f < FROH + 6:
        x, y, hop = wegpunkt(f, ((SCHIEBT, 18), (SCHIEBT + 18, 21))), 8, (f // 3) % 2 if SCHIEBT <= f < HERUM else 0
    else:
        p = min(1, (f - FROH - 6) / 10)
        x, y, hop = 21 - 9 * p, 8 + 5 * p - 6 * p * (1 - p), huepft(f, 1, 9) if p >= 1 else 0
    if f >= KOMMT:
        maus(bild, x, round(y) - hop, f, schal=(255, 214, 60))
    if froh and f > FROH + 24:
        herzchen(bild, 10, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

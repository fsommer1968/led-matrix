"""Zwei Marshmallows plumpsen in die große Tasse Kakao und werden zu einem kleinen Schneemann, der sich wohlig wie in der Badewanne zurücklehnt. Dabei schmilzt er selig dahin, bis nur noch ein Lächeln im Schaum schwimmt."""
import math

from szene import eff, szene
from _buehne import weich

NAME = "marshmallowmann"
TITEL = "Der Marshmallowmann"
MODELL = "Opus 5.6"

WAND, TISCH = (40, 26, 96), (150, 80, 60)
TASSE, TASSE_H, PUNKT, KAKAO, KAKAO_H = (30, 130, 200), (120, 205, 255), (255, 255, 255), (120, 52, 16), (175, 90, 40)
WEISS, SCHATTEN, AUGE, WANGE, MUND, MOEHRE, DAMPF = (255, 250, 245), (215, 200, 225), (50, 20, 40), (255, 150, 165), (190, 40, 70), (255, 120, 0), (110, 100, 170)
L, R, RAND = 13, 48, 9                                  # Tasse: linke und rechte Kante, Zeile des Kakaos
MX = 30
EINS, DRIN1, ZWEI, DRIN2, WACH, LEHNT, SCHMILZT, WEG, ENDE = 18, 32, 50, 64, 78, 92, 138, 188, 244


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 15, WAND)
        b.rechteck(0, 15, 64, 1, TISCH)
        b.rechteck(L, RAND - 1, R - L + 1, 1, TASSE_H)  # hinterer Rand
        b.rechteck(L + 1, RAND, R - L - 1, 2, KAKAO)
        b.rechteck(L, RAND, 1, 2, TASSE_H)
        b.rechteck(R, RAND, 1, 2, TASSE_H)
    for n, x in enumerate((17, 43, 47)):
        v = (f + 13 * n) % 40
        if v < 26:
            bild.rechteck(x + (1 if (v // 8) % 2 else 0), RAND - 3 - v // 5, 1, 2, DAMPF)


def tasse_vorn(bild):
    bild.rechteck(L, RAND + 2, R - L + 1, 1, TASSE_H)
    bild.rechteck(L, RAND + 3, R - L + 1, 3, TASSE)
    bild.rechteck(L + 1, 15, R - L - 1, 1, TASSE)
    for x in range(L + 4, R - 2, 8):
        bild.rechteck(x, RAND + 4, 2, 1, PUNKT)
    bild.rechteck(R + 1, RAND + 2, 4, 1, TASSE)         # Henkel
    bild.rechteck(R + 4, RAND + 2, 1, 4, TASSE)
    bild.rechteck(R + 1, RAND + 5, 4, 1, TASSE)


def klotz(bild, x, y, b, h, schatten=True):
    """Ein Marshmallow, unten Mitte bei (x, y), mit runden Ecken."""
    for k in range(h):
        rund = 1 if h > 2 and k in (0, h - 1) else 0
        bild.rechteck(x - b // 2 + rund, y - k, b - 2 * rund, 1, SCHATTEN if schatten and k == 0 else WEISS)
    if schatten:
        bild.rechteck(x - b // 2 + b - 1, y - h + 2, 1, max(0, h - 2), SCHATTEN)


def spritzer(bild, f, t):
    u = f - t
    if 0 <= u < 14:
        for s in (-1, 1):
            for k in range(4):
                bild.setze(MX + s * (5 + 2 * k + u * 0.4), RAND - 1 - (4 - k) * u * 0.28 + u * u * 0.075, KAKAO_H)


def gesicht(bild, x, y, selig):
    """x, y = linke obere Ecke des 11 breiten Kopfes."""
    for ax in (x + 1, x + 7):
        if selig:                                       # zufrieden geschlossene Augen
            bild.setze(ax, y + 2, AUGE)
            bild.setze(ax + 1, y + 1, AUGE)
            bild.setze(ax + 2, y + 2, AUGE)
        else:
            bild.rechteck(ax + 1, y + 1, 1, 2, AUGE)
    bild.rechteck(x + 5, y + 2, 1, 1, MOEHRE)
    bild.setze(x + 1, y + 4, WANGE)
    bild.setze(x + 9, y + 4, WANGE)
    bild.rechteck(x + 4, y + 4, 3, 1, MUND)


def schaum(bild, f):
    """Der Schaum breitet sich aus; zuletzt schwimmt darin nur noch das Lächeln."""
    p = weich(f, SCHMILZT, WEG + 10)
    b = round(14 + 14 * p)
    if p <= 0:
        return
    bild.rechteck(MX - b // 2, RAND, b, 2, WEISS)
    if p > 0.5:
        bild.rechteck(MX - b // 2 + 2, RAND - 1, b - 4, 1, WEISS)
    if p > 0.85:
        bild.rechteck(MX - b // 2 + 5, RAND - 2, b - 10, 1, WEISS)


def extra(bild, f, leer):
    p = weich(f, SCHMILZT, WEG)
    if f < SCHMILZT:
        if EINS <= f:                                   # der Bauch
            if f < DRIN1:
                y = -1 + (RAND + 1) * ((f - EINS) / (DRIN1 - EINS)) ** 2
            else:
                y = RAND + 1 + (1 if DRIN1 <= f < DRIN1 + 8 or DRIN2 <= f < DRIN2 + 6 else 0)
            klotz(bild, MX, round(y), 14, 5)
        if f >= ZWEI:                                   # der Kopf
            if f < DRIN2:
                y = -1 + 7 * ((f - ZWEI) / (DRIN2 - ZWEI)) ** 2
            else:
                y = 5 + (1 if f < DRIN2 + 6 else 0)
            schraeg = 0
            if WACH <= f < WACH + 10:
                schraeg = (0, 1, 0, -1)[(f // 2) % 4]
            y = round(y)
            klotz(bild, MX + schraeg, y, 11, 6)
            if f >= WACH:
                bild.setze(MX, 7, AUGE)
                gesicht(bild, MX - 5 + schraeg, y - 5, f >= LEHNT + 8)
    else:
        schaum(bild, f)
        if p < 0.9:                                     # Kopf und Bauch werden flacher und breiter
            hoch = round(6 - 3 * p)
            sinkt = round(5 + 5 * p)
            bild.rechteck(MX - 7 - round(3 * p), min(RAND, sinkt + 1), 14 + 2 * round(3 * p), RAND + 2 - min(RAND, sinkt + 1), WEISS)
            klotz(bild, MX, sinkt, 11 + 2 * round(2 * p), max(6, hoch), False)
            gesicht(bild, MX - 5, sinkt - 5, True)
        else:
            gesicht(bild, MX - 5, RAND - 3, True)
    if LEHNT <= f < WEG - 14:                           # die Arme liegen bequem auf dem Rand
        lang = min(7, (f - LEHNT) // 2 + 1)
        for s in (-1, 1):
            x0 = MX + s * 7
            for k in range(lang):
                bild.setze(x0 + s * k - (1 if s > 0 else 0), min(RAND - 1, 7 + k // 3) , WEISS)
    spritzer(bild, f, DRIN1)
    spritzer(bild, f, DRIN2)
    tasse_vorn(bild)


bilder = szene("kammer", [], [eff("note", LEHNT + 10, 24, 46, 4), eff("note", LEHNT + 34, 24, 14, 4), eff("herz", WEG + 14, 28, MX, 3)], ende=ENDE, hinten=hinten, extra=extra)

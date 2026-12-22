"""Maus und Hase pusten in ihre Papiertröten, nur die Schnecke hat keine und schaut traurig. Um Mitternacht holt sie tief Luft, da rollt sich ihr Schneckenhaus aus wie eine riesige Tröte, und den anderen bleibt der Mund offen stehen."""
import math

from szene import eff, szene
from _buehne import draussen, huepft, scheibe, weich
from _figurinen import hase
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import zu
from _strahlen import strahlen

NAME = "schneckentroete"
TITEL = "Die Schneckentröte"
MODELL = "Opus 5.6"

NACHT = (16, 20, 84)
LEIB, LEIB_D, AUGE = (255, 205, 120), (220, 150, 80), (24, 16, 44)
STREIF = ((255, 80, 140), (255, 225, 80))
HX, HY = 12, 7.5                                        # Mitte des Schneckenhauses
MX, SX = 43, 56                                         # Maus und Hase
TRAURIG, ATMET, TROET, DAUER, TROET2, ENDE = 62, 104, 128, 34, 178, 246
PUSTER = ((14, 0), (30, 1), (46, 0), (54, 1))           # wer trötet wann
# Kopf mit Stielaugen: munter, traurig und mit dicken Backen
KOPF = ["ww.ww..", "wa.wa..", ".l..l..", ".l..l..", ".lllll.", "lllllll", "lllllm.", "lllllll"]
TRAUER = [".......", ".......", "ww.ww..", "aw.aw..", ".l..l..", ".lllll.", "lllllm.", "llllllm"]
BLAEST = ["ll.ll..", "aa.aa..", ".l..l..", ".l..l..", ".llllpp", "lllllpp", "llllllm", "lllllll"]


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=NACHT)
    for b in (bild, leer):
        for x, y in ((30, 1), (47, 3)):
            b.setze(x, y, (150, 160, 225))


def rolle(f):
    """0 bis 1: so weit ist das Haus ausgerollt."""
    for t in (TROET, TROET2):
        if t <= f < t + DAUER:
            u = (f - t) / DAUER
            return min(1, u * 3.2) if u < 0.72 else max(0, 1 - (u - 0.72) / 0.28)
    return 0


def spirale(bild, r, dreh):
    """Das Haus als aufgerolltes gestreiftes Papier."""
    for y in range(0, 14):
        for x in range(HX - 7, HX + 8):
            dx, dy = x - HX, y - HY
            d = math.hypot(dx, dy)
            if d > r + 0.2:
                continue
            w = math.atan2(dy, dx) + dreh
            ring = (d + 1.2 - 3 * w / (2 * math.pi)) % 3
            bild.setze(x, y, STREIF[0] if ring < 1.5 else STREIF[1])


def extra(bild, f, leer):
    p = rolle(f)
    traurig = TRAURIG - 10 <= f < ATMET
    luft = weich(f, ATMET, TROET - 2) if f < TROET else weich(f, TROET2 - 12, TROET2) if TROET2 - 12 <= f < TROET2 else 0
    # die Schnecke: Fuß, Haus, Kopf
    bild.rechteck(4, 12, 20, 2, LEIB)
    bild.rechteck(2, 13, 3, 1, LEIB_D)
    r = 5.8 - 2.6 * p + 0.6 * luft
    spirale(bild, r, 5 * p)
    z = list(TRAUER if traurig else BLAEST if p > 0 else KOPF)
    if zu(f, 48) and p == 0:
        z = [q.replace("w", "l").replace("a", "l") for q in z]
    kx = 24 + (1 if p > 0 else 0)
    mal(bild, kx, 13, z, {"l": LEIB, "w": (255, 255, 255), "a": AUGE, "m": (200, 70, 80), "p": (255, 150, 130)})
    if traurig and f > TRAURIG:                         # eine Träne
        u = (f - TRAURIG) % 20
        if u < 14:
            bild.rechteck(26, 9 + u // 4, 1, 2, (130, 210, 255))
    if luft > 0:                                        # sie saugt Luft ein
        for k in range(4):
            q = ((f * 1.3 + 4 * k) % 14) / 14
            bild.rechteck(round(38 - 10 * q), 9 + (k * 2) % 5, 2, 1, (170, 200, 255))
    # die riesige Tröte
    if p > 0:
        lang = round(42 * p)
        for k in range(lang):
            x = HX + k
            c = STREIF[(k // 4) % 2]
            wo = round(0.5 * math.sin(f * 0.8 + k * 0.2)) if p >= 1 else 0
            bild.rechteck(x, 1 + wo, 1, 3, c)
        ex = HX + lang
        scheibe(bild, ex, 2.4, 2.2 if p < 1 else 1.3, STREIF[0])
        bild.setze(ex, 2, STREIF[1])
        if p >= 1:                                      # vorn flattert eine Feder
            for k in range(4):
                bild.setze(ex + 2 + k, 2 - (k // 2) * (1 if (f // 3) % 2 else -1), ((120, 235, 255), (255, 255, 255))[k % 2])
    # Maus und Hase mit ihren kleinen Tröten
    staunt = TROET <= f < TROET + DAUER + 6 or TROET2 <= f < TROET2 + DAUER
    feiert = f >= TROET + DAUER + 6
    for n, x in enumerate((MX, SX)):
        y = 13 - (huepft(f + 5 * n, 2, 7) if feiert and not staunt else 0)
        if n == 0:
            maus(bild, x, y, f, True)
            if staunt:
                bild.rechteck(x - 2, y - 1, 1, 1, (150, 30, 70))
        else:
            hase(bild, x, y, f, True)
            if staunt:
                bild.rechteck(x - 1, y - 2, 2, 2, (150, 30, 70))
        q = 0
        for t, wer in PUSTER:
            if wer == n and t <= f < t + 14:
                q = math.sin(math.pi * (f - t) / 14)
        if feiert and not staunt and (f // 12 + n) % 2:
            q = math.sin(math.pi * (f % 12) / 12)
        lang = round((8 if n == 0 else 6) * q)
        mx, my = x - 4, y - (1 if n == 0 else 3)
        if not staunt:
            c = ((90, 200, 255), (120, 235, 110))[n]
            for k in range(lang + 1):
                bild.setze(mx - k, my, c if (k // 2) % 2 == 0 else (255, 255, 255))
            bild.rechteck(mx - lang - 1, my - 1, 1, 2, c)
    for t, x, y, c in ((0, 33, 8, ((255, 225, 80), (255, 90, 130))), (24, 36, 6, ((110, 230, 255), (255, 255, 255)))):
        strahlen(bild, f, TROET2 + DAUER + t, x, y, c, 5, NACHT, 26)


bilder = gerafft(szene("kammer", [], [eff("note", PUSTER[0][0] + 4, 14, 36, 1), eff("note", PUSTER[1][0] + 4, 14, 49, 1), eff("ausruf", TROET + 8, 18, 42, 5), eff("ausruf", TROET + 8, 18, 60, 5)], ende=ENDE, hinten=hinten, extra=extra), 217)

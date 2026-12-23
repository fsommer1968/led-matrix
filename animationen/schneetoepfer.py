"""Auf der Töpferscheibe dreht sich ein Klumpen Schnee, und unter den Pfoten der Maus wächst er zu einer schlanken Vase. Der neugierige Bär stupst mit der Nase daran, und plumps, ist es wieder ein Klumpen, da setzt sie kurzerhand ihn auf die Scheibe und dreht, bis er lang und schmal ist, und steckt ihm eine Blume auf den Kopf."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import huepft, weich
from _figurinen import bogen
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _sammelsurium import BAERCHEN, BCF, baerchen
from _stell import zimmer

NAME = "schneetoepfer"
TITEL = "Die Maus an der Töpferscheibe"
MODELL = "Opus 5.6"

WAND = (96, 60, 136)
CX = 30
KLUMPEN = (4.4, 5, 4.4, 3, 0, 0, 0, 0, 0)               # halbe Breite je Zeile, von unten
VASE = (2, 3, 4, 4, 3, 2, 1, 1, 2)
# Vase wächst ab, ist fertig, Bär stupst, liegt wieder da
WUCHS = ((14, 46, 62, 70), (80, 108, 122, 130))
AERGER, SPRINGT, SITZT, DREHT, LANG, BLUME, ENDE = 132, 144, 156, 160, 200, 208, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (236, 170, 120), (150, 96, 90))


def scheibe_dreht(b, f, laeuft):
    b.rechteck(CX - 7, 12, 15, 1, (150, 158, 200))
    b.rechteck(CX - 2, 13, 5, 1, (96, 100, 150))
    w = f * 0.45 if laeuft else 0
    for k in range(3):
        a = w + k * 2 * math.pi / 3
        if math.cos(a) > 0:
            b.setze(CX + 7 * math.sin(a), 12, (236, 240, 255))


def form(f):
    """Halbe Breiten der Schneefigur zum Bild f."""
    p = 0
    for a, b, stups, weg in WUCHS:
        p += weich(f, a, b) - weich(f, stups, weg)
    return [k + (v - k) * p for k, v in zip(KLUMPEN, VASE)], p


def baer_lang(b, f, p, dreht):
    """Der Bär auf der Scheibe: p = 0 klein und rund, 1 = lang und schmal; beim Drehen sieht man ihn auch von hinten."""
    vorn = not dreht or (f // 4) % 2 == 0
    z = list(BAERCHEN)
    if not vorn:
        z = [r.replace("k", "b").replace("n", "b").replace("o", "b") for r in z]
    elif f > LANG and (f // 10) % 2 == 0:
        z[2] = "bobbbob"
    if p > 0.5:                                         # schmal: die äußeren Spalten fallen weg, der Rumpf wird länger
        schmal = [".b.b.", "bbbbb", "kbbbk", "bnknb", ".bbb.", ".bob.", ".bob.", ".bob.", ".b.b."]
        if not vorn:
            schmal = [r.replace("k", "b").replace("n", "b").replace("o", "b") for r in schmal]
        elif f > LANG and (f // 10) % 2 == 0:
            schmal[2] = "obbbo"
        z = schmal
    mal(b, CX + 0.5, 11, z, BCF)


def extra(bild, f, leer):
    auf_scheibe = f >= SITZT
    laeuft = f < AERGER or DREHT <= f < LANG
    scheibe_dreht(bild, f, laeuft)
    # der Schnee auf der Scheibe
    if f < SITZT:
        breiten, p = form(f)
        if f >= SPRINGT:                                # wird unter dem Bären platt
            q = weich(f, SITZT - 4, SITZT)
            breiten = [w * (1 - q) for w in breiten]
        for k, w in enumerate(breiten):
            if w <= 0.45:                               # darüber ist noch nichts, sonst schwebte der Rand
                break
            w = round(w)
            bild.rechteck(CX - w, 11 - k, 2 * w + 1, 1, (244, 248, 255))
            if w:
                bild.setze(CX + w, 11 - k, (170, 186, 236))
            a = f * 0.45 + k * 0.5
            if laeuft and math.cos(a) > 0 and w > 1:    # ein Streifen läuft mit herum
                bild.setze(CX + round((w - 0.6) * math.sin(a)), 11 - k, (190, 204, 244))
    # die Maus formt
    formt = any(a <= f < b for a, b, *_ in WUCHS) or DREHT <= f < LANG
    mx = CX - 11 - (0 if formt else 1)
    my = 13
    if f >= BLUME - 8 and f < BLUME + 6:
        my = 13 - round(3 * math.sin(math.pi * (f - BLUME + 8) / 14))
    elif f > BLUME + 10:
        my = 13 - huepft(f, 1, 8)
    maus(bild, mx, my, f, zu_=f > BLUME + 10 and (f // 9) % 2 == 0)
    if formt:
        h = round(1.5 + 1.5 * math.sin(f * 0.3))
        bild.linie(mx + 3, 11, CX - 5, 10 - h, (185, 188, 210))
    # der Bär
    if not auf_scheibe:
        bx, by = 52, 13
        for _, _, stups, weg in WUCHS:
            bx -= 14 * (weich(f, stups - 14, stups) - weich(f, weg + 2, weg + 14))
        if f >= SPRINGT:
            bx, by = bogen((f - SPRINGT) / (SITZT - SPRINGT), 52, 13, CX, 11, 3)
        baerchen(bild, bx, round(by), f, geht=any(s - 14 <= f < s or w + 2 <= f < w + 14 for _, _, s, w in WUCHS), staunt=any(s + 2 <= f < w + 6 for _, _, s, w in WUCHS) or SPRINGT <= f)
    else:
        p = weich(f, DREHT + 8, LANG - 6)
        baer_lang(bild, f, p, DREHT <= f < LANG)
        if f >= BLUME - 8:                              # die Blume
            u = min(1, (f - BLUME + 8) / 12)
            x, y = (mx + 4 + (CX - mx - 4) * u, 9 - 8 * math.sin(u * math.pi / 2)) if u < 1 else (CX, 1)
            x, y = round(x), round(max(1, y))
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                bild.setze(x + dx, y + dy, (255, 110, 170))
            bild.setze(x, y, (255, 230, 90))
    # Schneebröckchen, wenn die Vase zusammenfällt
    for _, _, stups, weg in WUCHS:
        u = f - stups - 2
        if 0 <= u < 12:
            for k in range(3):
                bild.setze(CX - 5 - u * (0.2 + 0.12 * k), 10 - (2 + k) * math.sin(math.pi * u / 12), (255, 255, 255))
        if weg <= f < weg + 14:
            ausruf(bild, CX - 12, 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 255)

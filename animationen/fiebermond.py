"""Der Mond hat Fieber, er ist ganz rot, und das Thermometer in seinem Mund steigt und steigt, da klettert das Kind auf die Leiter und legt ihm einen dicken Schneeball auf die Stirn. Es zischt, er wird wieder gelb und lächelt, und das ganze Tal wird hell."""
import math

from basis import mischen
from szene import eff, szene
from _buehne import huepft, scheibe, weich
from _figurinen import bogen, kind
from _raffen import gerafft
from _stell import zu

NAME = "fiebermond"
TITEL = "Der Fiebermond"
MODELL = "Opus 5.6"

DUNKEL, HELL = (10, 12, 46), (40, 64, 160)
BODEN_D, BODEN_H, SCHATTEN_D, SCHATTEN_H = (60, 72, 130), (236, 242, 255), (34, 42, 90), (150, 168, 225)
FIEBER, GLUT, GELB, GELB_H = (225, 60, 50), (255, 110, 60), (255, 222, 90), (255, 244, 170)
AUGE = (50, 20, 50)
MX, MY, MR = 48, 7, 6.6                                 # der Mond hängt tief über dem Tal
KOMMT, KLETTERT, OBEN, WIRFT, LIEGT, KUEHL, ENDE = 34, 50, 76, 88, 100, 132, 254
LX = 31                                                 # Leiter


def hinten(bild, f, leer):
    p = weich(f, LIEGT + 8, KUEHL + 10)
    for b, q in ((bild, p), (leer, 0)):
        b.rechteck(0, 0, 64, 14, mischen(DUNKEL, HELL, q))
        b.rechteck(0, 14, 64, 1, mischen(BODEN_D, BODEN_H, q))
        b.rechteck(0, 15, 64, 1, mischen(SCHATTEN_D, SCHATTEN_H, q))
        for x0, h in ((3, 5), (11, 3)):                 # zwei kleine Häuser im Tal
            w = mischen((44, 34, 70), (225, 120, 90), q)
            b.rechteck(x0, 14 - h, 6, h, w)
            b.rechteck(x0 - 1, 13 - h, 8, 1, mischen(BODEN_D, BODEN_H, q))
            b.rechteck(x0 + 1, 12 - h, 4, 1, mischen(BODEN_D, BODEN_H, q))
            b.rechteck(x0 + 2, 15 - h, 2, 2, mischen((90, 70, 40), (255, 235, 140), q))


def mond(bild, f):
    heiss = 1 - weich(f, LIEGT + 4, KUEHL)
    puls = 0.5 + 0.5 * math.sin(f * 0.16)
    farbe = mischen(GELB, mischen(FIEBER, GLUT, puls * 0.6), heiss)
    bibbert = (f // 2) % 2 if heiss > 0.6 and (f // 24) % 2 else 0
    cx = MX + bibbert
    scheibe(bild, cx, MY, MR, farbe)
    if heiss < 0.2:
        for x, y in ((-3, -4), (4, 3), (-4, 3)):
            bild.setze(cx + x, MY + y, GELB_H)
    # Augen: müde halb zu, später offen und fröhlich
    for s in (-3, 2):
        if heiss > 0.5:
            bild.rechteck(cx + s, MY, 2, 1, AUGE)
            bild.setze(cx + (s if s < 0 else s + 1), MY - 1 + (0 if s else 0), mischen(farbe, AUGE, 0.5))
        elif f > KUEHL + 30 and (f // 14) % 2:
            bild.setze(cx + s, MY - 1, AUGE)
            bild.setze(cx + s + 1, MY - 1, AUGE)
            bild.setze(cx + (s - 1), MY, AUGE)
            bild.setze(cx + s + 2, MY, AUGE)
        elif zu(f, 38, 12):
            bild.rechteck(cx + s, MY, 2, 1, AUGE)
        else:
            bild.rechteck(cx + s, MY - 1, 2, 2, AUGE)
    if heiss > 0.3:                                     # Thermometer im Mund, die rote Säule steigt
        bild.rechteck(cx - 2, MY + 3, 5, 1, AUGE)
        for k in range(9):
            x, y = cx - 1 - k, MY + 3 + (k + 1) // 4
            bild.setze(x, y, (255, 255, 255))
        voll = round(1 + 7 * weich(f, 8, KLETTERT + 20) * (1 if heiss > 0.9 else heiss))
        for k in range(voll):
            bild.setze(cx - 2 - k, MY + 3 + (k + 2) // 4, (255, 40, 60))
    else:                                               # lächelt
        bild.setze(cx - 3, MY + 2, AUGE)
        bild.rechteck(cx - 2, MY + 3, 5, 1, AUGE)
        bild.setze(cx + 3, MY + 2, AUGE)
        for s in (-5, 4):
            bild.rechteck(cx + s, MY + 1, 2, 1, (255, 150, 90))
    if heiss > 0.6:                                     # Schweißtropfen
        for k in range(2):
            u = (f + 12 * k) % 24
            if u < 12:
                bild.rechteck(cx + (8 if k else 7), 2 + 5 * k + u // 3, 1, 2, (110, 200, 255))
    return cx, heiss


def extra(bild, f, leer):
    cx, heiss = mond(bild, f)
    # der Schneeball liegt auf der Stirn und schmilzt langsam
    if f >= LIEGT:
        r = 3.6 - 1.4 * weich(f, LIEGT, KUEHL + 30)
        for x in range(-5, 6):
            h = round(3.2 * math.sqrt(max(0, 1 - (x / (r + 1.6)) ** 2)) * r / 3.6)
            if h:
                bild.rechteck(cx + x, 3 - h, 1, h, (255, 255, 255))
        if f < KUEHL + 6:                               # es zischt: Dampf links und rechts
            for k in range(4):
                u = (f + 5 * k) % 20
                s = -1 if k % 2 else 1
                bild.rechteck(round(cx + s * (6 + u * 0.35)), round(4 - u * 0.2), 2, 2, mischen((230, 236, 255), HELL, u / 24))
    # Leiter und Kind
    p = weich(f, 4, KOMMT)
    if f >= KOMMT - 6:
        q = weich(f, KOMMT - 6, KOMMT + 6)
        for s in (0, 5):
            bild.rechteck(LX - 2 + s, 14 - round(8 * q), 1, round(8 * q), (240, 170, 80))
        for y in range(7, 14, 2):
            if y > 14 - 8 * q:
                bild.rechteck(LX - 2, y, 6, 1, (240, 170, 80))
    x = -6 + 28 * p
    y = 13
    if f >= KLETTERT:
        x = 22 + (LX + 0.5 - 22) * weich(f, KLETTERT, KLETTERT + 8)
        y = 13 - 5 * weich(f, KLETTERT + 6, OBEN)
    froh = f > KUEHL + 6
    geht = f < KOMMT or KLETTERT <= f < OBEN
    if froh:
        y -= huepft(f, 1, 8)
    kind(bild, x, y, f, geht=geht, froh=froh)
    if f < WIRFT:                                       # trägt den Schneeball über dem Kopf vor sich her
        scheibe(bild, x + 5, y - 6 if f >= OBEN - 6 else y - 4, 1.6, (255, 255, 255))
    elif f < LIEGT:
        bx, by = bogen((f - WIRFT) / (LIEGT - WIRFT), x + 5, y - 6, MX, 1, 1)
        scheibe(bild, bx, by, 1.6 + 0.8 * (f - WIRFT) / (LIEGT - WIRFT), (255, 255, 255))


bilder = gerafft(szene("kammer", [], [eff("ausruf", KOMMT + 2, 12, 22, 0), eff("herz", KUEHL + 20, 26, 38, 4)], ende=ENDE, hinten=hinten, extra=extra), 236)

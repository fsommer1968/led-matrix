"""Der Christbaum ist vorn prächtig geschmückt und sehr stolz, doch als er sich umdreht, ist er hinten ganz kahl, und er wird rot. Da hängt ihm die Maus auch hinten bunte Kugeln an, und er dreht sich vor Freude im Kreis."""
import math

from szene import eff, szene
from _buehne import huepft, weich
from _figurinen import bogen, paket, stern
from _form import STAMM, STUFEN
from _gestalten import maus
from _raffen import gerafft
from _stell import zimmer, zu

NAME = "kehrseite"
TITEL = "Die Kehrseite"
MODELL = "Opus 5.6"

WAND, AUGE, ROT = (44, 40, 118), (14, 18, 40), (255, 80, 90)
CX, OBEN, UNTEN = 34, 2, 12
# Schmuck: (Lage quer von -1 bis 1, oberste Zeile, Farbe); vorn bleibt die Mitte für das Gesicht frei
VORN = ((0.0, 3, (255, 60, 80)), (-0.72, 11, (255, 215, 60)), (-0.24, 11, (255, 60, 80)), (0.24, 11, (90, 190, 255)), (0.72, 11, (255, 130, 220)))
HINTEN = ((0.0, 4, (255, 215, 60)), (-0.5, 7, (255, 60, 80)), (0.5, 6, (90, 190, 255)), (0.0, 9, (255, 130, 220)), (-0.68, 11, (255, 215, 60)), (0.6, 11, (255, 60, 80)))
GRUEN_, GRUEN_H, KETTE = (20, 140, 64), (96, 208, 116), (255, 225, 90)
DREHT, ZURUECK, NOCHMAL, WURF, TANZ, ENDE = 58, 92, 124, 138, 204, 252


def winkel(f):
    """0 = von vorn, π = von hinten."""
    return math.pi * (weich(f, DREHT, DREHT + 14) - weich(f, ZURUECK, ZURUECK + 14) + weich(f, NOCHMAL, NOCHMAL + 14)) + 5 * math.pi * weich(f, TANZ, TANZ + 38)


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, boden=(150, 84, 44), dunkel=(90, 46, 26))
    for b in (bild, leer):
        b.rechteck(3, 2, 9, 7, (226, 160, 86))          # Fenster
        b.rechteck(4, 3, 7, 5, (12, 18, 70))
        b.rechteck(7, 3, 1, 5, (226, 160, 86))
        paket(b, 52, 13, 7, 5, (230, 50, 70), (255, 220, 90))
        paket(b, 59, 13, 5, 4, (60, 150, 240), (255, 255, 255))


def halb(y):
    return STUFEN[min(len(STUFEN) - 1, y - OBEN)]


def baum(bild, f, hoch, rot):
    w = winkel(f)
    c = math.cos(w)
    vorn = c >= 0
    b = abs(c)
    oben = OBEN - hoch
    bild.rechteck(CX - 1, UNTEN + 1 - hoch, 3, 1, STAMM)
    if b < 0.15:                                        # genau von der Kante: schmaler Streifen
        b = 0.15
    for y in range(OBEN + 1, UNTEN + 1):
        h = round(halb(y) * b) if halb(y) else 0
        bild.rechteck(CX - h, y - hoch, 2 * h + 1, 1, GRUEN_)
        if vorn and y == 6:                             # Lichterkette
            bild.rechteck(CX - h, y - hoch, 2 * h + 1, 1, KETTE)
    bild.rechteck(CX - round(2 * b), oben, 2 * round(2 * b) + 1, 1, (255, 215, 60))
    bild.setze(CX, oben - 1, (255, 215, 60))            # Spitze
    if vorn:
        g = round(4 * b)
        bild.rechteck(CX - g, 7 - hoch, 2 * g + 1, 4, GRUEN_H)  # helles Gesicht
    for n, (q, y, farbe) in enumerate(VORN if vorn else HINTEN):
        if vorn or f >= WURF + 10 * n + 9:
            an = (f // 8 + n) % 5 == 0 and (vorn or f > TANZ)
            x = CX + round((q if vorn else -q) * halb(y + 1) * b)
            bild.rechteck(x - (1 if b > 0.6 and q < 0 else 0), y - hoch, 2 if b > 0.6 and q else 1, 2, (255, 255, 230) if an else farbe)
    if vorn and b > 0.5:
        stolz = f < DREHT or f >= TANZ + 34
        for s in (-1, 1):
            x = CX + s * round(3 * b)
            if stolz:                                   # zufrieden geschlossene Augen
                bild.setze(x, 7 - hoch, AUGE)
                bild.setze(x - 1, 8 - hoch, AUGE)
                bild.setze(x + 1, 8 - hoch, AUGE)
            elif not zu(f, 45):
                bild.rechteck(x, 7 - hoch, 1, 2, AUGE)
            if rot:
                bild.rechteck(x - (1 if s < 0 else 0), 9 - hoch, 2, 2, ROT)
        bild.rechteck(CX - 1, 9 - hoch, 3, 1, (150, 20, 50))
        if stolz:
            bild.setze(CX, 10 - hoch, (150, 20, 50))


def extra(bild, f, leer):
    tanzt = TANZ <= f
    rot = ZURUECK + 8 <= f < NOCHMAL + 6
    hoch = huepft(f, 1, 8) if tanzt or f < 40 and (f // 16) % 2 else 0
    baum(bild, f, hoch, rot)
    # die Maus schaut von links zu
    p = weich(f, 20, 48)
    wirft = WURF <= f < WURF + 60
    x = -5 + 21 * p
    y = 13 - ((f // 3) % 2 if 0 < p < 1 else huepft(f, 2, 7) if tanzt else 1 if wirft and (f - WURF) % 10 < 4 else 0)
    maus(bild, x, y, f)
    for n, (q, zy, farbe) in enumerate(HINTEN):         # Kugeln fliegen auf die kahle Seite
        t = WURF + 10 * n
        if t <= f < t + 9:
            bx, by = bogen((f - t) / 9, 19, 10, CX - round(q * halb(zy)), zy, 2)
            bild.rechteck(round(bx), round(max(0, by)), 2, 2, farbe)


bilder = gerafft(szene("kammer", [], [eff("ausruf", DREHT + 14, 14, 16, 2), eff("herz", TANZ + 4, 22, 18, 3), eff("herz", TANZ + 24, 22, 50, 4)], ende=ENDE, hinten=hinten, extra=extra), 253)

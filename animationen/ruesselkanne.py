"""Vier frierende Mäuse halten ihre Tassen hoch, im dichten Dampf steht eine riesige blaue Teekanne und schenkt einer nach der anderen ein. Da verzieht sich der Dampf, und die Kanne ist ein Elefant mit Deckelhut, der sich verlegen verbeugt."""
import math

from basis import mischen
from szene import eff, szene
from _buehne import huepft, weich
from _form import oval, strich
from _gestalten import maus
from _raffen import gerafft

NAME = "ruesselkanne"
TITEL = "Die Rüsselkanne"
MODELL = "Opus 5.6"

DAMPF, NACHT = (120, 140, 196), (24, 34, 110)
SCHNEE_D, SCHNEE_H, SCHATTEN_D, SCHATTEN_H = (150, 168, 220), (236, 242, 255), (124, 142, 200), (150, 168, 225)
BLAU, BLAU_H, OHR, OHR_R = (60, 100, 225), (110, 150, 255), (255, 160, 205), (40, 72, 180)
DECKEL, KNAUF, TEE = (240, 70, 90), (255, 215, 70), (225, 130, 40)
CX = 14                                                 # Mitte der Kanne
MAEUSE = (37, 45, 53, 61)
FARBEN = ((255, 90, 100), (90, 220, 130), (255, 210, 60), (255, 130, 210))
GIESST = (30, 60, 90, 120)                              # je Maus 22 Bilder
KLAR, KLAR_B, STAUNT, BEUGT, ENDE = 152, 174, 172, 190, 254


def klar(f):
    return weich(f, KLAR, KLAR_B)


def hinten(bild, f, leer):
    p = klar(f)
    for b, q in ((bild, p), (leer, 0)):
        b.rechteck(0, 0, 64, 14, mischen(DAMPF, NACHT, q))
        b.rechteck(0, 14, 64, 1, mischen(SCHNEE_D, SCHNEE_H, q))
        b.rechteck(0, 15, 64, 1, mischen(SCHATTEN_D, SCHATTEN_H, q))


def schwaden(bild, f, vorn):
    """Dampfwolken ziehen vorbei und lösen sich auf."""
    p = klar(f)
    if p >= 1:
        return
    grund = mischen(DAMPF, NACHT, p)
    for k, (y, r, v) in enumerate(((2, 7, 0.08), (12, 9, 0.12))):
        if (k % 2 == 1) != vorn:
            continue
        x = (k * 27 + 6 + f // 4 * 4 * v) % 84 - 10
        oval(bild, x, y + (3 * p if vorn else -3 * p), r * (1 - p * 0.6), 1.2 if vorn else 1.6, mischen(grund, (196, 208, 244), 0.75 * (1 - p)))


def kanne(bild, f):
    """Teekanne: Bauch, Tülle, Henkel, Deckel. Klart es auf, werden Rüssel, Schwanz und Beine daraus."""
    p = klar(f)
    tief = round(1.6 * abs(math.sin((f - BEUGT) * math.pi / 26))) if BEUGT <= f < BEUGT + 26 else 0
    giesst = any(t - 4 <= f < t + 20 for t in GIESST)
    c = mischen(mischen(BLAU, DAMPF, 0.12), BLAU_H, p)
    # Henkel, später der Schwanz
    if p < 0.5:
        strich(bild, [(CX - 7, 5), (CX - 11, 5), (CX - 12, 7), (CX - 11, 10), (CX - 7, 11)], c, 1)
        strich(bild, [(CX - 7, 6), (CX - 10, 6), (CX - 11, 7), (CX - 10, 10), (CX - 7, 10)], c, 1)
    else:
        strich(bild, [(CX - 7, 6 + tief), (CX - 10, 7 + tief), (CX - 11 + (f // 8) % 2, 10)], c, 1)
        bild.rechteck(CX - 12 + (f // 8) % 2, 10, 2, 2, OHR_R)
    # Bauch und Fuß der Kanne oder vier Beine
    oval(bild, CX, 7 + tief * 0.5, 8, 4.6, c)
    if p < 0.5:
        bild.rechteck(CX - 5, 12, 11, 2, c)
    else:
        for dx in (-6, -2, 2, 6):
            bild.rechteck(CX + dx - 1, 11, 2, 3, c)
            bild.setze(CX + dx - 1, 13, OHR_R)
            bild.setze(CX + dx, 13, OHR_R)
    # Tülle oder Rüssel: beim Einschenken kippt die Spitze
    ky = tief
    sp = 3 if giesst else 2
    strich(bild, [(CX + 7, 8 + ky), (CX + 10, 7 + ky), (CX + 11, 4 + ky), (CX + 13, sp + ky), (CX + 15, sp + ky + (1 if giesst else 0))], c, 2)
    # Deckel mit Knauf – der Hut
    dy = tief + (1 if giesst and (f // 4) % 2 else 0)
    hoch = 3 if BEUGT + 34 <= f < BEUGT + 50 else 0     # er lüpft ihn zum Gruß
    bild.rechteck(CX - 5, 2 + dy - min(hoch, 2), 10, 1, DECKEL)
    if not hoch:
        bild.rechteck(CX - 3, 1 + dy, 6, 1, DECKEL)
        bild.rechteck(CX - 1, dy, 2, 1, KNAUF)
    else:
        bild.rechteck(CX - 1, 0, 2, 1, KNAUF)
    # Gesicht und Ohr
    if p > 0.3:
        q = min(1, (p - 0.3) / 0.7)
        oval(bild, CX - 2, 7 + tief, 3, 3, mischen(c, OHR_R, q))
        oval(bild, CX - 2, 7 + tief, 2, 2, mischen(c, OHR, q))
        blinzelt = f % 40 in (6, 7, 8) or BEUGT <= f < BEUGT + 26
        bild.rechteck(CX + 4, 5 + tief + (1 if blinzelt else 0), 2, 1 if blinzelt else 2, mischen(c, (20, 14, 50), q))
        if f > STAUNT:
            bild.rechteck(CX + 5, 9 + tief, 2, 1, (255, 130, 170))   # wird rot


def tasse(bild, x, y, farbe, voll):
    x, y = round(x), round(y)
    bild.rechteck(x - 1, y, 4, 2, farbe)
    bild.setze(x + 3, y, farbe)
    bild.rechteck(x - 1, y - 1, 4, 1, TEE if voll else (255, 255, 255))


def extra(bild, f, leer):
    schwaden(bild, f, False)
    kanne(bild, f)
    froh = f > BEUGT + 20
    for n, x in enumerate(MAEUSE):
        t = GIESST[n]
        voll = f >= t + 16
        zittert = (f // 4 + n) % 2 if not voll and f < t - 4 else 0
        hopp = huepft(f + 3 * n, 2, 9) if froh else 0
        maus(bild, x + zittert, 13 - hopp, f, links=True, versatz=5 * n)
        tasse(bild, x - 2 + zittert, 7 - hopp, FARBEN[n], voll)
        if voll and not froh:                           # der Tee dampft
            u = (f + 9 * n) % 36
            if u < 18:
                bild.setze(x - 1 + (u // 6) % 2, 5 - u // 6, (245, 248, 255))
        if t <= f < t + 18:                             # der Strahl in hohem Bogen
            lang = min(1, (f - t + 1) / 8)
            x0, y0, x1, y1 = CX + 17, 4, x - 1, 6
            anfang = 0 if f < t + 13 else (f - t - 12) / 6
            for k in range(41):
                q = k / 40
                if anfang <= q <= lang:
                    b = 0.6 * n + 0.8
                    bild.setze(x0 + (x1 - x0) * q, y0 + (y1 - y0) * q - 4 * b * q * (1 - q), TEE)
    schwaden(bild, f, True)


bilder = gerafft(szene("kammer", [], [eff("ausruf", STAUNT, 16, 33, 1), eff("herz", BEUGT + 26, 26, 32, 3)], ende=ENDE, hinten=hinten, extra=extra), 184)

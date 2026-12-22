"""Von oben sieht man eine große weiße Wiese: Die Maus läuft einen Kreis in den Schnee, der Hase hüpft zwei dicke Punkte hinein, und der Hund rutscht einen Bogen. Als alle fort sind, lacht ein riesiges Gesicht aus dem Schnee und zwinkert."""
import math

from szene import szene
from _buehne import scheibe, weich
from _stell import platzer

NAME = "spurenbild"
TITEL = "Das Spurenbild"
MODELL = "Opus 5.6"

SCHNEE, SPUR, SPUR_H = (176, 190, 230), (40, 66, 150), (110, 130, 200)
GRAU, ROSA, BRAUN, BEIGE, DUNKEL = (90, 90, 112), (255, 90, 140), (120, 62, 25), (214, 160, 105), (15, 12, 25)
CX, CY, R = 32, 8, 7.4
RUND, FERTIG1, AUGE1, AUGE2, WEG2, BOGEN, WEG3, LACHT, ENDE = 14, 78, 96, 116, 128, 146, 172, 184, 246


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, SCHNEE)


HASE = ["..eeee....", ".bbbbeehk.", "wbbbbbbhhp", ".bbbbeehk.", "..eeee...."]
HUND = ["..o..odd..", ".oooooohk.", "ooooooohhk", ".oooooohk.", "..o..odd.."]
FARBEN = {"b": BRAUN, "e": (255, 200, 205), "h": BEIGE, "w": (255, 255, 255), "p": ROSA, "o": (255, 130, 30), "d": (120, 50, 10), "k": DUNKEL}


def kreisort(f):
    """Weg der Maus: von links herein, einmal rundherum, links wieder hinaus. (x, y, Richtung)"""
    if f < RUND:
        p = f / RUND
        return -4 + (CX - R + 4) * p, CY, 0.0
    if f < FERTIG1:
        w = math.pi + 2 * math.pi * (f - RUND) / (FERTIG1 - RUND)
        return CX + R * 1.0 * math.cos(w), CY + R * math.sin(w), w + math.pi / 2
    p = (f - FERTIG1) / 14
    return CX - R - (CX - R + 6) * p, CY, math.pi


def tier(bild, x, y, w, laenge, farbe, kopf, ohren=None, schwanz=None):
    """Kleines Tier von oben: Leib, Kopf voraus in Richtung w."""
    c, s = math.cos(w), math.sin(w)
    if schwanz:
        for k in range(1, 4):
            bild.setze(x - (laenge / 2 + k) * c, y - (laenge / 2 + k) * s, schwanz)
    scheibe(bild, x, y, 1.2 + laenge * 0.12, farbe)
    scheibe(bild, x + laenge * 0.4 * c, y + laenge * 0.4 * s, 1.1, kopf)
    if ohren:
        for v in (-1, 1):
            bild.setze(x + laenge * 0.25 * c - v * 1.6 * s, y + laenge * 0.25 * s + v * 1.6 * c, ohren)
    bild.setze(x + (laenge * 0.4 + 1.2) * c, y + (laenge * 0.4 + 1.2) * s, DUNKEL)


def gesicht(bild, f):
    # der Kreis aus lauter kleinen Trippelschritten
    n = 44
    for k in range(n):
        if f >= RUND + (FERTIG1 - RUND) * k / n:
            w = math.pi + 2 * math.pi * k / n
            bild.setze(CX + R * math.cos(w), CY + R * math.sin(w), SPUR)
    lacht = f >= LACHT
    zwinkert = lacht and (f - LACHT - 14) % 26 < 9 and f > LACHT + 13
    for t, dx in ((AUGE1, -3), (AUGE2, 3)):
        if f >= t:
            if dx > 0 and zwinkert:
                bild.rechteck(CX + dx - 1, 6, 3, 1, SPUR)
            else:
                bild.rechteck(CX + dx - (1 if dx < 0 else 0), 4, 2, 3, SPUR)
    p = weich(f, BOGEN, WEG3 - 8)
    for k in range(17):                                 # der Mund, vom Hund gerutscht
        if p * 16 >= k and f >= BOGEN:
            w = math.pi * (0.92 - 0.84 * k / 16)
            x, y = CX + 4.4 * math.cos(w), 8 + 3.6 * math.sin(w)
            bild.setze(x, y, SPUR)
            if lacht:
                bild.setze(x, y - 1 if 3 < k < 13 else y, (225, 40, 80))
    if lacht:
        for dx in (-5, 4):                              # rote Backen
            bild.rechteck(CX + dx, 8, 2, 1, (255, 130, 160))


def hase(bild, f):
    """Hüpft herein, macht zwei Punkte und hüpft weiter."""
    halte = [(FERTIG1 + 4, 70, 5), (AUGE1, CX - 3, 5), (AUGE2 - 8, CX - 3, 5), (AUGE2, CX + 3, 5), (WEG2 - 4, CX + 3, 5), (WEG2 + 16, 70, 5)]
    if not halte[0][0] <= f < halte[-1][0]:
        return
    for (t0, x0, y0), (t1, x1, y1) in zip(halte, halte[1:]):
        if t0 <= f < t1:
            p = (f - t0) / (t1 - t0)
            x = x0 + (x1 - x0) * p
            gross = 1 + 0.35 * abs(math.sin(math.pi * p * max(1, round(abs(x1 - x0) / 9)))) if x1 != x0 else 1
            stampft = (f // 3) % 2 if x1 == x0 else 0
            s = -1 if x1 < x0 or x1 == x0 and x0 < CX else 1
            if x1 != x0:                                # Schatten im Sprung
                bild.rechteck(round(x) - 3, y0 + 3, 6, 1, SPUR_H)
            y = y0 - (gross - 1) * 4 - stampft
            bild.figur(round(x - 5), round(y - 2), HASE, FARBEN, spiegeln=s < 0)
            return


def hund(bild, f):
    """Schlittert auf dem Bauch den Mund in den Schnee."""
    if not BOGEN - 20 <= f < WEG3 + 16:
        return
    if f < BOGEN:
        p = weich(f, BOGEN - 20, BOGEN)
        x, y, _ = -6 + (CX - 4.4 + 6) * p, 8 + 1.5 * p, 0
    elif f < WEG3 - 8:
        p = weich(f, BOGEN, WEG3 - 8)
        a = math.pi * (0.92 - 0.84 * p)
        x, y, _ = CX + 4.4 * math.cos(a), 8 + 3.6 * math.sin(a), a - math.pi / 2
    else:
        p = (f - WEG3 + 8) / 24
        x, y, _ = CX + 4.4 + 40 * p, 9, 0
    bild.figur(round(x - 5), round(y - 2), HUND, FARBEN)


def extra(bild, f, leer):
    gesicht(bild, f)
    if f < FERTIG1 + 14:
        x, y, w = kreisort(f)
        tier(bild, x, y, w, 3.4, GRAU, GRAU, ROSA, ROSA)
    hase(bild, f)
    hund(bild, f)
    for t, dx in ((AUGE1, -3), (AUGE2, 3)):             # der Schnee spritzt
        platzer(bild, f, t, CX + dx, 5, (255, 255, 255), 5, 8)
    if f >= LACHT + 10:                                 # alle drei bestaunen ihr Werk vom Rand aus
        p = weich(f, LACHT + 10, LACHT + 24)
        hub = (f // 8) % 2
        tier(bild, -4 + 14 * p, 4 + hub, 0, 3.4, GRAU, GRAU, ROSA, ROSA)
        bild.figur(round(-12 + 16 * p), 9 - hub, HUND, FARBEN)
        bild.figur(round(66 - 16 * p), 6 + hub, HASE, FARBEN, spiegeln=True)


bilder = szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra)

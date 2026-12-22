"""Hinter den Bergen wacht ein freundlicher Riese auf und sucht seinen Partyhut. Er greift nach dem spitzen Berg mit dem Schneegipfel und setzt ihn sich auf den Kopf, das Dorf jubelt, und er pustet eine Tröte."""
import math

from szene import eff, szene
from _buehne import draussen, rakete, weich
from _form import oval
from _stell import platzer, zu

NAME = "riesenhut"
TITEL = "Der Riese und sein Hut"
MODELL = "Opus 5.6"

HIMMEL = (18, 26, 98)
BERG, SCHNEE = (92, 104, 176), (244, 248, 255)
HAUT, HAUT_D, HAAR = (244, 194, 158), (214, 150, 120), (235, 130, 50)
RX, HUT = 37, 14                                        # Kopf des Riesen, Platz des Bergs
AUGEN, SCHAUT, HAND, PACKT, HEBT, SITZT, TROET, ENDE = 18, 38, 60, 76, 82, 114, 130, 208


def huegel(b, x, y, hoch=9, farbe=BERG):
    """Spitzer Berg mit Schneegipfel, unterste Zeile y."""
    for k in range(hoch):
        yy = round(y) - hoch + 1 + k
        halb = k * 7 // (hoch - 1)
        b.rechteck(round(x) - halb, yy, 2 * halb + 1, 1, SCHNEE if k < 3 else farbe)
    b.setze(round(x) - 1, round(y) - hoch + 4, SCHNEE)
    b.setze(round(x) + 1, round(y) - hoch + 4, SCHNEE)


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for b in (bild, leer):
        for x, y in ((4, 2), (25, 1), (50, 3), (61, 1)):
            b.setze(x, y, (180, 190, 235))
    for t, x, y, c in ((4, 56, 4, (255, 90, 130)), (SITZT + 8, 12, 4, (255, 215, 70)), (SITZT + 30, 58, 4, (110, 230, 255)), (SITZT + 52, 9, 5, (140, 250, 130)), (SITZT + 74, 57, 5, (220, 140, 255))):
        rakete(bild, f, t, x, y, c, 4)


def riese(bild, f):
    """Der Kopf kommt hinter den Bergen hoch; liefert die Zeile des Scheitels."""
    hoch = 6 * weich(f, AUGEN - 10, AUGEN + 8) + 2 * weich(f, SCHAUT + 14, SCHAUT + 24)
    oben = 15 - hoch                                    # Scheitel, am Ende auf Zeile 7
    if f < AUGEN - 10:
        return oben
    oval(bild, RX, oben + 8, 9, 8, HAUT)
    for k, h in enumerate((4, 6)):                      # Haare
        bild.rechteck(RX - h, round(oben) + k, 2 * h + 1, 1, HAAR)
    for s in (-1, 1):
        bild.rechteck(RX + s * 8 - (0 if s > 0 else 1), round(oben) + 2, 2, 3, HAAR)
    ay = round(oben) + 3
    blick = 0
    if AUGEN + 8 < f < SCHAUT + 14:                     # er schaut suchend nach rechts und links
        blick = 1 if (f // 12) % 2 else -1
    elif f < SITZT:
        blick = -1
    for s in (-1, 1):
        ax = RX + s * 4 - 1
        if zu(f, 46, 40) or f > TROET + 6 and (f // 12) % 2 or f < AUGEN + 2:
            bild.rechteck(ax, ay + 1, 3, 1, (120, 60, 50))
        else:
            bild.rechteck(ax, ay, 3, 2, (255, 255, 255))
            bild.rechteck(ax + 1 + blick, ay, 1, 2, (30, 20, 50))
    bild.rechteck(RX - 1, ay + 2, 3, 2, HAUT_D)         # Nase
    if f > SITZT:
        for s in (-1, 1):
            bild.rechteck(RX + s * 7 - (0 if s > 0 else 1), ay + 3, 2, 1, (255, 130, 120))
    return oben


def extra(bild, f, leer):
    oben = riese(bild, f)
    huegel(bild, 58, 13, 8)                             # dieser Berg bleibt stehen
    # der Partyhut-Berg: steht, wird gehoben, sitzt
    if f < HEBT:
        hx, hy = HUT, 13
        if f >= PACKT:
            hx += (f // 2) % 2
    elif f < SITZT:
        p = weich(f, HEBT, SITZT)
        hx, hy = HUT + (RX - HUT) * p, 13 - 5.2 * p - 2.5 * math.sin(math.pi * min(1, p * 1.1))
    else:
        hx, hy = RX, round(oben) + 1
    huegel(bild, hx, max(8, hy) if f >= HEBT else hy, 9)
    if f >= SITZT:                                      # jetzt sieht man: es ist ein Hut
        y = round(oben) + 1
        for k, c in ((3, (255, 90, 130)), (5, (255, 215, 70)), (7, (90, 220, 255))):
            yy = y - 9 + 1 + k
            halb = k * 7 // 8
            for x in range(-halb, halb + 1):
                if (x + k) % 4 == 0:
                    bild.setze(RX + x, yy, c)
    # die Hand
    if HAND <= f < SITZT + 14:
        if f < PACKT:
            q = weich(f, HAND, PACKT)
            gx, gy = 24 - 5 * q, 17 - 8 * q
        elif f < SITZT:
            gx, gy = hx + 6, max(8, hy) - 3
        else:
            q = weich(f, SITZT, SITZT + 14)
            gx, gy = RX + 8 + 2 * q, 5 + 12 * q
        gx, gy = round(gx), round(gy)
        bild.rechteck(gx, gy, 5, 4, HAUT)
        for k in range(3):                              # drei dicke Finger
            bild.rechteck(gx - 2, gy + 2 * k - 1 + (k > 1) * -1, 3, 1, HAUT)
        bild.rechteck(gx, gy + 3, 5, 1, HAUT_D)
        if f < HEBT or f > SITZT:
            bild.rechteck(gx + 1, gy + 4, 4, 12, HAUT_D)
    # unten das kleine Dorf
    for n, x in enumerate((4, 22, 50)):
        an = (f // 20 + n) % 4 != 0 or f > SITZT
        bild.rechteck(x - 2, 11, 5, 3, (120, 60, 60))
        bild.rechteck(x - 3, 10, 7, 1, SCHNEE)
        bild.rechteck(x - 2, 9, 5, 1, SCHNEE)
        bild.rechteck(x - 1, 12, 1, 1, (255, 210, 80) if an else (70, 40, 60))
        bild.rechteck(x + 1, 12, 1, 1, (255, 210, 80) if an else (70, 40, 60))
    if f >= TROET:                                      # die Tröte rollt sich aus und wieder ein
        u = (f - TROET) % 34
        lang = round(11 * (weich(u, 2, 10) - weich(u, 18, 28)))
        y = 14
        bild.rechteck(RX + 1, y - 1, 2, 2, (255, 215, 70))
        for k in range(lang):
            bild.rechteck(RX + 3 + k, y - 1, 1, 2, (240, 60, 90) if (k // 2) % 2 else (255, 255, 255))
        if lang < 3:
            bild.rechteck(RX + 3, y - 2, 2, 3, (240, 60, 90))
    platzer(bild, f, SITZT, RX, 8, (255, 255, 255), 9, 9)


bilder = szene("kammer", [], [eff("frage", SCHAUT - 6, 22, 51, 2), eff("note", TROET + 6, 16, 52, 6), eff("note", TROET + 42, 16, 20, 5)], ende=ENDE, hinten=hinten, extra=extra)

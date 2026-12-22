"""Kurz vor Mitternacht gähnt die große Uhr, ihr fallen die Augen zu, und die Zeiger sacken herunter. Die Maus schiebt sie mit aller Kraft wieder hinauf, da schreckt die Uhr hoch und läutet, dass es Funken regnet."""
import math

from szene import blume, eff, gestalt, schnarchen, szene
from _buehne import scheibe, weich

NAME = "gaehnuhr"
TITEL = "Die Gähnuhr"
MODELL = "Opus 5.6"

WAND, DIELE, FUGE = (52, 18, 58), (130, 66, 16), (76, 36, 6)
GOLD, BLATT, STRICH, ZEIGER, AUGE, MUND, WANGE = (235, 160, 20), (255, 246, 214), (190, 150, 90), (30, 40, 120), (30, 20, 40), (190, 40, 60), (255, 170, 140)
MF = {**gestalt("maeuschen")[1], "d": (255, 170, 150)}
MAUS = [gestalt("maeuschen", "geht", k)[0] for k in range(2)]
CX, CY, R = 32, 7, 7.6                                  # die Uhr
GAEHNT, SACKT, SCHLAEFT, MAUS_T, DA, SCHIEBT, OBEN, LAEUTET, ENDE = 18, 42, 60, 70, 92, 98, 158, 164, 242
FARBEN = ((255, 60, 80), (255, 210, 0), (80, 200, 255), (100, 240, 120), (255, 90, 220))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, DIELE)
        b.rechteck(0, 15, 64, 1, FUGE)
    if f >= LAEUTET:
        for k, (t, x, y) in enumerate(((0, 10, 5), (4, 54, 5), (22, 16, 4), (26, 48, 4), (42, 8, 5), (46, 56, 5))):
            blume(bild, f, LAEUTET + t, x, y, FARBEN[k % 5], 5)


def winkel(f):
    """Der große Zeiger in Grad, 0 = oben, im Uhrzeigersinn."""
    if f < SACKT:
        return -30
    if f < SCHIEBT:                                     # er sackt nach unten durch und pendelt aus
        u = f - SACKT
        p = min(1, u / 14)
        return -30 - 150 * p * p + (14 * math.sin((u - 14) * 0.5) * math.exp(-(u - 14) * 0.12) if u > 14 else 0)
    if f < OBEN:                                        # Ruck um Ruck schiebt ihn die Maus wieder hinauf
        p = (f - SCHIEBT) / (OBEN - SCHIEBT)
        n = p * 6
        return -180 + 30 * min(6, int(n) + weich(n - int(n), 0, 0.55))
    return 0


def spitze(w, r):
    a = math.radians(w)
    return CX + r * math.sin(a), CY - r * math.cos(a)


def uhr(bild, f):
    schlaeft = SACKT + 6 <= f < OBEN
    laeutet = f >= LAEUTET
    dx = (1 if (f // 2) % 2 else -1) if laeutet and (f - LAEUTET) % 20 < 12 else 0
    x = CX + dx
    scheibe(bild, x, CY, R, GOLD)
    scheibe(bild, x, CY, R - 1.4, BLATT)
    for w in range(0, 360, 90):
        a = math.radians(w)
        bild.setze(x + 5.6 * math.sin(a), CY - 5.6 * math.cos(a), STRICH)
    # das Gesicht
    gaehnt = GAEHNT <= f < SACKT - 4
    for ax in (x - 4, x + 2):
        if laeutet:
            bild.rechteck(ax, CY - 3, 3, 3, (255, 255, 255))
            bild.rechteck(ax + 1, CY - 2, 1, 2, AUGE)
        elif schlaeft or gaehnt:
            bild.rechteck(ax, CY - 1, 3, 1, AUGE)
        else:                                           # die Lider hängen schon
            bild.rechteck(ax, CY - 1, 3, 1, AUGE)
            bild.rechteck(ax + 1, CY, 1, 1, AUGE)
    if laeutet:
        bild.rechteck(x - 2, CY + 2, 5, 3, MUND)
    elif gaehnt:
        h = round(3 * math.sin(math.pi * (f - GAEHNT) / (SACKT - 4 - GAEHNT))) + 1
        bild.rechteck(x - 1, CY + 2, 3, h, MUND)
    else:
        bild.rechteck(x - 1, CY + 3, 3, 1, MUND)
    bild.setze(x - 5, CY + 1, WANGE)
    bild.setze(x + 5, CY + 1, WANGE)
    # die Zeiger
    w = winkel(f)
    kurz = w * 0.5 if f < SCHIEBT else w * 0.5 if f < OBEN else 0
    if f >= SACKT and f < SCHIEBT:
        kurz = -15 - 105 * weich(f, SACKT, SACKT + 16) + 0
    elif SCHIEBT <= f < OBEN:
        kurz = -120 * (1 - (f - SCHIEBT) / (OBEN - SCHIEBT))
    for laenge, a in ((3, kurz), (5.4, w)):
        ex, ey = spitze(a, laenge)
        bild.linie(x, CY, round(ex) + dx, round(ey), ZEIGER)
    # die Glocke obenauf läutet
    if laeutet and (f - LAEUTET) % 20 < 12:
        for s in (-1, 1):
            for k in range(3):
                bild.setze(x + s * (10 + 2 * k), 2 + (f // 2 + k) % 3, (255, 230, 120))
    return w


def maus(bild, f, w):
    if f < MAUS_T:
        return
    if f < DA:                                          # sie flitzt herbei
        x = -9 + 24 * weich(f, MAUS_T, DA)
        bild.figur(round(x), 8, MAUS[(f // 2) % 2], MF)
        return
    if f < SCHIEBT:                                     # und klettert hinein
        p = (f - DA) / (SCHIEBT - DA)
        ex, ey = spitze(-180, 5)
        bild.figur(round(15 + (ex - 8 - 15) * p), round(8 - 2 * math.sin(math.pi * p)), MAUS[0], MF)
        return
    if f < OBEN:                                        # am Zeiger stemmt sie sich nach oben
        ex, ey = spitze(w, 5.4)
        q = min(1, (f - SCHIEBT) / (OBEN - SCHIEBT) * 1.0)
        x, y = ex - 7.5 + 2 * q, ey - 1 + 1.5 * q
        bild.figur(round(x), max(0, min(8, round(y))), MAUS[(f // 2) % 2], MF)
        if (f - SCHIEBT) % 10 < 4:
            bild.setze(round(x) + 1, max(0, round(y) - 1), (120, 210, 255))
        return
    p = min(1, (f - OBEN) / 12)                         # geschafft: ein Satz auf den Boden
    x, y = 26 - 12 * p, 2 + 6 * p - 6 * p * (1 - p)
    if f >= LAEUTET + 10:
        y = 8 - round(2.4 * abs(math.sin((f - LAEUTET) * 0.27)))
    bild.figur(round(x), max(0, round(y)), MAUS[0], MF, spiegeln=False)


def extra(bild, f, leer):
    w = uhr(bild, f)
    maus(bild, f, w)
    if SCHLAEFT <= f < OBEN - 6:
        schnarchen(bild, f, 42, 3, (170, 180, 250))


bilder = szene("kammer", [], [eff("ausruf", OBEN + 1, 8, 43, 0)], ende=ENDE, hinten=hinten, extra=extra)

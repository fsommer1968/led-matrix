"""Aus dem Eisloch taucht ein Krake auf, und in jedem Arm hält er eine Wunderkerze. Er schwingt sie immer schneller, bis ein buntes Feuerrad über dem Eis steht, und der Pinguin klatscht Beifall."""
import math

from szene import eff, gestalt, szene
from _buehne import NACHT, weich

NAME = "krakenfeuerwerk"
TITEL = "Der Krake mit den Wunderkerzen"
MODELL = "Opus 5.6"

EIS, EIS_D, WASSER = (205, 228, 255), (120, 160, 220), (0, 60, 150)
KRAKE, KRAKE_H, KRAKE_D, AUGE, WEISS, MUND = (225, 60, 130), (255, 130, 180), (150, 30, 90), (16, 8, 24), (255, 255, 255), (110, 10, 50)
DRAHT = (190, 190, 210)
FARBEN = ((255, 210, 60), (255, 70, 80), (90, 210, 255), (110, 250, 120), (255, 120, 240), (255, 150, 40))
PINGUIN, PF = {h: gestalt("pinguin", h)[0] for h in ("steht", "jubelt")}, gestalt("pinguin")[1]
CX, PX = 40, 8                                          # Mitte des Kraken, linke Kante des Pinguins
BLASEN, TAUCHT, OBEN, HEBT, ZUENDET, SCHWINGT, RAD, KLATSCHT, SENKT, ENDE = 14, 34, 50, 58, 70, 88, 124, 136, 200, 232


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, NACHT)
        b.rechteck(0, 13, 64, 1, EIS)
        b.rechteck(0, 14, 64, 2, EIS_D)
        b.rechteck(CX - 11, 13, 23, 3, WASSER)


def arme(f):
    """Die Enden der sechs Arme mit den Wunderkerzen."""
    hoch = weich(f, HEBT, HEBT + 12) - weich(f, SENKT, SENKT + 14)
    if f < SCHWINGT:
        phase = 0
    else:                                               # immer schneller
        u = f - SCHWINGT
        phase = 0.0016 * u * u if u < RAD - SCHWINGT else 0.0016 * (RAD - SCHWINGT) ** 2 + 0.115 * (u - RAD + SCHWINGT)
    rad = weich(f, SCHWINGT, RAD)
    enden = []
    for k in range(6):
        ruhe = math.radians((205, 180, 152, 28, 0, -25)[k])     # links drei, rechts drei
        kreis = math.radians(205 - 60 * k) - phase * 2.2
        w = ruhe * (1 - rad) + kreis * rad if f < RAD else kreis
        if rad and f < RAD:                             # auf dem kürzesten Weg in den Kreis
            d = (kreis - ruhe + math.pi) % (2 * math.pi) - math.pi
            w = ruhe + d * rad
        rx, ry = 10 + 2 * rad, 4.5 + 0.9 * rad
        x = CX + 0.5 + rx * math.cos(w)
        y = 7 - ry * math.sin(w)
        x0, y0 = CX + (-5 + 2 * k), 13
        enden.append((x0 + (x - x0) * hoch, y0 + (y - y0) * hoch))
    return enden, hoch


def krake(bild, f):
    if f < TAUCHT:
        return
    auf = weich(f, TAUCHT, OBEN) - weich(f, SENKT + 12, ENDE - 6)
    y = round(13 - 9 * auf)                             # Scheitel des Kopfes
    enden, hoch = arme(f)
    # die Arme hinter dem Kopf
    if hoch > 0.05:
        for k, (ex, ey) in enumerate(enden):
            wx = CX + (-4, -4, -3, 3, 4, 4)[k]
            bild.linie(wx, 11, round((wx + ex) / 2 + (-1 if k < 3 else 1)), round((11 + ey) / 2 + 1), KRAKE_D)
            bild.linie(round((wx + ex) / 2 + (-1 if k < 3 else 1)), round((11 + ey) / 2 + 1), round(ex), round(ey), KRAKE)
    for dy, h in enumerate((2, 3, 4, 4, 4, 4, 3, 3, 4)):
        if y + dy < 14:
            bild.rechteck(CX - h, y + dy, 2 * h + 1, 1, KRAKE)
    if y + 2 < 13:
        bild.rechteck(CX - 2, y + 1, 2, 1, KRAKE_H)
    froh = f >= RAD
    for ax in (CX - 3, CX + 2):
        if y + 4 < 13:
            if froh and f % 40 < 30:
                bild.rechteck(ax, y + 4, 2, 1, AUGE)
            else:
                bild.rechteck(ax, y + 3, 2, 2, WEISS)
                bild.setze(ax if f < ZUENDET else ax + (f // 8) % 2, y + 4, AUGE)
    if y + 6 < 13:
        bild.rechteck(CX - 1, y + 6, 3, 1, MUND)
    # die Wunderkerzen
    if hoch > 0.6:
        for k, (ex, ey) in enumerate(enden):
            an = ZUENDET + 2 * k <= f < SENKT + 4
            w = math.atan2(ey - 7, ex - CX)
            tx, ty = ex + 2.4 * math.cos(w), ey + 1.8 * math.sin(w)
            bild.linie(round(ex), round(ey), round(tx), round(ty), DRAHT)
            if an:
                stern(bild, tx, ty, FARBEN[k], f + k)


def stern(bild, x, y, farbe, f):
    x, y = round(x), round(y)
    for dx, dy in (((1, 0), (-1, 0), (0, 1), (0, -1)) if (f // 2) % 2 else ((1, 1), (-1, -1), (1, -1), (-1, 1))):
        if y + dy < 13:
            bild.setze(x + dx, y + dy, farbe)
    if y < 13:
        bild.setze(x, y, WEISS)


def feuerrad(bild, f):
    """Die Funkenspuren schließen sich zu einem bunten Rad."""
    if not SCHWINGT + 10 <= f < SENKT + 2:
        return
    stark = weich(f, SCHWINGT + 10, RAD)
    for k in range(6):
        for n in range(1, round(1 + 7 * stark)):
            enden, _ = arme(f - n)
            ex, ey = enden[k]
            w = math.atan2(ey - 7, ex - CX)
            x, y = ex + 2.4 * math.cos(w), ey + 1.8 * math.sin(w)
            if y < 12.5:
                c = FARBEN[k]
                bild.setze(x, y, c if n < 4 else tuple(v // 2 for v in c))


def pinguin(bild, f):
    klatscht = f >= KLATSCHT
    staunt = TAUCHT <= f < KLATSCHT
    hopp = round(2.2 * abs(math.sin((f - KLATSCHT) * 0.27))) if klatscht else 1 if TAUCHT + 2 <= f < TAUCHT + 6 else 0
    z = PINGUIN["jubelt"] if klatscht and (f // 5) % 2 else PINGUIN["steht"]
    bild.figur(PX - (2 if staunt else 0), 3 - hopp, z, PF)


def extra(bild, f, leer):
    if BLASEN <= f < TAUCHT + 4:                        # erst blubbert es nur
        for k in range(4):
            u = (f + 5 * k) % 14
            if u < 10:
                bild.setze(CX - 4 + 3 * k, 13 - u // 5, (150, 210, 255))
    feuerrad(bild, f)
    krake(bild, f)
    bild.rechteck(CX - 11, 13, 23, 1, WASSER)
    if f >= TAUCHT:
        bild.rechteck(CX - 5, 13, 11, 1, KRAKE_D if weich(f, TAUCHT, OBEN) - weich(f, SENKT + 12, ENDE - 6) > 0.3 else WASSER)
    bild.rechteck(CX - 11, 14, 23, 2, WASSER)
    pinguin(bild, f)


bilder = szene("kammer", [], [eff("frage", BLASEN + 4, 16, 20, 1), eff("ausruf", TAUCHT + 2, 14, 20, 1), eff("herz", KLATSCHT + 6, 26, 21, 5)], ende=ENDE, hinten=hinten, extra=extra)

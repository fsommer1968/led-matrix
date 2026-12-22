"""In der langen Polarnacht frieren die Pinguine, da wirft einer seine Angel weit hinter den Horizont. Es zuckt an der Schnur, er zieht mit aller Kraft, und herauf kommt die verdutzte Sonne, die über das ganze Gesicht strahlt."""
import math

from basis import mischen
from szene import eff, szene
from _buehne import huepft, scheibe, weich
from _figurinen import pinguin

NAME = "sonnenangler"
TITEL = "Der Sonnenangler"
MODELL = "Opus 5.6"

NACHT, MORGEN, ROT, TAG = (14, 18, 74), (96, 40, 120), (230, 110, 90), (110, 185, 255)
EIS, EIS_D, MEER, MEER_T = (232, 240, 255), (150, 175, 230), (20, 44, 120), (30, 110, 200)
SX, HORIZONT = 48, 12
WIRFT, LIEGT, ZUCKT, ZIEHT, OBEN, LACHT, ENDE = 40, 58, 82, 98, 146, 160, 244


def himmel(f):
    """In deutlichen Stufen von der Nacht zum Tag."""
    p = round(weich(f, ZIEHT + 6, OBEN + 8) * 9) / 9
    if p < 0.4:
        return mischen(NACHT, MORGEN, p / 0.4)
    if p < 0.7:
        return mischen(MORGEN, ROT, (p - 0.4) / 0.3)
    return mischen(ROT, TAG, (p - 0.7) / 0.3)


def sonne(bild, f):
    if f < ZIEHT:
        return None
    hoch = weich(f, ZIEHT, OBEN)
    y = 19 - 12 * hoch
    if f > LACHT:
        y += round(0.5 * math.sin(f * 0.2))
    ruck = 0 if f >= OBEN else (f // 3) % 2
    y = round(y) + ruck
    for k in range(8):                                  # Strahlen
        w = k * math.pi / 4 + (f // 8) * 0.2
        for r in (7, 8):
            if hoch > 0.4:
                bild.setze(SX + r * math.cos(w), y + r * math.sin(w), (255, 235, 130))
    scheibe(bild, SX, y, 5, (255, 215, 60))
    erstaunt = f < LACHT
    for s in (-2, 2):
        if erstaunt:
            bild.rechteck(SX + s - (1 if s < 0 else 0), y - 2, 2, 2, (255, 255, 255))
            bild.setze(SX + s - (1 if s < 0 else 0), y - 1, (60, 30, 40))
        else:
            bild.setze(SX + s, y - 1, (120, 60, 20))
            if (f // 20) % 3:
                bild.setze(SX + s, y - 2, (120, 60, 20))
    if erstaunt:
        bild.rechteck(SX, y + 1, 1, 2, (200, 80, 40))
    else:
        for x, dy in ((-2, 1), (-1, 2), (0, 2), (1, 2), (2, 1)):
            bild.setze(SX + x, y + dy, (210, 70, 40))
        for s in (-4, 4):
            bild.setze(SX + s, y + 1, (255, 140, 90))
    return y


def hinten(bild, f, leer):
    h = himmel(f)
    leer.rechteck(0, 0, 64, 16, NACHT)
    bild.rechteck(0, 0, 64, 16, h)
    for b in (bild, leer):
        if b is leer or f < OBEN - 14:
            for x, y in ((4, 2), (13, 1), (27, 3), (41, 1), (57, 4)):
                b.setze(x, y, (200, 210, 255))
    sonne(bild, f)
    hell = f > OBEN
    for b in (bild, leer):
        b.rechteck(0, HORIZONT, 64, 4, MEER_T if hell and b is bild else MEER)
        if b is leer or not hell:
            b.rechteck(0, HORIZONT, 64, 1, (60, 90, 180))
        b.rechteck(0, 12, 27, 1, EIS)                   # die Scholle
        b.rechteck(0, 13, 26, 1, EIS_D)
    if hell:                                            # Glitzern auf dem Wasser
        bild.rechteck(0, HORIZONT, 64, 1, (140, 215, 255))
        bild.rechteck(0, 12, 27, 1, EIS)
        for k in range(4):
            bild.rechteck(SX - 5 + 3 * k + (f // 8) % 2, 13 + k % 3, 3, 1, (255, 225, 110))


def extra(bild, f, leer):
    froh = f >= LACHT
    # zwei frieren, einer angelt
    for k, x in enumerate((4, 12)):
        dx = (f // 2 + k) % 2 if f < ZIEHT + 20 else 0
        pinguin(bild, x + dx, 11 - (huepft(f + 5 * k, 2) if froh else 0), f, froh=froh, versatz=14 * k)
    ax = 21
    zieht = ZIEHT <= f < OBEN
    if ZUCKT <= f < ZIEHT:
        ax += (f // 3) % 2
    if zieht:
        ax -= 1 + (f // 4) % 2
    pinguin(bild, ax, 11 - (huepft(f + 3, 2) if froh else 0), f, froh=froh, versatz=30)
    # Rute und Schnur
    if f < LACHT + 4:
        ausholen = weich(f, WIRFT - 14, WIRFT) - weich(f, WIRFT, WIRFT + 5)
        krumm = 2 if zieht else (f // 3) % 2 if ZUCKT <= f < ZIEHT else 0
        sx, sy = 33 - 14 * ausholen, 2 + krumm
        hx, hy = ax + 3, 8
        n = 12
        for k in range(n + 1):
            p = k / n
            bild.setze(hx + (sx - hx) * p, hy + (sy - hy) * p - (1.2 if krumm == 2 else 0) * math.sin(math.pi * p) * 1.5, (240, 190, 110))
        if f < WIRFT:                                   # der Haken baumelt
            zx, zy = sx + 1, sy + 4
        elif f < LIEGT:
            p = (f - WIRFT) / (LIEGT - WIRFT)
            zx, zy = sx + (SX - sx) * p, 2 + 10 * p * p - 6 * p * (1 - p)
        elif zieht or f >= OBEN:
            y = round(19 - 12 * weich(f, ZIEHT, OBEN))
            zx, zy = SX, min(11, y - 5)
        else:
            zx, zy = SX, 11 + ((f // 3) % 2 if f >= ZUCKT else 0)
        m = 14
        for k in range(m + 1):                          # leicht durchhängende Schnur
            p = k / m
            tief = 0 if zieht or f >= ZUCKT else 1.5
            yy = sy + (zy - sy) * p + tief * math.sin(math.pi * p)
            if yy < HORIZONT:
                bild.setze(sx + (zx - sx) * p, yy, (235, 240, 255))
        if WIRFT <= f < LIEGT or f < WIRFT:
            bild.rechteck(round(zx), round(zy), 1, 2, (255, 80, 90))
    if ZUCKT <= f < ZIEHT + 10 and (f // 4) % 2:        # es leuchtet schon hinter dem Horizont
        bild.rechteck(SX - 4, 11, 9, 1, (255, 170, 70))


bilder = szene("kammer", [], [eff("ausruf", ZUCKT, 14, 27, 0), eff("herz", LACHT + 14, 26, 33, 4), eff("herz", LACHT + 44, 26, 28, 5)], ende=ENDE, hinten=hinten, extra=extra)

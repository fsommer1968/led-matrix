"""Die Kirchenglocke läutet so laut, dass der Welpe jedes Mal aus dem Körbchen fällt. Da zieht der Wichtel dem Klöppel eine dicke Wollmütze über, nun macht es nur noch ganz leise plopp, und der Welpe schläft selig weiter."""
import math

from szene import eff, gestalt, schnarchen, szene
from _buehne import weich

NAME = "kloeppelmuetze"
TITEL = "Die Mütze für den Klöppel"
MODELL = "Opus 5.6"

NACHT, SCHNEE, SCHATTEN = (10, 18, 72), (225, 232, 250), (120, 136, 192)
BALKEN, GOLD, GOLD_H, GOLD_D, EISEN = (130, 74, 26), (245, 170, 20), (255, 225, 110), (180, 110, 0), (150, 156, 180)
ROT, WEISS, SCHALL, LEISE = (235, 25, 50), (255, 255, 255), (255, 230, 120), (120, 150, 220)
KORB, KORB_D, KISSEN = (200, 130, 60), (140, 84, 30), (70, 150, 255)
WF = {"w": (250, 250, 255), "r": (0, 150, 70), "h": (236, 190, 156), "k": (20, 12, 10), "g": (90, 60, 220), "b": (110, 56, 20)}
WICHTEL = ["...w..", "..rr..", ".rrrr.", "rrrrrr", ".hkhk.", ".wwww.", ".gwwg.", ".gggg.", ".b..b."]
WELPE = {h: gestalt("husky", h)[0] for h in ("sitzt", "geht")}
WK = gestalt("husky")[1]
GX, KX = 14, 46                                         # Mitte der Glocke, linke Kante des Körbchens
GLOCKE = ((1, 1), (2, 3), (3, 4), (4, 4), (5, 4), (6, 5), (7, 5), (8, 6), (9, 7))        # Zeile, halbe Breite
LAUT, KOMMT, UNTEN, SPRINGT, SITZT, WEG, SANFT, ENDE = (20, 62), 96, 116, 122, 132, 146, (154, 182, 208), 236


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, NACHT)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
        b.rechteck(2, 0, 25, 1, BALKEN)


def schwung(f):
    """Ausschlag der Glocke, −1 bis 1."""
    for t in LAUT:
        if t <= f < t + 26:
            return math.sin((f - t) * math.pi / 6.5) * (1 - (f - t) / 26) ** 0.6
    for t in SANFT:
        if t <= f < t + 24:
            return 0.7 * math.sin((f - t) * math.pi / 8) * (1 - (f - t) / 24) ** 0.6
    return 0


def glocke(bild, f):
    s = schwung(f)
    # zuerst der Klöppel, er schlägt entgegen aus
    kx = round(GX - 5 * s)
    bild.linie(GX, 4, kx, 11, EISEN)
    if f >= SITZT:                                      # mit dicker Bommelmütze
        bild.rechteck(kx - 2, 10, 5, 3, ROT)
        bild.rechteck(kx - 2, 10, 5, 1, WEISS)
        bild.rechteck(kx, 13, 1, 1, WEISS)
    else:
        bild.rechteck(kx - 1, 10, 3, 3, EISEN)
    for y, h in GLOCKE:
        d = round(-s * (y - 1) * 0.35) * -1
        bild.rechteck(GX - h + d, y, 2 * h + 1, 1, GOLD if y < 9 else GOLD_D)
        bild.setze(GX - h + 2 + d, y, GOLD_H)


def schall(bild, f):
    for t in LAUT:                                      # BONG: große Bögen quer über das Dorf
        for n in range(3):
            u = f - t - 3 - 6 * n
            if 0 <= u < 18:
                r = 8 + 1.7 * u
                for k in range(-4, 5):
                    w = k * 0.13
                    x, y = GX + r * math.cos(w), 7 + r * math.sin(w)
                    if y < 14 and x < KX - 1:
                        bild.setze(x, y, SCHALL)
    for t in SANFT:                                     # plopp
        u = f - t - 4
        if 0 <= u < 14:
            for k in (-1, 0, 1):
                bild.setze(GX + 9 + u * 0.4, 8 + 2 * k, LEISE)


def welpe(bild, f):
    x, y, art, links = KX + 4, 10, "schlaeft", True
    for t in LAUT:                                      # vor Schreck in die Luft, dann verdattert daneben, dann wieder hinein
        u = f - t - 6
        if 0 <= u < 12:
            x, y, art = KX + 4 - u * 0.9, 11 - 26 * (u / 12) * (1 - u / 12) + u * 0.17, "geht"
        elif 12 <= u < 24:
            x, y, art = KX - 7, 13, "sitzt"
        elif 24 <= u < 32:
            p = (u - 24) / 8
            x, y, art, links = KX - 7 + 11 * p, 13 - 3 * p - 16 * p * (1 - p), "geht", False
    # das Körbchen
    bild.rechteck(KX, 8, 1, 6, KORB)
    bild.rechteck(KX + 15, 8, 1, 6, KORB)
    bild.rechteck(KX + 1, 10, 14, 2, KISSEN)
    if art == "schlaeft":
        atmet = 1 if (f // 16) % 2 else 0
        bild.rechteck(KX + 5, 8 - atmet, 8, 3 + atmet, WK["b"] if "b" in WK else (150, 155, 175))
        bild.rechteck(KX + 2, 7, 5, 4, (235, 238, 250))
        bild.rechteck(KX + 2, 6, 1, 1, (90, 95, 120))
        bild.rechteck(KX + 5, 6, 1, 1, (90, 95, 120))
        bild.rechteck(KX + 2, 6, 4, 2, (150, 155, 175))
        bild.rechteck(KX + 3, 8, 2, 1, (20, 20, 40))
        bild.setze(KX + 1, 9, (20, 20, 40))
    else:
        z = WELPE[art]
        bild.figur(round(x), max(0, round(y) - len(z) + 1), z, WK, spiegeln=links)
    bild.rechteck(KX, 11, 16, 3, KORB)
    for k in range(4):
        bild.rechteck(KX + 1 + 4 * k, 12, 2, 1, KORB_D)
    return art


def wichtel(bild, f):
    if f < KOMMT:
        return
    if f < WEG:
        x = 66 - 40 * weich(f, KOMMT, UNTEN)
    else:
        x = 26 + 10 * weich(f, WEG, WEG + 14)
    laeuft = f < UNTEN or WEG <= f < WEG + 14
    y = 13
    if SPRINGT <= f < SITZT + 4:                        # ein Satz hinauf zum Klöppel
        p = (f - SPRINGT) / (SITZT + 4 - SPRINGT)
        x = 26 - 5 * math.sin(math.pi * p)
        y = 13 - round(3 * math.sin(math.pi * p))
    links = f < WEG
    bild.figur(round(x), round(y) - 8, WICHTEL[:-1] + ["..bb.."] if laeuft and (f // 3) % 2 else WICHTEL, WF, spiegeln=links)
    if f < SITZT:                                       # die dicke Wollmütze in den Händen
        mx = round(x) - 5
        if f >= SPRINGT:
            p = (f - SPRINGT) / (SITZT - SPRINGT)
            mx = round(x - 5 + (GX - 2 - x + 5) * p)
        bild.rechteck(mx, round(y) - 3, 5, 3, ROT)
        bild.rechteck(mx, round(y) - 3, 5, 1, WEISS)


def extra(bild, f, leer):
    glocke(bild, f)
    schall(bild, f)
    if f < UNTEN:                                       # er kommt hinter dem Körbchen vorbei
        wichtel(bild, f)
    art = welpe(bild, f)
    if f >= UNTEN:
        wichtel(bild, f)
    if art == "schlaeft" and (f < LAUT[0] or f > LAUT[1] + 44):
        schnarchen(bild, f, KX + 4, 2, (170, 185, 245))


bilder = szene("kammer", [], [eff("ausruf", LAUT[0] + 7, 12, 60, 1), eff("ausruf", LAUT[1] + 7, 12, 60, 1), eff("herz", SANFT[1] + 4, 24, 31, 4)], ende=ENDE, hinten=hinten, extra=extra)

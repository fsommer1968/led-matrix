"""Hase und Schnecke laufen um die Wette den Hang hinunter, der Hase lacht und macht ein Schläfchen. Da zieht die Schnecke den Kopf ein, ihr Haus rollt los, wird zum Schneeball, größer und größer, saust über den Hasen hinweg, und sie ist als Erste im Ziel."""
import math

from szene import eff, szene
from _buehne import huepft, scheibe, weich
from _figurinen import schlaf
from _form import mal
from _stell import platzer, zu

NAME = "kugelschnecke"
TITEL = "Das Schneckenrennen"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN = (22, 36, 116), (228, 235, 252), (124, 140, 198)
HAUS, HAUS_D, LEIB = (240, 110, 60), (170, 60, 40), (250, 215, 130)
HASE = ["..w.w...", "..w.w...", "..wwww..", "..wwkw..", "..wwwwp.", ".wwwww..", "wwwwww..", ".ww.ww.."]
LACHT = ["..w.w...", "..w.w...", "..wwww..", "..wwew..", "..wwwrp.", ".wwwww..", "wwwwww..", ".ww.ww.."]
LIEGT = ["........ww.", "..www.wwww.", ".wwwwwwwew.", "wwwwwwwwwwp", ".wwwwwwwww."]
HF = {"w": (244, 244, 255), "k": (20, 15, 40), "p": (255, 140, 170), "e": (150, 110, 160), "r": (240, 60, 90)}
ZIEL = 57
START, LACHEN, SCHLAF, EIN, ROLLT, UEBER, IMZIEL, WACHT, ENDE = 18, 56, 70, 98, 108, 134, 154, 184, 252
HX = 31                                                 # hier schläft der Hase


def hang(x):
    """Zeile der Schneekante an der Stelle x."""
    return 14 if x > 44 else 14 - round((44 - x) * 0.17)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        for x in range(64):
            h = hang(x)
            b.rechteck(x, h, 1, 16 - h, SCHATTEN)
            b.setze(x, h, SCHNEE)
        for x, y in ((14, 1), (36, 3)):
            b.setze(x, y, (170, 180, 230))
    # das Ziel: zwei Stangen mit kariertem Band
    if f < IMZIEL:
        bild.rechteck(ZIEL - 4, 3, 1, 11, (230, 60, 70))
    bild.rechteck(ZIEL + 5, 3, 1, 11, (230, 60, 70))
    for k in range(10):
        for r in (0, 1):
            bild.setze(ZIEL - 4 + k, 3 + r, (255, 255, 255) if (k + r) % 2 else (40, 40, 70))
    if f >= IMZIEL:
        bild.rechteck(ZIEL - 4, 3, 1, 11, (230, 60, 70))


def schnecke(bild, x, y, f, kopf=1.0, froh=False, links=False):
    """Schnecke, 9 breit und 6 hoch; kopf 0 = eingezogen."""
    x, y = round(x), round(y)
    s = -1 if links else 1
    if kopf > 0.2:
        bild.rechteck(min(x - 4 * s, x + 4 * s), y, 9, 1, LEIB)
        kx = x + round(4 * s * kopf)
        bild.rechteck(kx, y - 2, 1, 3, LEIB)
        bild.setze(kx + s, y - 1, LEIB)
        bild.setze(kx + s, y - 2, LEIB)
        bild.setze(kx, y - 3, LEIB)
        bild.setze(kx + 2 * s, y - 4 if froh and (f // 8) % 2 else y - 3, LEIB)
        bild.setze(kx + s, y - 2, (30, 20, 40) if not zu(f, 48, 12) else LEIB)
    haus(bild, x - s, y - 3 + (0 if kopf > 0.2 else 1), 0)


def haus(bild, x, y, w):
    scheibe(bild, x, y, 2.4, HAUS)
    for k in range(5):
        r = 2.0 - 0.45 * k
        bild.setze(x + r * math.cos(w + k * 1.1), y + r * math.sin(w + k * 1.1), HAUS_D)


def extra(bild, f, leer):
    # der Hase
    hx, hy = 0, 0
    if f < WACHT:
        if f < START:
            hx = 14
        else:
            hx = 14 + (HX - 14) * weich(f, START, LACHEN - 6)
        geht = START < f < LACHEN - 6
        if f < SCHLAF:
            lacht = f >= LACHEN - 6
            y = hang(hx) - 1 - (round(2 * abs(math.sin(f * 0.4))) if geht else (f // 4) % 2 if lacht else 0)
            z = LACHT if lacht else HASE
            if not lacht and zu(f, 40, 8):
                z = [r.replace("k", "w") for r in z]
            mal(bild, hx, y, z, HF, lacht)
        else:
            if f < IMZIEL + 8:
                mal(bild, HX, hang(HX) - 1, LIEGT, HF)
                if f < UEBER - 6:
                    schlaf(bild, f, HX + 5, 5)
            else:
                mal(bild, HX, hang(HX) - 1, LIEGT, HF)
        if f >= UEBER:                                  # von oben bis unten verschneit
            bild.rechteck(HX - 4, hang(HX) - 5, 7, 1, (170, 190, 240))
    else:                                               # er wacht auf und rennt hinterher
        p = weich(f, WACHT + 10, WACHT + 30)
        x = HX + 10 * p
        y = hang(x) - 1 - (round(2 * abs(math.sin(f * 0.4))) if 0 < p < 1 else 0)
        mal(bild, x, y, HASE if not zu(f, 40, 8) else [r.replace("k", "w") for r in HASE], HF)
        if f < WACHT + 8:
            for k in range(6):
                bild.setze(HX - 5 + 2 * k, y - 8 - (f - WACHT) * 0.3 + (k % 2) * 2, (240, 245, 255))
    # die Schnecke
    if f < EIN:
        x = 5 + 6 * weich(f, START, EIN)
        schnecke(bild, x, hang(x) - 1, f)
    elif f < ROLLT:
        schnecke(bild, 11, hang(11) - 1, f, 1 - weich(f, EIN, ROLLT - 2))
    elif f < IMZIEL:
        p = (f - ROLLT) / (IMZIEL - ROLLT)
        x = 11 + (ZIEL - 6 - 11) * p ** 1.5
        r = 2.4 + 1.7 * min(1, p * 1.5)
        y = hang(x) - r - 0.4
        if x > HX - 9:                                  # Hopp, über den Hasen
            q = min(1, (x - HX + 9) / 18)
            y -= 5.4 * math.sin(math.pi * q)
        y = max(r - 1.2, y)
        w = x * 0.35
        scheibe(bild, x, y, r, (246, 249, 255))
        if r > 3:
            for k in range(3):
                bild.setze(x + (r - 1) * math.cos(w + k * 2.1), y + (r - 1) * math.sin(w + k * 2.1), (170, 186, 236))
        haus(bild, x, y, w)
    else:
        y = 13 - (huepft(f, 1, 9) if f > IMZIEL + 20 else 0)
        schnecke(bild, ZIEL, y, f, froh=True, links=f > WACHT - 10)
    platzer(bild, f, IMZIEL, ZIEL, 9, (250, 252, 255), 8, 14)
    if f > IMZIEL + 10:                                 # eine goldene Eins ist nicht nötig: ein Stern genügt
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            bild.setze(ZIEL + dx, 1 + dy + 0, (255, 220, 70))


bilder = szene("kammer", [], [eff("frage", SCHLAF + 16, 12, 15, 0), eff("ausruf", WACHT, 14, 25, 0), eff("herz", WACHT + 34, 24, 47, 4)], ende=ENDE, hinten=hinten, extra=extra)

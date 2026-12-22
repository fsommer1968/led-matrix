"""Der Bär schnarcht in seiner Höhle so kräftig, dass der Hase bei jedem Atemzug über das Eis zur Höhle gezogen und wieder fortgeblasen wird. Hin und her geht es, bis er dem Bären eine Wäscheklammer auf die Nase setzt."""
import math

from szene import eff, schnarchen, szene
from _buehne import weich
from _stell import stell

NAME = "schnarchwind"
TITEL = "Der Schnarchwind"
MODELL = "Opus 5.6"

HIMMEL, EIS, EIS_H, FELS, FELS_D, SCHNEE = (24, 44, 130), (120, 185, 240), (235, 246, 255), (104, 108, 150), (30, 26, 62), (240, 245, 255)
FELL, FELL_H, SCHNAUZE, NASE, OHR = (176, 104, 48), (212, 140, 76), (240, 200, 150), (20, 14, 20), (230, 130, 110)
KLAMMER, KLAMMER_D = (255, 60, 70), (180, 20, 40)
ATEM = [(14, 38, 62), (66, 88, 112)]                    # (zieht ein, pustet aus, fertig)
HOLT, SAUGT, KNIPS, STILL, SCHLAEFT, ENDE = 116, 134, 154, 160, 186, 236


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, EIS_H)
        b.rechteck(0, 15, 64, 1, EIS)
        for y in range(14):                             # der Fels mit der Höhle
            r = round(28 * math.sqrt(max(0, 1 - ((13 - y) / 15) ** 2)))
            b.rechteck(0, y, r, 1, FELS)
        for y in range(3, 14):
            r = round(24 * math.sqrt(max(0, 1 - ((13 - y) / 11.5) ** 2)))
            b.rechteck(0, y, r, 1, FELS_D)
        b.rechteck(0, 0, 14, 1, SCHNEE)
        b.rechteck(12, 1, 5, 1, SCHNEE)
        b.rechteck(16, 2, 3, 1, SCHNEE)


def atem(f):
    """-1 zieht ein, 1 bläst, 0 Pause; dazu die Füllung des Bauchs 0 bis 1."""
    for a, b, c in [*ATEM, (SAUGT, 999, 999)]:
        if a <= f < b:
            return -1, weich(f, a, a + 20)
        if b <= f < c:
            return 1, 1 - weich(f, b, b + 16)
    return 0, 0


def baer(bild, f):
    r, voll = atem(f)
    if f >= KNIPS:                                      # Klammer sitzt: er schläft still weiter
        r, voll = 0, max(0, 1 - weich(f, KNIPS, KNIPS + 10)) + 0.15 * math.sin(f * 0.12) ** 2
    h = 5 + round(3 * voll)
    for k in range(h):                                  # Rücken und Bauch
        w = round(7 * math.sqrt(max(0.1, 1 - (k / h) ** 2.5)))
        bild.rechteck(max(0, 6 - w), 13 - k, 6 + w - max(0, 6 - w), 1, FELL)
    y = 6
    bild.rechteck(9, y + 1, 9, 7, FELL)                 # Kopf
    bild.rechteck(10, y, 7, 1, FELL)
    bild.rechteck(9, y - 1, 2, 2, FELL)                 # Ohr
    bild.setze(10, y, OHR)
    bild.rechteck(16, y + 3, 5, 4, SCHNAUZE)
    bild.rechteck(20, y + 2, 2, 2, NASE)
    bild.rechteck(13, y + 3, 3, 1, NASE)                # Augen zu
    offen = r != 0
    if offen:
        bild.rechteck(18, y + 5, 3, 2, (130, 20, 40))
    else:
        bild.rechteck(18, y + 6, 3, 1, (150, 90, 50))
    bild.rechteck(12, 13, 7, 1, FELL_H)                 # Pfote unter dem Kinn
    if f >= KNIPS:
        bild.rechteck(20, y, 2, 2, KLAMMER)
        bild.rechteck(20, y + 2, 1, 2, KLAMMER_D)
        bild.rechteck(22, y + 2, 1, 2, KLAMMER)


def wind(bild, f):
    r, _v = atem(f)
    if f >= KNIPS or r == 0:
        return
    for k in range(6):
        weg = (k * 11 + f * 2) % 42
        x = 64 - weg if r < 0 else 22 + weg
        y = 9 + (k * 3) % 5 - round((x - 22) * (0.12 if k % 2 else -0.02))
        if x > 23:
            bild.rechteck(x, max(1, min(13, y)), 4, 1, (170, 205, 255))


def hasenort(f):
    x = 50
    for a, b, c in ATEM:
        if a <= f < b:
            x = 50 - 21 * weich(f, a + 2, b - 2)
        elif b <= f < c:
            x = 29 + 21 * weich(f, b, c - 6)
    if f >= SAUGT:
        x = 50 - 24 * weich(f, SAUGT, KNIPS)
    return x


def hase(bild, f):
    x = hasenort(f)
    r, _v = atem(f)
    if f >= STILL:
        x = 26 + 11 * weich(f, STILL + 6, STILL + 20)
    y = 13
    rutscht = r != 0 and f < KNIPS and abs(hasenort(f + 1) - x) > 0.05
    if f >= SCHLAEFT:                                   # endlich Ruhe
        stell(bild, "hase", 37, 13, "liegt", 0, True)
        bild.setze(34, 12, (90, 90, 120))
        schnarchen(bild, f, 38, 5, (190, 210, 255))
        return
    if STILL + 6 <= f < STILL + 20:
        stell(bild, "hase", x, y, "geht", f // 4)
        return
    if rutscht:                                         # er stemmt sich dagegen, die Ohren wehen
        x = round(x) + (f // 2) % 2
        bild.rechteck(x - 3, 8, 6, 5, (255, 255, 255))
        bild.rechteck(x - 4, 6, 5, 4, (255, 255, 255))
        bild.setze(x - 3, 7, (0, 0, 0))
        bild.setze(x - 4, 8, (255, 130, 150))
        s = -1 if r < 0 else 1                          # Ohren in Windrichtung
        for k in range(4):
            ox = x - 1 + (s * (k + 1) if r > 0 else s * (k + 2) - 1)
            bild.rechteck(ox, 5 if k < 2 else 4, 1, 2, (255, 255, 255) if k < 3 else (60, 60, 80))
        bild.rechteck(x - 5 if r < 0 else x - 6, 13, 4, 1, (255, 255, 255))
        bild.rechteck(x + 1, 13, 4, 1, (255, 255, 255))
        for k in range(2):                              # Eis spritzt an den Füßen
            bild.setze(x + (-7 if r < 0 else 6) + k, 12 - (f + k) % 2, EIS_H)
    else:
        stell(bild, "hase", x, y, "steht", 0, True)
    if HOLT <= f < KNIPS:                               # die Klammer hält er bereit
        bild.rechteck(round(x) - 7, 8, 2, 2, KLAMMER)
        bild.setze(round(x) - 7, 10, KLAMMER_D)
        bild.setze(round(x) - 5, 10, KLAMMER)


def extra(bild, f, leer):
    baer(bild, f)
    wind(bild, f)
    hase(bild, f)


bilder = szene("kammer", [], [eff("ausruf", 16, 12, 57, 2), eff("frage", 112, 10, 52, 0), eff("ausruf", HOLT + 6, 12, 52, 0), eff("stern", KNIPS, 10, 26, 4)], ende=ENDE, hinten=hinten, extra=extra)

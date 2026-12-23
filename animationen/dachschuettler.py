"""Auf allen Dächern liegt dicker Schnee, und die Glocke im Kirchturm schlägt Mitternacht. Bei jedem Schlag rutscht einem Haus der Schnee vom Dach, und darunter ist es rot und gelb und blau, und unter dem letzten weißen Haufen sitzt der Bär mit seiner grünen Mütze."""
import math

from szene import szene
from _beiwerk import herz
from _buehne import draussen
from _figurinen import zittern
from _form import mal
from _raffen import gerafft
from _sammelsurium import baerchen
from _wunderkiste import spritzer

NAME = "dachschuettler"
TITEL = "Glockenschlag und Dachlawine"
MODELL = "Opus 5.6"

NACHT, SCHNEE = (20, 30, 104), (240, 246, 255)
HAEUSER = ((21, (240, 50, 70)), (33, (255, 206, 50)), (45, (60, 150, 255)))
MAUER, FENSTER = (96, 72, 150), (255, 224, 110)
TX, BX = 8, 58
SCHLAG = (20, 56, 92, 130)
FEST, ENDE = 166, 254


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)


def dach(b, x, y, farbe, halb=5, hoch=4):
    """Satteldach, unterste Zeile y."""
    for k in range(hoch):
        h = halb - round(k * (halb - 1) / (hoch - 1))
        b.rechteck(x - h, y - k, 2 * h + 1, 1, farbe)


def schnee(b, x, y, halb=5, hoch=4, rutscht=0.0):
    """Schnee auf dem Dach; rutscht 0 bis 1: die beiden Hälften gleiten nach links und rechts hinunter."""
    if rutscht >= 1:
        return
    for s in (-1, 1):
        for k in range(hoch):
            h = halb - round(k * (halb - 1) / (hoch - 1))
            weit = 6 * rutscht
            for q in range(0, h + 1):
                px, py = x + s * (q + weit * 0.8), y - k - 1 + weit * 0.62 + (2.5 * rutscht ** 2)
                if py < 14:
                    b.setze(px, py, SCHNEE)
                    b.setze(px, py + 1, SCHNEE)


def extra(bild, f, leer):
    # Kirchturm mit schwingender Glocke
    bild.rechteck(TX - 4, 5, 9, 9, (150, 130, 200))
    dach(bild, TX, 4, (90, 70, 170), 5, 4)
    bild.setze(TX, 0, (255, 220, 90))
    bild.rechteck(TX - 3, 6, 7, 5, (30, 24, 80))
    schwingt = max((1 - (f - t) / 34) for t in SCHLAG if f >= t) if f >= SCHLAG[0] else 0
    if f >= FEST:
        schwingt = 1
    a = 1.45 * max(0, schwingt) * math.sin((f - SCHLAG[0]) * 2 * math.pi / 17 + math.pi / 2)
    gx = TX + round(a)
    bild.setze(TX, 6, (255, 210, 70))
    bild.rechteck(gx - 1, 7, 3, 2, (255, 210, 70))
    bild.rechteck(gx - 2, 9, 5, 1, (255, 210, 70))
    bild.setze(gx + (1 if a > 0 else -1 if a < 0 else 0), 10, (255, 250, 200))
    for t in SCHLAG:                                    # Schallbögen
        u = f - t
        if 0 <= u < 14:
            for r in (5 + u * 0.5, 7.5 + u * 0.5):      # zwei kräftige Bögen
                for y in range(3, 12):
                    if abs(y - 7) < r * 0.55:
                        bild.setze(TX + math.sqrt(r * r - (y - 7) ** 2), y, (255, 235, 140))
    # drei Häuser
    for n, (x, c) in enumerate(HAEUSER):
        t = SCHLAG[n] + 6
        r = 0 if f < t else ((f - t) / 14) ** 1.4
        ruck = zittern(f) if SCHLAG[n] <= f < t else 0
        bild.rechteck(x - 4, 9, 9, 5, MAUER)
        bild.rechteck(x - 2, 10, 2, 2, FENSTER)
        bild.rechteck(x + 2, 10, 2, 2, FENSTER)
        dach(bild, x, 8, c)
        if f >= t + 3 and f < t + 18 and (f // 3) % 2:
            for dx, dy in ((0, 4), (-4, 5), (4, 5)):
                bild.setze(x + dx, dy, (255, 255, 255))
        schnee(bild, x + ruck, 8, rutscht=min(1, r))
        if f >= t + 11:                                 # unten bleiben zwei Häufchen
            for s in (-1, 1):
                bild.rechteck(x + 6 * s - 1, 13, 3, 1, SCHNEE)
                bild.setze(x + 6 * s, 12, SCHNEE)
        for s in (-1, 1):
            spritzer(bild, x + 6 * s, 13, f - t - 11, SCHNEE, 4, 1, 8)
    # der Bär sitzt die ganze Zeit davor und ist ganz verschneit
    t = SCHLAG[3] + 6
    froh = f >= FEST - 8
    baerchen(bild, BX, 13, f, froh=froh, staunt=t <= f < FEST - 8)
    mal(bild, BX + 0.5, 7, [".gwg.", "ggggg", "wwwww"], {"g": (60, 210, 110), "w": (255, 255, 255)})
    r = 0 if f < t else (f - t) / 14
    if r < 1:
        dy = 9 * r * r
        ruck = zittern(f) if SCHLAG[3] <= f < t else 0
        for k, (h, y) in enumerate(((1, 3), (2, 4), (3, 5), (4, 6), (4, 7))):
            if y + dy < 14:
                bild.rechteck(BX - h + ruck, round(y + dy), 2 * h + 1, 1, SCHNEE)
        if f < t:
            bild.rechteck(BX - 5 + ruck, 8, 11, 6, SCHNEE)
            if f > 34 and f % 36 > 5:                   # aus dem Schneehaufen schauen nur zwei Augen
                bild.setze(BX - 2 + ruck, 9, (24, 14, 34))
                bild.setze(BX + 2 + ruck, 9, (24, 14, 34))
    if f >= t + 10:
        bild.rechteck(BX - 4, 13, 9, 1, SCHNEE)
    spritzer(bild, BX, 13, f - t - 10, SCHNEE, 7, 1.6, 12)
    if f >= FEST:
        for n, (x, c) in enumerate(((27, (255, 120, 210)), (39, (120, 240, 160)))):
            u = f - FEST - 4 - 12 * n
            if u >= 0 and u % 32 < 26:                  # ein kleines Feuerwerk über den Dächern
                r = min(2, 0.5 + (u % 32) / 5)
                for k in range(8):
                    w = k * math.pi / 4
                    bild.setze(x + round(r * math.cos(w)), 2 + round(r * math.sin(w)), c)
                bild.setze(x, 2, (255, 250, 210))
        herz(bild, 58, (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)

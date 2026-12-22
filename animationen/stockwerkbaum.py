"""Im unteren Stockwerk stecken zwei Mäuse ihren Christbaum Stück für Stück zusammen, er wird höher und höher und stößt durch die Decke, darüber sitzt eine einsame Maus ganz ohne Baum. Da wächst vor ihr auf einmal eine Spitze mit Stern aus dem Boden, sie schmückt sie, und durch das Loch feiern alle zusammen."""
import math

from basis import mischen
from szene import szene
from _beiwerk import ausruf, herz
from _buehne import huepft, weich
from _gestalten import maus
from _raffen import gerafft
from _stell import platzer

NAME = "stockwerkbaum"
TITEL = "Ein Baum für zwei Stockwerke"
MODELL = "Opus 5.6"

UNTEN, OBEN, OBEN_W, DECKE, BODEN = (128, 46, 74), (30, 40, 104), (110, 66, 120), (190, 120, 70), (112, 60, 30)
TANNE, TANNE_H = (0, 135, 55), (40, 180, 90)
BX = 32
START, TAKT, BRICHT, STAUNT, SCHMUECKT, KEKS, FEST, ENDE = 12, 24, 84, 96, 122, 162, 186, 250


def hoehe(f):
    """Zeilen des Baums über dem Boden: jeder Ring schiebt ihn drei Zeilen hinauf, der dritte stößt an die Decke."""
    h = 4
    for k in range(3):
        t = START + 10 + TAKT * k
        h += 3 * weich(f, t, t + 8)
    return h


def hinten(bild, f, leer):
    warm = weich(f, SCHMUECKT + 20, FEST)
    for b, o in ((bild, mischen(OBEN, OBEN_W, round(warm * 6) / 6)), (leer, OBEN)):
        b.rechteck(0, 0, 64, 7, o)
        b.rechteck(0, 7, 64, 1, DECKE)
        b.rechteck(0, 8, 64, 7, UNTEN)
        b.rechteck(0, 15, 64, 1, BODEN)


def baum(b, h):
    """Spitze oben, darunter Zweigringe zu je drei Zeilen; Fuß auf Zeile 14."""
    top = 15 - round(h)
    for y in range(max(0, top), 14):
        k = y - top
        ring, r = divmod(k, 3)
        halb = min(6, ring + r)
        b.rechteck(BX - halb, y, 2 * halb + 1, 1, TANNE)
        if r == 2:
            b.setze(BX - halb, y, TANNE_H)
            b.setze(BX + halb, y, TANNE_H)
    b.rechteck(BX - 1, 14, 3, 1, (150, 90, 50))
    return top


def extra(bild, f, leer):
    h = hoehe(f)
    durch = f >= BRICHT
    top = 15 - round(h)
    if durch:                                           # das Loch in der Decke
        bild.rechteck(BX - 4, 7, 9, 1, UNTEN)
    baum(bild, h)
    if not durch:                                       # solange liegt die Decke darüber
        bild.rechteck(0, 7, 64, 1, DECKE)
        if f > START + TAKT * 2 + 12:                   # sie beult sich schon
            bild.rechteck(BX - 2, 6, 5, 1, DECKE)
    if top > 7 or durch:                                # Stern
        for dx, dy in ((0, 0), (-1, 0), (1, 0), (0, -1), (0, 1)):
            if top - 1 + dy != 7 or durch:
                bild.setze(BX + dx, top - 1 + dy, (255, 225, 70))
    for k in range(3):
        platzer(bild, f, BRICHT + k, BX - 4 + 4 * k, 5, DECKE, r=5, dauer=12)
    # Lämpchen: unten von Anfang an ein paar, oben von der einsamen Maus
    farben = ((255, 80, 90), (90, 180, 255), (255, 210, 60), (255, 130, 220))
    if f >= START + TAKT * 3 - 8:
        for k, (dx, y) in enumerate(((-3, 10), (2, 9), (4, 12), (-4, 13), (0, 12))):
            bild.setze(BX + dx, y, farben[(k + f // 14) % 4])
    for k, (dx, dy) in enumerate(((0, 2), (-1, 3), (2, 4))):
        if f >= SCHMUECKT + 10 * k:
            bild.setze(BX + dx, top + dy, farben[k])
    # die zwei Mäuse unten schieben Ring um Ring herein
    froh = f >= FEST
    for s in (-1, 1):
        x = BX + s * 26
        for k in range(3):
            t = START + TAKT * k
            if t - 6 <= f < t + 10:
                x = BX + s * (26 - 15 * weich(f, t - 6, t + 8))
            elif t + 10 <= f < t + TAKT - 6:
                x = BX + s * (11 + (15 if k < 2 else 9) * weich(f, t + 12, t + TAKT - 7))
        if f >= START + 3 * TAKT - 6:
            x = BX + s * 20
        traegt = any(START + TAKT * k - 6 <= f < START + TAKT * k + 10 for k in range(3)) or f < START - 6
        zurueck = any(START + TAKT * k + 12 <= f < START + TAKT * (k + 1) - 7 for k in range(2))
        y = 14 - (huepft(f + 3 * s, 1, 7) if froh or BRICHT + 8 < f < STAUNT + 8 else 0)
        maus(bild, x, y, f, links=(s > 0) != zurueck, versatz=6 + 6 * s)
        if traegt:                                      # ein halber Zweigring
            bild.rechteck(round(x - s * 6) - 2, 12, 5, 1, TANNE_H)
            bild.rechteck(round(x - s * 6) - 3, 13, 7, 1, TANNE)
    # oben sitzt die einsame Maus
    mx, my, links = 12, 6, False
    if f < BRICHT:
        pass
    elif f < STAUNT + 14:
        my -= round(2 * abs(math.sin((f - BRICHT) / 8 * math.pi))) if f < BRICHT + 8 else 0
    elif f < KEKS:
        mx = 12 + 11 * weich(f, STAUNT + 14, SCHMUECKT - 2)
        my -= 1 if SCHMUECKT <= f < SCHMUECKT + 30 and (f // 5) % 2 else 0
    else:
        mx = 23
        my -= huepft(f, 1, 7) if froh else 0
    maus(bild, mx, my, f, links, schal=(120, 150, 255) if f < SCHMUECKT else (255, 90, 90), zu_=f < BRICHT and (f // 20) % 3 == 1)
    if f < BRICHT:                                      # nur eine kleine Kerze hat sie
        bild.rechteck(18, 5, 1, 2, (235, 240, 255))
        bild.setze(18, 4, (255, 200, 60) if (f // 5) % 2 else (255, 150, 30))
    if BRICHT + 2 <= f < STAUNT + 14:
        ausruf(bild, 20, 0)
    # durch das Loch kommt ein Keks herauf
    if KEKS <= f:
        p = weich(f, KEKS, FEST - 6)
        kx, ky = BX + 11, 13 - 8 * p
        bild.rechteck(BX + 8, 7, 7, 1, UNTEN)
        bild.rechteck(kx, 0, 1, max(0, round(ky) - 1), (230, 230, 250)) if p < 1 else None
        bild.rechteck(kx - 1, round(ky) - 1, 4, 3, (240, 170, 80))
        bild.setze(kx, round(ky), (110, 50, 30))
        bild.setze(kx + 1, round(ky) - 1, (110, 50, 30))
        if p >= 1:
            bild.rechteck(BX + 8, 7, 7, 1, DECKE)
    if froh:
        herz(bild, 52, 1 + (f // 10) % 2)
        herz(bild, 5, 9 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 216)

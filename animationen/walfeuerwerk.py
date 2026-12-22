"""Eine Rakete plumpst ins Meer und verlischt, der Wal verschluckt sie, und ihm grummelt der Bauch. Es leuchtet darin immer bunter, bis er tief Luft holt und statt Wasser das allerschönste Feuerwerk aus seinem Blasloch sprüht."""
import math

from basis import mischen
from szene import blume, eff, szene
from _buehne import scheibe, weich

NAME = "walfeuerwerk"
TITEL = "Das Walfeuerwerk"
MODELL = "Opus 5.6"

HIMMEL, WELLE, WASSER, WASSER_D = (12, 16, 70), (120, 190, 240), (20, 90, 175), (14, 62, 135)
WAL, WAL_H, BAUCH, AUGE, WEISS, MAUL = (70, 110, 215), (120, 160, 245), (215, 228, 255), (12, 14, 36), (255, 255, 255), (130, 25, 60)
FORM = [".........wwwwwwwww......", "......wwwwwwwwwwwwwww...", "w....wwwwwwwwwwwwwwwwww.", "ww..wwwwwwwwwwwwwwwwwwww", ".wwwwwwwwwwwwwwwwwwwwwww", "..wwwwwwwwwwwwbbbbbbbbbb", "...wwwwwwwbbbbbbbbbbbbb.", ".....wwbbbbbbbbbbbbbb..."]
FARBEN = [(255, 80, 90), (255, 215, 60), (90, 220, 255), (255, 120, 220), (120, 245, 120)]
MEER = 11
WX, WY = 12, 7                                          # der Wal: linke Kante, oberste Zeile
FLIEGT, PLUMPST, SCHNAPPT, ZU, GRUMMELT, HOLT, SPRUEHT, FERTIG, ENDE = 6, 34, 52, 66, 74, 126, 138, 214, 246
ZIEL = 44


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, MEER, HIMMEL)
        b.rechteck(0, MEER, 64, 1, WELLE)
        b.rechteck(0, MEER + 1, 64, 2, WASSER)
        b.rechteck(0, MEER + 3, 64, 2, WASSER_D)
        for x, y in ((4, 2), (58, 1)):
            b.setze(x, y, (240, 240, 210))


def wal_ort(f):
    x = WX + 5 * (weich(f, PLUMPST + 8, SCHNAPPT) - weich(f, ZU, ZU + 16))
    y = WY + (1 if (f // 18) % 2 else 0)
    if GRUMMELT <= f < HOLT and (f // 14) % 2:
        x += (0, 1)[(f // 2) % 2]
    if HOLT <= f < SPRUEHT:                             # er holt tief Luft
        y = WY - round(1.5 * weich(f, HOLT, SPRUEHT))
    if SPRUEHT <= f < FERTIG:
        y = WY + (1 if (f // 9) % 2 else 0)
    return round(x), y


def wal(bild, f):
    x, y = wal_ort(f)
    unter = [list(z) for z in bild.px]
    bild.figur(x, y, FORM, {"w": WAL, "b": BAUCH})
    bild.rechteck(x + 10, y, 6, 1, WAL_H)
    if GRUMMELT - 6 <= f < FERTIG - 20:                 # der Bauch leuchtet, erst schwach, dann immer bunter
        stark = weich(f, GRUMMELT - 6, HOLT)
        c = FARBEN[(f // (8 if f < 104 else 5)) % 5]
        scheibe(bild, x + 13, y + 5, 1.6 + 1.5 * stark, mischen(BAUCH, c, 0.55 + 0.45 * stark))
        if f > 96:
            scheibe(bild, x + 13, y + 5, 1.1, FARBEN[(f // 5 + 2) % 5])
    for yy in range(MEER + 1, 16):                      # unter Wasser ein wenig dunkler
        for xx in range(64):
            if bild.px[yy][xx] != unter[yy][xx] and bild.px[yy][xx] in (WAL, BAUCH):
                bild.px[yy][xx] = mischen(bild.px[yy][xx], WASSER_D, 0.3)
    # Auge
    ax, ay = x + 19, y + 3
    if SPRUEHT <= f < FERTIG or f % 60 in (3, 4, 5):
        bild.rechteck(ax, ay + 1, 2, 1, AUGE)
    else:
        gross = GRUMMELT <= f < SPRUEHT
        bild.rechteck(ax, ay, 2, 2, WEISS)
        bild.setze(ax + (0 if gross else 1), ay + 1, AUGE)
    if SCHNAPPT - 6 <= f < ZU - 4:                      # Maul auf
        bild.rechteck(x + 20, y + 5, 4, 2, MAUL)
    # die Schwanzflosse winkt
    if (f // 10) % 2:
        bild.rechteck(x, y + 1, 2, 1, WAL)


def rakete_fliegt(bild, f):
    if FLIEGT <= f < PLUMPST:                           # in hohem Bogen, der Funke wird schwächer
        p = (f - FLIEGT) / (PLUMPST - FLIEGT)
        x, y = 66 + (ZIEL - 66) * p, 6 + 4 * p - 18 * p * (1 - p)
        bild.rechteck(round(x) - 1, round(y), 3, 2, (255, 70, 80))
        bild.setze(round(x) - 2, round(y), WEISS)
        for k in range(1, 4):
            if p < 0.75 or k == 1:
                bild.setze(x + 1 + k, y - 0.5 * k + 0.5, (255, 200, 60) if k < 3 else (190, 100, 20))
    elif PLUMPST <= f < ZU - 6:
        u = f - PLUMPST
        x, y = ZIEL - 4 * weich(f, SCHNAPPT - 4, ZU - 6), MEER - 1 + min(2, u // 4)
        bild.rechteck(round(x) - 1, y, 3, 2, (150, 60, 90))
        if u < 24:                                      # pfft
            for k in range(3):
                w = u - 5 * k
                if 0 <= w < 18:
                    bild.rechteck(ZIEL + round(math.sin(w * 0.4 + k)), MEER - 1 - w // 3, 2, 1, (150, 155, 190))
        if u < 12:
            for s in (-1, 1):
                for k in range(3):
                    bild.setze(ZIEL + s * (2 + k + u * 0.4), MEER - 1 - (3 - k) * u * 0.25 + u * u * 0.08, WELLE)


def feuerwerk(bild, f):
    if not SPRUEHT <= f < FERTIG:
        return
    x, y = wal_ort(f)
    x += 12
    u = f - SPRUEHT
    aus = 1 if f < FERTIG - 14 else 0
    if aus:
        bild.rechteck(x, 1, 1, max(0, y - 1), WEISS if (f // 3) % 2 else (255, 240, 160))
        bild.rechteck(x - 1, 0, 3, 1, (255, 240, 160))
    for k, farbe in enumerate(FARBEN):                  # jede Farbe fällt in einem eigenen Bogen zurück ins Meer
        for s in (-1, 1):
            for m in range(5):
                p = (u * 0.028 + m / 5) % 1
                if p > u * 0.028 or not aus and p < (f - FERTIG + 14) * 0.05:
                    continue
                weit = 4 + 3 * k
                bild.setze(x + s * (1 + weit * p), 0.4 * k * (1 - p) + 8.5 * p * p, farbe)
    for n, (dt, bx, by) in enumerate(((14, 50, 4), (30, 56, 5), (46, 48, 4))):
        blume(bild, f, SPRUEHT + dt, bx, by, FARBEN[(n + 1) % 5], 4)


def extra(bild, f, leer):
    feuerwerk(bild, f)
    wal(bild, f)
    rakete_fliegt(bild, f)


bilder = szene("kammer", [], [eff("frage", GRUMMELT + 8, 18, 42, 2), eff("ausruf", HOLT - 14, 18, 42, 2), eff("herz", FERTIG, 24, 42, 5)], ende=ENDE, hinten=hinten, extra=extra)

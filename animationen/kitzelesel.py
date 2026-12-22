"""An der Decke hängt ein bunter Esel aus Papier voller Bonbons, die Maus zieht am Schwanz, und nichts passiert, der Bär schüttelt ihn, und wieder nichts. Da kitzelt ihn die kleine Feder am Bauch, der Esel kichert, lacht immer lauter, und alle Bonbons purzeln heraus."""
import math

from szene import szene
from _beiwerk import baer, frage
from _buehne import huepft, weich
from _form import mal
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _stell import zimmer
from _strahlen import strahlen

NAME = "kitzelesel"
TITEL = "Der Papieresel ist kitzelig"
MODELL = "Opus 5.6"

WAND = (30, 40, 120)
# bunt gestreift: der Papieresel schaut nach rechts
ESEL = ["..........a.a...", "..........a.a...", ".........aaaaa..", "........bbkbbbb.", "....aaaaaaaaaaaa", "aabbbbbbbbbb.www", "a.cccccccccc....", "a.dddddddddd....", "..aaaaaaaaaa....", "..bb..b..b.bb...", "..cc..c..c.cc..."]
EF = {"a": (255, 80, 130), "b": (255, 210, 60), "c": (80, 200, 255), "d": (120, 230, 120), "k": (24, 14, 44), "w": (255, 255, 255), "m": (150, 20, 60)}
BONBONS = ((255, 90, 110), (255, 220, 70), (110, 210, 255), (140, 240, 130), (240, 140, 255), (255, 160, 60))
EX = 32
ZIEHT, LAESST, SCHUETTELT, GENUG, VOGEL, KITZELT, LACHT, PLATZT, ENDE = 18, 46, 62, 96, 108, 128, 146, 166, 254
SPATZ = ["..yy.", ".ykyo", "yyyy.", ".yy.."]
SF = {"y": (255, 225, 90), "k": (20, 14, 40), "o": (255, 140, 40)}


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (170, 104, 96), (104, 62, 72), 14)
    for b in (bild, leer):
        for k in range(9):                              # Wimpel an der Decke
            b.rechteck(3 + 7 * k, 0, 3, 1, BONBONS[k % 6])
            b.setze(4 + 7 * k, 1, BONBONS[k % 6])
    for n in range(3):
        strahlen(bild, f, PLATZT + 14 + 24 * n, (9, 55, 14, 50)[n], (5, 5, 4, 4)[n], ((255, 250, 210), BONBONS[n + 1]), 4, WAND, 26)


def extra(bild, f, leer):
    # der Esel hängt an der Schnur
    s, dy = 0, 0
    if ZIEHT <= f < LAESST:
        s = -1 if (f // 6) % 2 else 0
    elif SCHUETTELT <= f < GENUG:
        s = round(2 * math.sin(f * 0.8))
    elif KITZELT + 6 <= f < LACHT:
        s = 1 if (f // 4) % 3 == 0 else 0
    elif LACHT <= f:
        s = 1 if (f // 2) % 2 and f < PLATZT + 40 else 0
        dy = 1 if (f // 3) % 2 and f < PLATZT + 40 else 0
    lacht = f >= KITZELT + 6
    z = list(ESEL)
    if lacht:
        z[3] = "........bnnbbbb." if (f // 6) % 2 or f > LACHT else z[3]
        if f >= LACHT:
            z[4], z[5] = "....aaaaaaaaammm", "aabbbbbbbbbb.wmw"
    if lacht and (f // 7) % 2:                          # er strampelt
        z[-1] = ".cc..c...c..cc.."
    bild.rechteck(EX, 1, 1, 3, (250, 240, 220))
    mal(bild, EX + s, 12 - dy, z, {**EF, "n": (150, 80, 60)})
    if lacht:                                           # hihi, haha
        for k in range(2 if f < LACHT else 4):
            if (f // 4 + k) % 2:
                bild.setze(EX + 10 + k, 5 + 2 * (k % 3), (255, 245, 170))
    # die Maus zieht am Schwanz
    if f < LAESST:
        mx = 8 + 11 * weich(f, 6, ZIEHT)
        zieht = f >= ZIEHT
        maus(bild, mx - ((f // 6) % 2 if zieht else 0), 13, f)
        if zieht:
            bild.linie(round(mx) + 2, 11, EX - 8 + s, 8, EF["a"])
    else:
        mx = 19 - 5 * weich(f, LAESST, LAESST + 8)
        maus(bild, mx, 13 - (huepft(f, 3, 8) if f > PLATZT + 6 else 0), f)
        if f < SCHUETTELT:
            frage(bild, 15, 3)
    # der Bär schüttelt ihn
    if f < SCHUETTELT:
        bx = 57
    elif f < GENUG:
        bx = 57 - 9 * weich(f, SCHUETTELT, SCHUETTELT + 8)
        bild.rechteck(round(bx) - 8 + s, 8, 4, 2, (190, 114, 54))
        bx += s * 0.5
    else:
        bx = 48 + 9 * weich(f, GENUG, GENUG + 10)
    baer(bild, bx, 13 - (huepft(f, 2, 9) if f > PLATZT + 6 else 0), f, froh=f > PLATZT, zu_=SCHUETTELT + 8 < f < GENUG and (f // 8) % 2 == 1)
    if GENUG + 4 <= f < VOGEL + 14:
        frage(bild, 47, 3)
    # der kleine Vogel mit der Feder
    if f >= VOGEL:
        p = weich(f, VOGEL, KITZELT)
        vx, vy = 46 - 2 * p, -1 + 14 * p
        if KITZELT <= f:
            vx, vy = 44, 13
        zz = list(SPATZ)
        if f < KITZELT and (f // 3) % 2:
            zz[1], zz[2] = "yykyo", ".yyy."
        if f >= PLATZT:                                 # er hüpft zur Seite und freut sich
            vx = 44 + 2 * weich(f, PLATZT, PLATZT + 8)
            vy = 13 - huepft(f, 2, 7)
        mal(bild, vx, vy, zz, SF, True)
        if KITZELT <= f < PLATZT:                       # die Feder am Bauch
            q = (f // 3) % 2
            bild.linie(41, 11, 37 - q, 12 - q, (255, 255, 255))
            bild.setze(36 - q, 12 - q, (200, 240, 255))
            bild.setze(37 - q, 13 - q, (200, 240, 255))
        elif f < KITZELT:
            bild.linie(round(vx) - 3, round(vy) - 2, round(vx) - 7, round(vy) - 1, (255, 255, 255))
    # die Bonbons
    if f >= PLATZT:
        for k in range(20):
            t0 = PLATZT + 2 * k
            u = f - t0
            if u >= 0:
                zx = 19 + (k * 7) % 27
                if zx in (43, 44, 45, 46):
                    zx = 40
                ziel = 13 if k % 3 else 12
                y = 9 + 0.12 * u * u
                x = EX - 4 + (k * 5) % 9 + (zx - EX + 4 - (k * 5) % 9) * min(1, u / 8)
                if y < ziel:
                    bild.rechteck(round(x), round(y), 2, 1, BONBONS[k % 6])
                else:
                    bild.rechteck(zx, ziel, 2, 1, BONBONS[k % 6])
        if f > PLATZT + 30:
            herzen(bild, f, PLATZT + 30, ((22, 4), (46, 4)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 180)

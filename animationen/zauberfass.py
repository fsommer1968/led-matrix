"""Die Maus sitzt zitternd im Tiefschnee, da kommt der große Bernhardiner mit seinem kleinen Fässchen am Hals, heraus zieht er eine Tasse, dann einen Lehnstuhl, dann eine Stehlampe und zuletzt einen ganzen Kaminofen. Und im Schneesturm sitzen beide so gemütlich wie in der Stube."""
import math

from basis import mischen
from szene import szene
from _beiwerk import ausruf, herz
from _buehne import draussen, weich
from _figurinen import bogen
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import zu
from _truhe import gross

NAME = "zauberfass"
TITEL = "Das Fässchen des Bernhardiners"
MODELL = "Opus 5.6"

NACHT = (26, 40, 104)
HUND = ["....bbbb........", "...bbwwbb.......", "...bkwwkb.......", "..nwwwwwbb......", "..wwwwwwbbbbbb..", "..wwwwwwbbbbbbbw", "...www.wbbbbbbbw", "....wwwwwwbbbbww", "....wwwwwwwwwww.", "....ww.ww..ww.ww", "....ww.ww..ww.ww"]
HF = {"b": (206, 116, 50), "w": (250, 246, 236), "k": (24, 14, 34), "n": (50, 34, 60), "z": (255, 100, 130)}
STUHL = [".rrrrr.....", "rrrrrrr....", "rrrrrrr....", "rrrrrrr....", "rrrrrrrrrrr", "rrrrrrrrrrr", "rrrrrrrrrrr", ".d.......d."]
SF = {"r": (220, 50, 90), "d": (160, 90, 60)}
LAMPE = ["..yyy..", ".yyyyy.", "yyyyyyy", "...d...", "...d...", "...d...", "...d...", "...d...", "...d...", "...d...", "...d...", ".ddddd."]
LF = {"y": (255, 220, 90), "d": (170, 130, 200)}
OFEN = ["...e.....", "...e.....", "...e.....", "eeeeeeeee", ".eeeeeee.", ".efffffe.", ".efffffe.", ".efffffe.", ".eeeeeee.", ".e.....e."]
OF = {"e": (96, 104, 160), "f": (255, 120, 30)}
TASSE = ["wwww.", "wrrww", "wrrww", "wwww."]
TF = {"w": (255, 255, 255), "r": (90, 170, 255)}
MX, HX, FASS = 9, 53, (47, 9)                           # Maus, Hund, Fässchen
KOMMT, DA, T1, T2, T3, T4, RUHT, ENDE = 14, 44, 54, 82, 112, 142, 172, 254
FLUG = 16


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    warm = weich(f, T3 + FLUG, T3 + FLUG + 8)
    if warm > 0:                                        # Schein der Lampe
        for y in range(3, 14):
            h = 3 + (y - 3)
            bild.rechteck(23 - h, y, 2 * h + 1, 1, mischen(NACHT, (120, 84, 90), 0.6 * warm))


def hund(b, x, y, f, froh=False, liegt=False):
    z = list(HUND)
    if zu(f, 48, 12) or froh and (f // 12) % 3 == 1:
        z[2] = "...bwwwwb......."
    if froh:
        z[6] = "...wzw.wbbbbbbbw"
    if liegt:
        z = z[:8] + [".wwwwwwwwwwwwwww"]
    mal(b, x, y, z, HF)
    # das Fässchen am Halsband
    oben = y - 4 if not liegt else y - 2
    b.rechteck(round(x) - 6, oben - 1, 4, 1, (230, 50, 60))
    b.rechteck(round(x) - 7, oben, 5, 3, (196, 124, 60))
    b.rechteck(round(x) - 7, oben, 1, 3, (255, 215, 90))
    b.rechteck(round(x) - 3, oben, 1, 3, (255, 215, 90))


def extra(bild, f, leer):
    # Schneesturm: Flocken treiben schräg vorbei
    for k in range(9):
        x = (k * 23 + 70 - f * (1.3 + 0.3 * (k % 3))) % 72 - 4
        y = (k * 7 + f * 0.45) % 15
        bild.setze(x, y, (190, 204, 240))
    # was schon dasteht
    dinge = ((T2, STUHL, SF, 9, 13), (T3, LAMPE, LF, 23, 13), (T4, OFEN, OF, 35, 13))
    for t, z, fb, zx, zy in dinge:
        if f < t:
            continue
        p = min(1, (f - t) / FLUG)
        if p < 1:
            x, y = bogen(p, FASS[0], FASS[1] + 2, zx, zy, 1.5)
            gross(bild, x, y, z, fb, max(0.12, p))
        else:
            fb = dict(fb)
            if t == T4:
                fb["f"] = (255, 120, 30)
            mal(bild, zx, zy, z, fb)
            if t == T4:
                for k in range(5):
                    h = 1 + (f // 4 + k * 2) % 3
                    bild.rechteck(33 + k, 12 - h, 1, h, (255, 220, 80))
                    bild.rechteck(33 + k, 9, 1, 3 - h, (150, 40, 40)) if h < 3 else None
                u = (f - t) % 30
                bild.rechteck(33 + u // 12, 2 - u // 10, 2, 1, (200, 206, 235))
            if t == T3:
                bild.rechteck(21, 2, 5, 1, (255, 245, 190))
    # der Hund
    hx = 76 - (76 - HX) * weich(f, KOMMT, DA)
    liegt = f >= RUHT
    zieht = any(t - 4 <= f < t + 4 for t in (T1, T2, T3, T4))
    hund(bild, hx - (1 if zieht and (f // 2) % 2 else 0), 13 - ((f // 4) % 2 if KOMMT < f < DA else 0), f, froh=f >= T1, liegt=liegt)
    # die Maus: erst friert sie im Schnee, dann sitzt sie im Lehnstuhl
    kalt = f < T1 + 14
    my, mx = 13, MX
    if f >= T2:
        p = min(1, max(0, (f - T2 - FLUG + 6) / 8))
        my = 13 - round(4 * p) - round(3 * math.sin(p * math.pi))
        mx = MX + 1
    maus(bild, mx + ((f // 2) % 2 if kalt else 0), my, f, zu_=liegt and (f // 24) % 2 == 1)
    if kalt:
        bild.rechteck(MX - 5, 12, 11, 2, (225, 232, 250))
        bild.rechteck(MX - 4, 11, 2, 1, (225, 232, 250))
    if T1 <= f:
        p = min(1, (f - T1) / FLUG)
        if p < 1:
            x, y = bogen(p, FASS[0], FASS[1] + 2, MX + 6, 12, 3)
            gross(bild, x, y, TASSE, TF, max(0.3, p))
        else:
            x, y = round(mx) + 6, my
            mal(bild, x, y, TASSE, TF)
            if (f // 8) % 2:
                bild.setze(x - 1, y - 5, (235, 240, 255))
            else:
                bild.setze(x, y - 6, (235, 240, 255))
    if T2 + 4 <= f < T2 + 20 or T4 + 2 <= f < T4 + 20:
        ausruf(bild, 1, 1)
    if f >= RUHT + 6:
        herz(bild, 45, 0 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)

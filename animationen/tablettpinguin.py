"""Der Pinguin trägt als Kellner ein Tablett voller Gläser über das Eis, rutscht aus, und die Gläser fliegen in hohem Bogen durch die Luft. Er schlittert auf dem Bauch hinterher und fängt eines nach dem anderen wieder auf, die Robbe klatscht, und er verbeugt sich."""
import math

from szene import eff, szene
from _buehne import huepft, weich
from _figurinen import bogen
from _form import mal
from _raffen import gerafft
from _stell import stell, zu
from _strahlen import strahlen

NAME = "tablettpinguin"
TITEL = "Der Tablettpinguin"
MODELL = "Opus 5.6"

NACHT, EIS, EIS_H, EIS_D = (18, 26, 100), (150, 205, 250), (232, 246, 255), (90, 140, 220)
PINGU = ["..kkkk.", ".kkkkk.", ".kwkwoo", "kkwwwk.", "kwrrrwk", "kwwwwwk", ".wwwww.", ".oo.oo."]
BAUCH = ["......kkkk..", ".kkkkkkkkkk.", "okkkkkkkwkoo", "okwwwwwwwww.", "..wwwwwwww.."]
PF = {"k": (60, 74, 150), "w": (255, 255, 255), "o": (255, 160, 40), "r": (240, 45, 70)}
SILBER, SILBER_D = (226, 232, 250), (140, 150, 196)
SAFT = ((255, 70, 100), (255, 215, 60), (90, 225, 130), (190, 120, 255))
STELLE = (-6, -2, 2, 6)                                 # Platz der vier Gläser auf dem Tablett
RUTSCHT, SCHLITTERT, STEHT, VERBEUGT, ENDE = 58, 70, 166, 186, 254
FAENGT = (92, 112, 132, 152)                            # in diesen Bildern landen die Gläser


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, NACHT)
        for x, y in ((3, 2), (61, 2)):
            b.setze(x, y, (150, 165, 235))
        b.rechteck(0, 13, 64, 1, EIS_H)
        b.rechteck(0, 14, 64, 2, EIS)
        for x, w in ((8, 5), (30, 7), (52, 4)):
            b.rechteck(x, 15, w, 1, EIS_D)


def glas(bild, x, y, n, schief=0):
    """Kelch, 3 breit und 4 hoch, unterste Zeile y."""
    x, y = round(x), round(y)
    if schief % 4 == 2:                                 # liegt quer in der Luft
        bild.rechteck(x - 1, y - 2, 2, 3, SAFT[n])
        bild.rechteck(x + 1, y - 1, 2, 1, SILBER)
        return
    um = -1 if schief % 4 == 3 else 1
    bild.rechteck(x - 1, y - 3 if um > 0 else y - 1, 3, 2, SAFT[n])
    bild.setze(x, y - 1 if um > 0 else y - 2, SILBER)
    bild.rechteck(x - 1, y if um > 0 else y - 3, 3, 1, SILBER)


def px(f):
    """Weg des Pinguins."""
    if f < RUTSCHT:
        return -8 + 18 * min(1, f / (RUTSCHT - 4))
    if f < STEHT:
        return 10 + 25 * min(1, max(0, (f - RUTSCHT) / (STEHT - 6 - RUTSCHT)))
    return 35


def tablett(bild, x, y, kipp=0.0):
    for d in range(-8, 9):
        bild.setze(x + d, y + d * kipp, SILBER if abs(d) < 8 else SILBER_D)


def extra(bild, f, leer):
    x = px(f)
    # die Robbe schaut zu und klatscht
    klatscht = f >= STEHT + 6
    stell(bild, "robbe", 55, 13 - (huepft(f, 1, 6) if klatscht else 0), "steht", links=True, farben=None)
    kipp = 0.0
    if f < RUTSCHT:                                     # stolz mit Tablett über dem Kopf
        geht = f < RUTSCHT - 4
        y = 12 - ((f // 4) % 2 if geht else 0)
        ty = y - 8
        z = list(PINGU)
        if geht and (f // 4) % 2:
            z[-1] = "..oo.oo"
        mal(bild, x, y, z, PF)
    elif f < SCHLITTERT:                                # hoppla: Er kippt nach vorn
        p = (f - RUTSCHT) / (SCHLITTERT - RUTSCHT)
        y = 12 - round(2 * math.sin(math.pi * p))
        ty = 4 + 3.6 * p
        kipp = 0.25 * math.sin(math.pi * p)
        mal(bild, x, y, PINGU if p < 0.4 else BAUCH, PF)
    elif f < STEHT:                                     # schlittert auf dem Bauch
        ty = 7.6
        mal(bild, x, 12, BAUCH, PF)
        if (f // 2) % 2:                                # Eis spritzt
            bild.setze(x - 8, 12, EIS_H)
            bild.setze(x - 10, 11, EIS_H)
    else:
        p = weich(f, STEHT, STEHT + 8)
        y = 12
        ty = 7.6 - 3.6 * p
        z = list(PINGU)
        u = f - VERBEUGT
        verbeugt = 0 <= u < 40 and u % 24 < 14
        if p < 0.5:
            z = BAUCH
        elif verbeugt:                                  # tiefe Verbeugung, das Tablett bleibt gerade
            z = [".......", "..kkkkk", ".kkkkkk", ".kkwkwo", "kwrrrwk", "kwwwwwk", ".wwwww.", ".oo.oo."]
        elif zu(f, 47) or f > VERBEUGT + 40 and (f // 10) % 2:
            z[2] = ".kwwwoo"
        mal(bild, x, y, z, PF)
    tx, ty = round(x) + (1 if RUTSCHT <= f < STEHT else 0), round(ty)
    tablett(bild, tx, ty, kipp)
    # die Gläser
    for n, d in enumerate(STELLE):
        t = FAENGT[n]
        if RUTSCHT + 4 <= f < t:                        # im hohen Bogen, jedes verschieden lang
            q = (f - RUTSCHT - 4) / (t - RUTSCHT - 4)
            x0, x1 = px(RUTSCHT + 4) + d, px(t) + 1 + d
            gx = x0 + (x1 - x0) * q + (4 + 3.4 * n) * math.sin(math.pi * q)
            gy = 3 + 3.6 * q + (2 if q < 0.1 else 0)
            hoch = 3.2 + 0.8 * n
            gy = 4 + 3 * q - hoch * math.sin(math.pi * q) + 1.6 * math.sin(4 * math.pi * q) * (n % 2)
            glas(bild, gx, min(9, max(3, gy)), n, (f + 3 * n) // 5 % 4)
        else:
            glas(bild, tx + d, ty - 1 + round(d * kipp) + (1 if t <= f < t + 3 else 0) * 0, n)
        if t <= f < t + 7:                              # pling
            u = f - t
            for s in (-1, 1):
                bild.setze(tx + d + s * (2 + u // 3), ty - 4 - u // 2, (255, 250, 200))
    for t, sx, sy, c in ((14, 10, 5, 0), (34, 58, 4, 1), (52, 14, 5, 2)):
        strahlen(bild, f, VERBEUGT + t, sx, sy, (((255, 215, 70), (255, 80, 120)), ((120, 235, 255), (255, 215, 70)), ((140, 240, 140), (255, 240, 200)))[c], 4, NACHT, 26)


bilder = gerafft(szene("kammer", [], [eff("ausruf", RUTSCHT, 14, 53, 1), eff("herz", VERBEUGT + 6, 24, 58, 5)], ende=ENDE, hinten=hinten, extra=extra), 247)

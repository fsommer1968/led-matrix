"""Der Affe sitzt mit geschlossenen Augen im dampfenden Bad, und auf seinem Kopf wächst der Schnee zu einem Turm, der ihn immer tiefer drückt. Als sich noch ein Vogel daraufsetzt, geht der Affe unter, und der Vogel schwimmt plötzlich auf dem Wasser."""
import math

from szene import eff, szene
from _buehne import weich

NAME = "affenbad"
TITEL = "Das Affenbad"
MODELL = "Opus 5.6"

HIMMEL, WASSER, WASSER_D, WELLE, STEIN, SCHNEE, DAMPF = (26, 34, 96), (40, 165, 190), (20, 120, 160), (150, 230, 235), (110, 115, 150), (238, 243, 255), (120, 140, 200)
A = {"f": (190, 150, 110), "g": (255, 140, 120), "r": (235, 90, 85), "k": (70, 10, 20), "w": (255, 255, 255), "m": (150, 30, 50)}
AFFE = ["...fffffff...", "..fffffffff..", ".ffggfffggff.", "ffgggggggggff", "rfgggggggggfr", "ffggrgggrggff", ".fgggggggggf.", ".ffgggggggff.", "..fffffffff..", ".fffffffffff.", "fffffffffffff", "fffffffffffff"]
V = {"b": (255, 205, 0), "k": (10, 10, 20), "o": (255, 110, 0), "d": (225, 150, 0)}
VOGEL = [".bbb...", "obkb..b", ".bbddbb", "..bbbb."]
MX, WY = 32, 12                                         # Mitte des Affen, Wasserlinie
VOLL, KOMMT, SITZT, WEG, AUF, LACHT, HOPS, OBEN, ENDE = 92, 98, 122, 140, 170, 186, 198, 212, 248
HOCH = 6                                                # so viele Zeilen Schnee


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, WY, HIMMEL)
        b.rechteck(0, WY, 64, 1, WELLE)
        b.rechteck(0, WY + 1, 64, 1, WASSER)
        b.rechteck(0, WY + 2, 64, 2, WASSER_D)
        for x, w, h in ((0, 9, 5), (55, 9, 5)):         # verschneite Steine am Rand
            b.rechteck(x, WY - h + 4, w, h, STEIN)
            b.rechteck(x, WY - h + 2, w, 2, SCHNEE)
    for n, x in enumerate((13, 18, 46, 51)):            # Dampf steigt auf
        v = (f + 11 * n) % 36
        y = round(WY - 1 - v * 0.33)
        bild.rechteck(x + (1 if (v // 9) % 2 else 0), y, 1, 2, DAMPF)


def tiefe(f):
    """Um wie viele Zeilen der Affe schon eingesunken ist."""
    return 5 * weich(f, 26, VOLL) + 9 * weich(f, SITZT, WEG)


def schneeturm(f):
    return min(HOCH, max(0, round(HOCH * (f - 14) / (VOLL - 14))))


def affe(bild, f):
    if WEG + 2 <= f < AUF:
        return
    vorher = f < AUF
    if vorher:
        y = 3 + round(tiefe(f))
        x = MX - 6
    else:
        y = 4 + round(12 * (1 - weich(f, AUF, AUF + 14)))
        x = MX - 6
    for dy, z in enumerate(AFFE):
        if y + dy < WY:
            bild.figur(x, y + dy, [z], A)
    zu = vorher or f >= OBEN + 6 and f % 30 > 12
    for ax in (x + 3, x + 8):
        if y + 4 < WY:
            if zu:                                      # selig geschlossene Augen
                bild.rechteck(ax, y + 4, 2, 1, A["k"])
            else:
                bild.rechteck(ax, y + 3, 2, 2, A["w"])
                bild.setze(ax + (1 if f < HOPS + 7 else 0), y + (3 if f >= HOPS else 4), A["k"])
    if y + 7 < WY:
        if f >= LACHT:
            bild.rechteck(x + 4, y + 7, 5, 1, A["m"])
            bild.setze(x + 3, y + 6, A["m"])
            bild.setze(x + 9, y + 6, A["m"])
        else:
            bild.rechteck(x + 5, y + 7, 3, 1, A["m"])
    if vorher:                                          # der Turm auf dem Kopf
        n = schneeturm(f)
        for k in range(n):
            h = (4, 4, 3, 3, 2, 2)[k]
            yy = y - 1 - k
            if yy < WY:
                bild.rechteck(MX - h, yy, 2 * h + 1, 1, SCHNEE)
    if f >= AUF:                                        # Tropfen und Wellen
        u = f - AUF
        if u < 16:
            for s in (-1, 1):
                for k in range(3):
                    bild.setze(MX + s * (7 + u * 0.5 + 2 * k), WY - 2 - k - u * 0.5 + u * u * 0.06, WELLE)


def flocken(bild, f):
    for n in range(9):
        v = (f * 0.35 + n * 5.3) % 16
        x = (n * 7 + 3 + round(math.sin(v * 0.6 + n))) % 64
        if v < WY and f < VOLL + 10 and not 23 < x < 41:
            bild.setze(x, v, SCHNEE)
    if 10 < f < VOLL:                                   # und genau über dem Affen schneit es besonders
        for k in range(3):
            v = (f * 0.4 + k * 3) % 9
            oben = 3 + round(tiefe(f)) - schneeturm(f)
            if v < oben:
                bild.setze(MX - 2 + 2 * k, v, SCHNEE)


def vogel(bild, f):
    if f < KOMMT:
        return
    y0 = 3 + round(tiefe(f)) - HOCH
    flug = False
    if f < SITZT:
        p = weich(f, KOMMT, SITZT)
        x, y = 62 + (MX - 3 - 62) * p, 1 - 1 * p
        flug = True
    elif f < AUF:
        x, y = MX - 3, min(WY - 4, y0 - 4)
        if f >= WEG:
            y = WY - 4 + (1 if (f // 9) % 2 else 0)
    elif f < HOPS:                                      # der Affe kommt darunter hervor und schiebt ihn beiseite
        p = weich(f, AUF, AUF + 8)
        x, y = MX - 3 + 14 * p, WY - 4 + (1 if (f // 9) % 2 else 0)
    elif f < OBEN:
        p = (f - HOPS) / (OBEN - HOPS)
        x, y = MX + 11 - 14 * p, (WY - 4) * (1 - p) - 4 * p * (1 - p)
        flug = True
    else:
        x, y = MX - 3, 0
    x, y = round(x), max(0, round(y))
    for dy, z in enumerate(VOGEL):
        if y + dy < WY:
            bild.figur(x, y + dy, [z], V)
    if flug and (f // 3) % 2:
        bild.rechteck(x + 3, y, 2, 2, V["d"])
    if WEG <= f < AUF:                                  # Ringe auf dem Wasser
        r = 5 + (f - WEG) // 3 % 9
        for s in (-1, 1):
            bild.rechteck(MX + s * r - 1, WY + 1, 3, 1, WELLE)


def extra(bild, f, leer):
    flocken(bild, f)
    affe(bild, f)
    vogel(bild, f)


bilder = szene("kammer", [], [eff("ausruf", WEG + 4, 18, 41, 2), eff("herz", OBEN + 6, 26, 46, 4)], ende=ENDE, hinten=hinten, extra=extra)

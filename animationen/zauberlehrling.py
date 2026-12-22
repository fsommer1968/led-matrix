"""Die Maus im Zauberhut mag keinen Schnee fegen und verzaubert den Besen, der fegt ganz allein und hört nicht mehr auf, sie zaubert noch einmal, da sind es zwei, dann vier, und alle fegen den Schnee auf die Maus. Bis nur noch ihr Hut herausschaut, da kommt der große Zauberer, die Besen fallen um, und nun fegt sie selbst."""
import math

from szene import szene
from _beiwerk import ausruf, zzz
from _buehne import huepft, weich
from _figurinen import zittern
from _form import mal, strich
from _raffen import gerafft
from _stell import zu

NAME = "zauberlehrling"
TITEL = "Die Besen, die sie rief"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN = (44, 40, 128), (228, 236, 252), (124, 140, 200)
MAUS = ["...v..", "..vv..", ".vyvv.", "vvvvvv", ".bbkba", ".bbbb.", "abbb.."]
MF = {"v": (170, 90, 255), "y": (255, 230, 90), "a": (255, 120, 160), "b": (196, 200, 226), "k": (18, 12, 34)}
BESEN = ["..h..", "..h..", "..h..", "..h..", ".rrr.", ".sss.", "sksks", "sssss", "s.s.s"]
BF = {"h": (230, 150, 90), "w": (255, 255, 255), "k": (24, 16, 44), "r": (240, 60, 70), "s": (255, 205, 90)}
ZAUBERER = ["....v...", "...vv...", "..vyvv..", ".vvvvyv.", "vvvvvvvv", ".hhkhkh.", ".hhhhnn.", ".wwwwww.", "vvwwwwvv", "vyvwwvvh", "vvvwwvyv", ".vvvvvv.", ".vvvvvv."]
ZF = {"v": (90, 110, 255), "y": (255, 230, 90), "h": (248, 206, 170), "n": (250, 150, 130), "k": (20, 14, 34), "w": (250, 250, 255)}
MX = 12
ZAPP1, RUHT, WECKT, ZAPP2, ZAPP3, VOLL, KOMMT, HALT, FALLEN, FEGT, ENDE = 24, 40, 82, 92, 116, 156, 160, 182, 186, 206, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
        for x, y in ((3, 2), (24, 1), (40, 3), (58, 1)):
            b.setze(x, y, (190, 190, 250))


def berg(b, f):
    """Der Schneehaufen über der Maus; hoch = Zeilen."""
    hoch = 3 * weich(f, RUHT, WECKT) + 3.5 * weich(f, ZAPP2 + 6, VOLL)
    if f >= FEGT:
        hoch *= 1 - 0.9 * weich(f, FEGT + 4, ENDE - 6)
    for x in range(0, 30):
        h = round(hoch * max(0, 1 - (abs(x - MX) / 14) ** 2.2))
        if h > 0:
            b.rechteck(x, 14 - h, 1, h, SCHNEE)
    return hoch


def zapp(b, x0, y0, x1, y1, f):
    for k in range(9):
        p = k / 8
        b.setze(x0 + (x1 - x0) * p, y0 + (y1 - y0) * p + (1 if (k + f) % 2 else -1), (255, 240, 120) if k % 2 else (255, 130, 220))


def besen(b, x, y, f, fegt=True, versatz=0):
    """Besen mit Augen, 5 breit und 9 hoch; beim Fegen neigt er sich hin und her."""
    s = math.sin((f + versatz) * 0.45) if fegt else 0
    x, y = round(x), round(y)
    for dy, r in enumerate(BESEN):
        dx = round(s * (len(BESEN) - 1 - dy) * 0.32)
        for q, c in enumerate(r):
            if c != ".":
                b.setze(x - 2 + q + dx, y - 8 + dy, BF[c])
    if fegt:                                            # Schnee fliegt nach links
        for k in range(3):
            u = ((f + versatz) * 1.3 + 5 * k) % 15
            b.setze(x - 3 - u, y - 1 - u * 0.55 + 0.04 * u * u, (255, 255, 255))


def liegt(b, x, y):
    b.rechteck(x, y, 7, 1, BF["h"])
    b.rechteck(x + 7, y - 1, 1, 2, BF["r"])
    b.rechteck(x + 8, y - 1, 3, 2, BF["s"])


def extra(bild, f, leer):
    # die Maus
    z = list(MAUS)
    if f < FEGT:
        ruht = RUHT <= f < WECKT
        if ruht or zu(f, 44, 14):
            z[4] = ".bbbba"
        zappt = any(t - 2 <= f < t + 6 for t in (ZAPP1, ZAPP2, ZAPP3))
        x = MX + (zittern(f) if f > ZAPP3 + 8 and f < HALT else 0)
        mal(bild, x, 13 - (huepft(f, 1, 7) if ZAPP1 + 6 < f < RUHT or WECKT < f < ZAPP3 else 0), z, MF)
        if ruht and f > RUHT + 8:
            zzz(bild, f, MX + 5, 4)
        if WECKT <= f < ZAPP3:
            ausruf(bild, MX + 6, 2)
        if zappt:                                       # Zauberstab und Funkenstrahl
            strich(bild, [(MX + 3, 10), (MX + 6, 8)], (255, 255, 255), 1)
    hoch = berg(bild, f)
    if f > ZAPP3 + 16 and f < FEGT:                     # nur noch der Hut schaut heraus
        mal(bild, MX + (zittern(f) if f < HALT else 0), 14 - round(hoch), MAUS[:4], MF)
        if f > VOLL - 20:
            for dx in (-1, 1):
                bild.setze(MX + dx, 14 - round(hoch) + 1, MF["k"]) if (f // 12) % 3 else None
    # die Besen
    if f < ZAPP1 + 4:
        zz = [r.replace("k", "s") for r in BESEN]
        mal(bild, 30.5, 13, zz, BF)   # noch ein ganz gewöhnlicher Besen
        if ZAPP1 <= f:
            zapp(bild, MX + 7, 7, 28, 7, f)
    elif f < FALLEN:
        n = 1 if f < ZAPP2 + 4 else 2 if f < ZAPP3 + 4 else 4
        for k in range(n):
            ziel = (30, 38, 46, 54)[k]
            geboren = (ZAPP1, ZAPP2, ZAPP3, ZAPP3)[k]
            von = ziel if k == 0 else (30, 30, 30, 38)[k]
            x = von + (ziel - von) * weich(f, geboren + 4, geboren + 12)
            if k == 0 and f > ZAPP1 + 14:
                x += 2 * math.sin(f * 0.12)
            besen(bild, x, 13 - (huepft(f + 4 * k, 1, 6)), f, versatz=5 * k)
        for t, x1 in ((ZAPP2, 28), (ZAPP3, 28)):
            if t <= f < t + 4:
                zapp(bild, MX + 7, 7, x1, 7, f)
        if ZAPP2 + 4 <= f < ZAPP2 + 10 or ZAPP3 + 4 <= f < ZAPP3 + 10:
            for k in range(8):
                bild.setze(28 + (k * 7) % (12 if f < ZAPP3 else 28), 2 + (k * 5) % 11, (255, 250, 190))
    else:
        for k, x in enumerate((26, 33, 40)):
            if k == 0 and f >= FEGT:
                continue
            fall = f - FALLEN - 2 * k
            if fall < 4:
                besen(bild, (30, 38, 46)[k], 13, f, fegt=False)
            elif k < 3 and f < FEGT + 10:
                liegt(bild, (26, 33, 40)[k] - 2, 13 - (k % 2) * 2)
    # der große Zauberer
    if f >= KOMMT:
        x = 74 - 18 * weich(f, KOMMT, HALT - 4)
        zz = list(ZAUBERER)
        if zu(f, 50, 10) or f > FEGT and (f // 11) % 3 == 0:
            zz[5] = ".hhhhhh."
        if HALT - 2 <= f < HALT + 12:
            zz[7], zz[8], zz[9] = ".wwwwwwh", "vvwwwwvv", "vyvwwvv."
        if f < HALT - 4 and (f // 5) % 2:
            zz[-1] = "..vvvvv."
        mal(bild, x, 13, zz, ZF, links=True)
        if HALT <= f < FALLEN + 2:                      # einmal geschnippt
            zapp(bild, 50, 5, 34, 6, f)
        if f < HALT and (f // 4) % 2:
            ausruf(bild, 49, 1)
    # jetzt fegt sie selbst
    if f >= FEGT:
        p = weich(f, FEGT, FEGT + 8)
        s = math.sin(f * 0.4)
        x = MX + 6 * p + 2 * math.sin(f * 0.13)
        mal(bild, x, 13, z, MF, links=True)
        bx = round(x) - 5 + round(s)
        strich(bild, [(round(x) - 2, 8), (bx, 12)], BF["h"], 1)
        bild.rechteck(bx - 2, 12, 4, 2, BF["s"])
        bild.rechteck(bx - 2, 12, 4, 1, BF["r"])
        for k in range(3):
            u = (f * 1.1 + 5 * k) % 14
            bild.setze(bx - 3 - u, 12 - u * 0.5 + 0.045 * u * u, (255, 255, 255))
        if f > FEGT + 6:                                # ein Schweißtropfen
            bild.setze(round(x) + 4, 8 + (f // 4) % 4, (150, 220, 255))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

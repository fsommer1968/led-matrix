"""Dem kleinen Nilpferd wackelt ein Zahn, die Maus zieht mit einer Schnur daran, zweimal vergeblich. Da knallt um Mitternacht die erste Rakete, vor Schreck fliegt der Zahn heraus, saust in den Himmel und bleibt dort als Stern hängen, und das Nilpferd lacht mit seiner Lücke."""
import math

from szene import szene
from _buehne import draussen, huepft, weich
from _figurinen import stern
from _form import strich
from _gestalten import maus
from _raffen import gerafft
from _stell import zu
from _strahlen import strahlen

NAME = "wackelzahn"
TITEL = "Der Wackelzahn"
MODELL = "Opus 5.6"

NACHT = (18, 24, 92)
HAUT, HAUT_D, ROSA, MAUL, ZUNGE = (150, 130, 215), (104, 86, 170), (255, 160, 190), (110, 24, 50), (240, 100, 120)
ZAHN, SCHNUR = (255, 252, 230), (255, 235, 150)
# Kopf mit offenem Maul, schaut nach rechts; der Zahn steht vorn auf dem Unterkiefer
KOPF = [
    "...pp....................",
    "..phhp...hhhhh...........",
    "..hhhhhhhhhhhhhh.........",
    ".hhhhhhwwhhhhhhhhhhhhh...",
    "hhhhhhhwkhhhhhhhhhhdhhh..",
    "hhhhhhhhhhhhhhhhhhhhhhhh.",
    "hhhhhhhhhhhhhhhhhhhhhhhh.",
    "hhhhhrrhhhhhhhhhhhhhhhhh.",
    "hhhhhhhhmmmmmmmmmmmmmmm..",
    "hhhhhhhhmmmmmmmmmmmmmm...",
    "hhhhhhhhmzzzzzmmmmmmmm...",
    "hhhhhhhhhhhhhhhhhhhhhhh..",
    "hhhhhhhhhhhhhhhhhhhhhhh..",
    ".hhhhhhhhhhhhhhhhhhhhh...",
]
ZX = 19                                                 # Spalte des Zahns
KOMMT, ZIEHT1, ZIEHT2, STARTET, KNALL, STERN_T, LACHT, ENDE = 22, 40, 82, 124, 138, 166, 172, 254
SX, SY = 40, 4                                          # hier wird der Zahn zum Stern


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)


def nilpferd(bild, f):
    z = [list(r) for r in KOPF]
    lacht = f >= LACHT
    dy = 0
    if KNALL <= f < KNALL + 8:
        dy = -1
    if lacht and (f // 8) % 2:
        dy = -1
    if zu(f, 52, 10) or lacht and (f // 16) % 3 == 1 or any(t + 12 <= f < t + 28 for t in (ZIEHT1, ZIEHT2)):
        z[3][7] = z[3][8] = "h"                         # kneift die Augen zu
        z[4][7] = z[4][8] = "k"
    elif KNALL <= f < KNALL + 26:                       # reißt die Augen auf
        z[2][7] = z[2][8] = "w"
        z[3][6] = z[4][6] = "w"
        z[3][8] = "k"
    farben = {"h": HAUT, "p": ROSA, "w": (255, 255, 255), "k": (24, 16, 50), "d": HAUT_D, "r": (225, 130, 190), "m": MAUL, "z": ZUNGE}
    bild.figur(0, dy, ["".join(r) for r in z], farben)
    bild.rechteck(14, 9 + dy, 2, 2, ZAHN)               # die beiden Nachbarzähne, dazwischen bleibt die Lücke
    bild.rechteck(21, 9 + dy, 1, 2, ZAHN)
    bild.rechteck(0, 13, 1, 1, HAUT)
    return dy


def extra(bild, f, leer):
    for t, x, y, r, c in ((STARTET + 12, 55, 6, 5, ((255, 215, 70), (255, 80, 120))), (LACHT + 14, 56, 5, 4, ((120, 235, 255), (255, 215, 70))), (LACHT + 34, 29, 4, 3, ((255, 130, 220), (255, 240, 200))), (LACHT + 48, 55, 5, 4, ((140, 240, 140), (255, 240, 200)))):
        strahlen(bild, f, t, x, y, c, r, NACHT, 28)
    if STARTET <= f < STARTET + 12:                     # die erste Rakete steigt
        h = round(13 - 7 * (f - STARTET) / 12)
        for k, c in enumerate(((255, 255, 255), (255, 200, 60), (190, 100, 20))):
            if h + k < 14:
                bild.setze(55, h + k, c)
    dy = nilpferd(bild, f)
    # der Zahn: wackelt, wird gezogen, fliegt hinaus
    zieht = [t for t in (ZIEHT1, ZIEHT2) if t + 8 <= f < t + 28]
    lehne = 0
    if zieht:
        lehne = 3 * weich(f, zieht[0] + 8, zieht[0] + 14)
    if f < KNALL:
        kipp = round(math.sin(f * 0.35)) if f % 40 < 16 and not zieht else 1 if zieht and (f // 3) % 2 else 0
        bild.rechteck(ZX - 1 + (1 if zieht else 0), 10 + dy, 2, 1, ZAHN)
        bild.rechteck(ZX - 1 + kipp + (1 if zieht else 0), 8 + dy, 2, 2, ZAHN)
    elif f < STERN_T:                                   # in hohem Bogen zum Himmel
        p = (f - KNALL) / (STERN_T - KNALL)
        zx = ZX + (SX - ZX) * p
        zy = 8 + (SY - 8) * p - 4 * 3.4 * p * (1 - p)
        bild.rechteck(round(zx) - 1, max(0, round(zy) - 1), 3, 3, ZAHN)
        for k in (1, 2, 3):
            q = max(0, p - 0.06 * k)
            bild.setze(ZX + (SX - ZX) * q, 8 + (SY - 8) * q - 4 * 3.4 * q * (1 - q), (255, 225, 120))
    else:
        stern(bild, SX, SY, ZAHN if f < STERN_T + 6 else (255, 225, 80), (255, 255, 240))
        if (f // 7) % 2:
            for a, b in ((-4, 0), (4, 0), (0, -4), (0, 4)):
                bild.setze(SX + a, SY + b, (255, 250, 200))
    # die Maus mit der Schnur
    mx = 72 - 34 * weich(f, 4, KOMMT)
    y, liegt = 13, False
    if f >= ZIEHT1:
        mx = 38 + lehne
    for t in (ZIEHT1, ZIEHT2):                          # sie rutscht ab und plumpst auf den Po
        if t + 28 <= f < t + 36:
            mx = 41 + 4 * math.sin(math.pi * (f - t - 28) / 16)
            y = 13 - 2 * math.sin(math.pi * (f - t - 28) / 8)
        elif t + 36 <= f < t + 42:
            mx = 45 - 7 * (f - t - 36) / 6
    if KNALL <= f:
        mx = 40 + 7 * weich(f, KNALL, KNALL + 10)
        y = 13 - (3 * abs(math.sin((f - KNALL) * math.pi / 10)) if f < KNALL + 10 else 0)
    if f >= LACHT:
        y = 13 - huepft(f, 2, 8)
    geht = f < KOMMT and (f // 4) % 2
    maus(bild, mx, round(y) - (1 if geht else 0), f, links=True, schal=(255, 210, 70))
    if KOMMT - 4 <= f < KNALL:                          # die Schnur: locker durchhängend oder straff
        n = round(mx) - 4
        fest = any(t <= f < t + 28 for t in (ZIEHT1, ZIEHT2)) or f >= STARTET - 6
        if f >= ZIEHT1 - 8 and not any(t + 28 <= f < t + 40 for t in (ZIEHT1, ZIEHT2)):
            m = (ZX + 2 + n) / 2
            strich(bild, [(ZX + 1, 9), (m, 9.5 if fest else 11.5), (n, 11)], SCHNUR)
    for t in (ZIEHT1, ZIEHT2):                          # Anstrengung und Sternchen beim Plumps
        if t + 12 <= f < t + 28:
            u = f % 8
            bild.setze(mx + 4, 8 + u // 3, (150, 220, 255))
            bild.setze(mx - 2, 6 + u // 3, (150, 220, 255))
        if t + 30 <= f < t + 40:
            for k in range(3):
                bild.setze(mx - 3 + 3 * k, 6 - (f // 3 + k) % 2, (255, 225, 80))
    if KNALL <= f < KNALL + 14:
        bild.rechteck(26, 0, 1, 3, (255, 215, 0))
        bild.setze(26, 4, (255, 215, 0))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 236)

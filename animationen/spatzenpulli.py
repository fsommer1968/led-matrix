"""Der Bär friert so sehr, dass er zittert, da setzt sich ihm ein buntes Vögelchen auf den Bauch, dann noch eins und noch eins, bis er einen ganzen Pullover aus Vögeln anhat. Warm ist das, aber es kitzelt, er muss lachen, alle flattern auf und kuscheln sich gleich wieder an ihn."""
import math

from szene import szene
from _beiwerk import herz
from _buehne import draussen, weich
from _form import mal
from _gestalten import BAER, BF
from _raffen import gerafft
from _stell import mischen, zu

NAME = "spatzenpulli"
TITEL = "Der Pullover aus Vögeln"
MODELL = "Opus 5.6"

HIMMEL = (22, 34, 104)
BX = 32
FARBEN = ((255, 80, 90), (255, 215, 60), (70, 200, 255), (110, 230, 110), (255, 130, 220), (255, 150, 50), (170, 130, 255), (80, 240, 200))
SITZT = [".bb.", "bkbo", ".bb."]
FLUG = (["b..b..", ".bbbk.", "..bbbo"], [".bbk..", "bbbbo.", "b..b.."])
# Plätze auf dem Bauch, zwei Reihen zu dreien
PLATZ = ((-4, 10), (0, 10), (4, 10), (-4, 13), (0, 13), (4, 13))
HER = ((-6, 3), (70, 10), (70, 4), (-6, 7), (-6, 13), (70, 6))
ERSTER, TAKT = 40, 13
WARM, KITZELT, AUF, KREIST, WIEDER, SITZEN, ENDE = 122, 134, 162, 170, 190, 210, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def vogel(b, x, y, f, k, links=False, fliegt=False):
    """Vögelchen, 4 breit und 3 hoch; unterste Zeile y."""
    fb = {"b": FARBEN[k], "k": (24, 14, 40), "o": (255, 240, 180)}
    if fliegt:
        mal(b, x, y, FLUG[(f // 3 + k) % 2], fb, links)
    else:
        z = list(SITZT)
        if zu(f, 44, 5 + 6 * k):
            z[1] = "bbbo"
        mal(b, x, y, z, fb, links)


def extra(bild, f, leer):
    lacht = KITZELT + 8 <= f < WIEDER
    warm = weich(f, ERSTER + 20, WARM)
    friert = f < ERSTER + 3 * TAKT
    ruck = (f // 2) % 2 if friert and f > 8 else (0, 1, 0, -1)[(f // 2) % 4] if lacht and f < AUF + 14 else 0
    # der Bär: erst bläulich vor Kälte, dann warm
    z = BAER[:8] + BAER[7:]                             # der Bauch ist eine Zeile länger
    if zu(f, 50) and not lacht or f >= SITZEN + 4:
        z[3] = z[3].replace("k", "o")
    if lacht:
        z[3] = z[3].replace("k", "o")
        z[6] = "..bbbkkkbbb.."
    elif friert:
        z[6] = "..bbbkokbbb.." if (f // 2) % 2 else "..bbbokobbb.."      # Zähneklappern
    p = round(warm * 3) / 3
    fb = {"b": mischen((120, 130, 190), BF["b"], p), "o": mischen((180, 200, 240), BF["o"], p), "n": mischen((210, 220, 250), BF["n"], p), "k": BF["k"]}
    mal(bild, BX + 0.5 + ruck, 13, z, fb)
    if friert and f > 10:                               # Zitterstriche
        for s in (-1, 1):
            for k in range(2):
                bild.setze(BX + s * (9 + (f // 2) % 2 + 2 * k), 4 + 3 * k, (190, 220, 255))
                bild.setze(BX + s * (9 + (f // 2) % 2 + 2 * k), 5 + 3 * k, (190, 220, 255))
    # die Vögel kommen einer nach dem anderen
    for k, ((dx, y), (hx, hy)) in enumerate(zip(PLATZ, HER)):
        t = ERSTER + TAKT * k
        if f < t:
            continue
        zx, zy, links = BX + dx, y, dx > 0
        if f < t + 20:
            q = weich(f, t, t + 20)
            vogel(bild, hx + (zx - hx) * q, hy + (zy - hy) * q - (2 * math.sin(math.pi * q) if dx else 0), f, k, links=hx > zx, fliegt=True)
        elif f < AUF:
            hoch = 1 if KITZELT <= f and k != 1 and (f // 3 + k) % 3 == 0 else 0
            vogel(bild, zx + ruck, zy - hoch, f, k, links)
        else:                                           # alle flattern auf und kommen wieder
            w = f * 0.13 + k * math.pi / 3
            kx, ky = BX + (-20 if k % 3 == 0 or k == 4 else 20) + 8 * math.cos(w), 6 + 3.4 * math.sin(w)
            q = weich(f, AUF, KREIST) * (1 - weich(f, WIEDER + 2 * k, SITZEN))
            x, y1 = zx + (kx - zx) * q, zy + (ky - zy) * q
            vogel(bild, x, y1, f, k, links=math.sin(w) > 0 if q > 0.5 else links, fliegt=q > 0.08)
    if f >= SITZEN + 6:
        herz(bild, 44, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)

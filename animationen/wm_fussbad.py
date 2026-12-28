"""Nach dem langen Heiligabend zieht der Weihnachtsmann im Sessel die Stiefel aus und taucht seine kalten Füße in den Zuber mit dampfend warmem Wasser. Sofort bekommt er rote Backen und nickt selig ein, und die Maus springt mit ihrem Schwimmring vom Stiefel und badet einfach mit."""
import math

from szene import szene
from _form import mal
from _gestalten import huepft, maus
from _kramkiste import schlafz5
from _krimskrams import wegpunkt
from _neubau import HAUT, WEISS
from _raffen import gerafft
from _rappelkiste import stube
from _setzkasten import herzchen
from _stell import zu

NAME = "wm_fussbad"
TITEL = "Das warme Fußbad"
MODELL = "Opus 5.6"

WAND, SESSEL, SESSEL_D = (60, 72, 160), (60, 180, 130), (36, 130, 100)
ROT, ROT_D, STIEFEL, STIEFEL_H = (236, 40, 60), (180, 24, 50), (120, 84, 170), (160, 120, 210)
HOLZ, HOLZ_D, REIF, WASSER, WASSER_H = (226, 150, 90), (180, 106, 66), (255, 210, 90), (90, 190, 255), (206, 240, 255)
KOPF = ["..rrrrr...", ".rrrrrrrr.", "wwwwwwwww.", ".hhkhhkh..", ".hhhhnhh..", ".wwwwwwww.", ".wwwmmwww.", "..wwwwww.."]
KF = {"r": ROT, "w": WEISS, "h": HAUT, "k": (30, 16, 40), "n": (244, 130, 110), "m": (190, 40, 70)}
ZIEHT1, ZIEHT2, WACKELT, TAUCHT, SELIG, SCHLAEFT, MAUS_, SPRINGT, PLUMPS, ENDE = 22, 36, 50, 74, 86, 112, 120, 150, 162, 212
TX, WX = 31, 32                                          # Mitte vom Zuber


def stiefel(b, x, y):
    """Stiefel mit weißem Pelzrand, 5 breit und 6 hoch, die Spitze nach rechts."""
    x, y = round(x), round(y)
    b.rechteck(x - 2, y - 5, 3, 1, WEISS)
    b.rechteck(x - 2, y - 4, 3, 3, STIEFEL)
    b.rechteck(x - 2, y - 1, 5, 2, STIEFEL)
    b.rechteck(x - 2, y, 5, 1, (70, 44, 110))
    b.setze(x - 1, y - 3, STIEFEL_H)


def zuber(b, f):
    b.rechteck(TX - 8, 9, 17, 5, HOLZ)
    for x in (TX - 4, TX + 4):
        b.rechteck(x, 9, 1, 5, HOLZ_D)
    b.rechteck(TX - 8, 12, 17, 1, REIF)
    b.rechteck(TX - 9, 9, 1, 2, HOLZ_D)                 # Griffe
    b.rechteck(TX + 9, 9, 1, 2, HOLZ_D)


def dampf(b, f, xs):
    for k, x in enumerate(xs):                          # weiche Dampfschlangen
        for r in range(6):
            y = 7 - r - (f // 6 + 3 * k) % 3
            if y >= 0 and r != 3:
                b.setze(x + round(math.sin(r * 1.1 + f * 0.16 + k)), y, (214, 232, 255) if r < 3 else (150, 172, 226))


def extra(bild, f, leer):
    stube(bild, leer, WAND)
    # Sessel und Weihnachtsmann
    bild.rechteck(1, 2, 4, 12, SESSEL_D)
    bild.rechteck(2, 1, 3, 1, SESSEL_D)
    bild.rechteck(4, 10, 15, 4, SESSEL)
    bild.rechteck(4, 13, 15, 1, SESSEL_D)
    nickt = 1 if f >= SCHLAEFT + 6 else 0
    z = list(KOPF)
    if f >= SCHLAEFT or zu(f, 50, 12):
        z[3] = ".hhhhhhh.."
        z[4] = ".hddhnddh."[:10]
    elif SELIG <= f:
        z[3] = ".hhdhhdh.." if (f // 9) % 2 else z[3]
    if f >= SELIG:                                      # rote Backen
        z[5] = ".bwwwwwbw."
    bild.rechteck(5, 8, 10, 4, ROT)
    bild.rechteck(9, 8, 1, 4, WEISS)
    bild.rechteck(5, 11, 10, 1, (255, 206, 60))
    mal(bild, 10, 7 + nickt, z, {**KF, "d": (150, 80, 80), "b": (255, 130, 130)})
    bild.rechteck(1 + 0, 1 + nickt, 3, 2, ROT)          # der Zipfel hängt nach hinten
    bild.rechteck(0, 3 + nickt, 3, 2, WEISS)
    bild.rechteck(10, 11, 13, 2, ROT)                   # Schoß und Knie
    # Beine
    zuber_vorn = f >= TAUCHT
    if not zuber_vorn:
        hoch = round(math.sin(f * 0.8)) if WACKELT <= f < TAUCHT - 4 else 0
        for k, (t, y) in enumerate(((ZIEHT1, 7), (ZIEHT2, 10))):
            bild.rechteck(20, y - 1 + k, 4, 2, ROT)
            bild.rechteck(24, y - 1 + k, 1, 2, WEISS)
            if f < t:
                bild.rechteck(25, y - 1 + k, 4, 2, STIEFEL)
                bild.rechteck(28, y - 3 + k, 2, 4, STIEFEL)
            else:
                v = hoch if k else -hoch
                bild.rechteck(25, y - 1 + k, 4, 2, HAUT)
                bild.rechteck(28, y - 3 + k + v, 2, 4, HAUT)
                bild.setze(29, y - 4 + k + v, HAUT)     # der große Zeh
                bild.setze(29, y - 2 + k + v, (226, 160, 130))
    zuber(bild, f)
    bild.rechteck(TX - 7, 8, 15, 1, WASSER)
    bild.rechteck(TX - 6 + (f // 6) % 9, 8, 3, 1, WASSER_H)
    if zuber_vorn:                                      # die Beine hängen warm im Wasser
        for k, x in enumerate((25, 29)):
            bild.rechteck(20, 6, x - 17, 2, ROT)
            bild.rechteck(x, 6, 3, 2, WEISS)
            bild.rechteck(x, 7, 3, 1, HAUT)
            bild.rechteck(x, 8, 3, 1, (255, 170, 150))
        bild.rechteck(18, 7, 5, 4, ROT)
        bild.rechteck(18, 8, 5, 1, ROT_D)               # so sieht man zwei Beine
        if SELIG + 4 <= f < SCHLAEFT and (f // 6) % 2:  # die Zehen planschen vergnügt
            bild.rechteck(32, 5, 2, 3, HAUT)
            bild.rechteck(30, 7, 3, 1, HAUT)
        if f < TAUCHT + 10:
            for k in range(6):
                u = f - TAUCHT
                bild.setze(TX - 5 + 2 * k, 7 - round(4 * math.sin(math.pi * u / 10)) + k % 2, WASSER_H)
    dampf(bild, f, (35, 39))
    # Stiefel fliegen hinüber und stehen dann da
    for k, t in enumerate((ZIEHT1, ZIEHT2)):
        ziel = 49 + 7 * k
        if f >= t:
            p = min(1, (f - t) / 12)
            stiefel(bild, 30 + (ziel - 30) * p, 7 + 6 * p - 5 * math.sin(math.pi * p))
    if SELIG <= f < SCHLAEFT:
        herzchen(bild, 18, 0 + (f // 10) % 2)
    if f >= SCHLAEFT + 8:
        schlafz5(bild, f, 17, 2)
    # die Maus klettert auf den Stiefel und springt mit dem Schwimmring hinein
    if f >= MAUS_:
        if f < SPRINGT:
            x = wegpunkt(f, ((MAUS_, 68), (MAUS_ + 16, 60), (MAUS_ + 20, 56), (SPRINGT - 6, 49)))
            y = wegpunkt(f, ((MAUS_ + 14, 13), (MAUS_ + 20, 7)))
            hop = (f // 3) % 2
        elif f < PLUMPS:
            p = (f - SPRINGT) / (PLUMPS - SPRINGT)
            x, y, hop = 49 - 12 * p, 7 + p - 3 * math.sin(math.pi * p), 0
        else:
            x, y, hop = 37, 8 - (f // 8) % 2, 0
        maus(bild, x, y - hop, f, links=True, zu_=f > PLUMPS + 20 and (f // 9) % 2)
        rx, ry = round(x), round(y - hop)
        for q in range(-3, 4):                          # rot-weißer Schwimmring
            bild.setze(rx + q - 0, ry, (255, 90, 100) if (q // 2) % 2 else WEISS)
        if PLUMPS <= f < PLUMPS + 10:
            for k in range(6):
                u = f - PLUMPS
                bild.setze(33 + 2 * k, 7 - round(4 * math.sin(math.pi * u / 10)) + k % 2, WASSER_H)
        if f >= PLUMPS + 12:
            herzchen(bild, 45, 0 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 190)

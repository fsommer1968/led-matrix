"""Im Silvesterzirkus schwingt die Maus am Trapez, und gegenüber sitzt der Kater auf seiner Schaukel und sperrt das Maul weit auf, sie lässt los, überschlägt sich in der Luft und fliegt genau darauf zu. Da macht er das Maul zu und fängt sie mit den Pfoten auf, und um Mitternacht schaukeln beide zusammen durch das Feuerwerk."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import weich
from _form import mal, strich
from _gestalten import MAUS, MF
from _raffen import gerafft
from _strahlen import strahlen
from _werkbank import gedreht

NAME = "trapezmaus"
TITEL = "Salto ins Katermaul"
MODELL = "Opus 5.6"

ZELT, ROT, HELL, SAND, SAND_D = (54, 26, 104), (240, 70, 90), (255, 240, 220), (240, 190, 110), (180, 120, 80)
KOPF = ["o.....o", "oo...oo", "ooooooo", "ogkogko", "oownwoo", "wwwwwww", ".ooooo."]
AUF = ["o.....o", "oo...oo", "ogkogko", "oownwoo", "wmmmmmw", "wmmmmmw", "wmzzzmw", ".wwwww."]
LEIB = [".ooooo.", "ooowooo", ".oo.oo."]
KF = {"o": (255, 140, 40), "w": (255, 245, 230), "n": (255, 90, 130), "g": (120, 255, 120), "k": (20, 12, 36), "m": (170, 16, 56), "z": (255, 110, 140)}
MX, KX = 14, 48                                         # hier hängen die beiden Trapeze
SPRUNG, FANG, MITTER, ENDE = 82, 120, 138, 254
TAKT = 41


def schwung(f):
    """-1 bis 1; im Augenblick des Absprungs ist die Maus ganz rechts und der Kater ganz links."""
    return math.cos(2 * math.pi * (f - SPRUNG) / TAKT)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, ZELT)
        for k in range(4):                              # der Rand vom Zeltdach
            b.rechteck(16 * k, 0, 8, 1, ROT)
            b.rechteck(16 * k + 8, 0, 8, 1, HELL)
        b.rechteck(0, 14, 64, 1, SAND)
        b.rechteck(0, 15, 64, 1, SAND_D)
    for n in range(8):
        strahlen(bild, f, MITTER + 13 * n, (9, 25, 60, 15, 6, 28, 12, 22)[n], (6, 5, 6, 9, 5, 7, 5, 8)[n],
                 ((255, 250, 210), ((255, 90, 120), (110, 190, 255), (255, 205, 60), (225, 120, 255), (120, 240, 140))[n % 5]), 4, ZELT, 30)


def schaukel(b, px, dx, y, halb):
    """Zwei Seile von oben zur Stange."""
    for s in (-halb, halb):
        strich(b, [(px + s, 1), (px + s + dx, y)], (190, 190, 225))
    b.rechteck(round(px + dx) - halb - 1, round(y), 2 * halb + 3, 1, (255, 225, 120))


def extra(bild, f, leer):
    md = 6 * schwung(f) * (1 if f < SPRUNG else math.exp(-(f - SPRUNG) / 45))
    kd = -4 * schwung(f)
    kx = KX + kd
    schaukel(bild, MX, md, 5, 3)
    # der Kater sitzt auf seiner Schaukel
    schaukel(bild, KX, kd, 12, 7)
    da = f >= FANG
    kk = kx + (2.5 * weich(f, FANG, FANG + 10) if da else 0)
    mal(bild, kk + 0.5, 11, LEIB, KF)
    w = (f // 8) % 2
    for k in range(3):                                  # der Schwanz hängt herunter
        bild.setze(kk + 4 + (w if k == 2 else 0), 11 + k, KF["o"])
    offen = 14 < f < FANG - 4
    if offen:
        mal(bild, kk + 0.5, 8, AUF, KF)
    else:
        z = list(KOPF)
        if f % 50 in (10, 11, 12) or da and (f // 9) % 2:
            z[3] = "ooooooo"
        elif f < SPRUNG:
            z[3] = "okgokgo"
        mal(bild, kk + 0.5, 8, z, KF)
    # die Pfoten strecken sich der Maus entgegen
    if f < FANG:
        lang = 1 + round(3 * weich(f, SPRUNG, FANG - 6))
        for q in range(lang):
            bild.setze(kk - 4 - q, 10, KF["o"])
        bild.rechteck(round(kk) - 4 - lang, 9, 1, 2, KF["w"])
    # die Maus
    if f < SPRUNG:                                      # sie hängt an der Stange
        z = list(MAUS)
        if f % 44 in (8, 9, 10):
            z[2] = z[2].replace("k", "b")
        x = MX + md
        bild.rechteck(round(x) - 2, 6, 1, 2, MF["b"])
        bild.rechteck(round(x) + 1, 6, 1, 2, MF["b"])
        mal(bild, x, 11, z, MF)
    elif f < FANG:                                      # doppelter Salto
        p = (f - SPRUNG) / (FANG - SPRUNG)
        x0, x1 = MX + 6, KX - 4 * schwung(FANG) - 8
        x, y = x0 + (x1 - x0) * p, 9 - 9 * 4 * p * (1 - p) * 0.62 + 0.5 * p
        gedreht(bild, x, max(3, y), MAUS, MF, 4 * math.pi * p)
        for k in range(1, 4):                           # der Bogen hinter ihr
            q = p - 0.09 * k
            if q > 0:
                bild.setze(x0 + (x1 - x0) * q - 3, max(3, 9 - 9 * 4 * q * (1 - q) * 0.62 + 0.5 * q), (190, 180, 250))
        ausruf(bild, 26, 9)
    else:                                               # gefangen! Sie sitzt neben ihm
        z = list(MAUS)
        if (f // 9) % 2:
            z[2] = z[2].replace("k", "b")
        mal(bild, kk - 6.5, 11, z, MF)
        bild.rechteck(round(kk) - 5, 10, 2, 1, KF["o"])  # sein Arm liegt um sie
        bild.setze(round(kk) - 6, 9, KF["w"])
        if f > FANG + 8:
            herz(bild, round(kk) - 7, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)

"""Die Maus nippt am roten Glas und wird mit jedem Schluck größer, der Kater nippt am blauen und wird mit jedem Schluck kleiner, bis er ihr auf der Pfote sitzt. Um Mitternacht macht es plopp, beide sind wieder wie vorher, nur das Hütchen ist riesig geblieben."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import huepft, scheibe, weich
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _requisiten import katerkopf
from _stell import stell, zimmer, zu
from _strahlen import strahlen

NAME = "zauberbowle"
TITEL = "Groß und klein getauscht"
MODELL = "Opus 5.6"

WAND = (24, 62, 104)
MAUS1 = [".aa..aa.", ".abbbba.", ".bkbbkb.", ".bbaabb.", "..ssss..", ".bbbbbb.", "..b..b.."]
MAUS2 = [".aa...aa..", "aaaa.aaaa.", ".bbbbbbb..", ".bkbbbkb..", ".bbbabbb..", ".sssssss..", ".bbbbbbb..", ".bbwwwbb..", "..bb.bb..."]
MAUS3 = [".bbbb.....bbbb.", "bbaabb...bbaabb", "baaaabbbbbaaaab", "bbaabbbbbbbaabb", ".bbbkkbbbkkbbb.", "..bbkwbbbkwbb..", "..bbbbbabbbbb..", "..sssssssssss..", ".bbbbbbbbbbbbb.", ".bbbwwwwwwwbbb.", "..bbb.....bbb.."]
MF = {"a": (255, 130, 165), "b": (200, 203, 226), "k": (10, 10, 20), "s": (255, 80, 110), "w": (255, 255, 255)}
LEIB = ["oooooo..", "oooooooo", "oooooooo", "oooooooo", ".oo..oo."]
KATER2 = ["o.o....o", "okoo...o", "ooooooo.", "ooooooo.", ".oo..oo."]
KATER3 = ["o.o..", "oko.o", "oooo.", ".o.o."]
KF = {"o": (255, 140, 40), "k": (20, 12, 36), "w": (255, 245, 230)}
HUT, HUT_P, HUT_B = (240, 60, 150), (110, 220, 255), (255, 230, 90)
MX, KX = 11, 51                                         # Maus und Kater
GLAS_M, GLAS_K = 24, 37                                 # rotes und blaues Glas
SCHLUCK = (30, 58, 86)
SPRINGT, PFOTE, PLOPP, WIEDER, ENDE = 112, 128, 166, 178, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    for t, x, y, c in ((PLOPP - 2, 34, 5, 0), (PLOPP + 22, 31, 5, 1), (PLOPP + 46, 35, 5, 2)):
        strahlen(bild, f, t, x, y, (((255, 230, 90), (255, 80, 110)), ((160, 240, 255), (90, 160, 255)), ((210, 255, 140), (90, 230, 130)))[c], 5, WAND, 26)


def glas(bild, x, voll, farbe, hell):
    """Kelch mit Zaubertrank, voll von 3 bis 0."""
    bild.rechteck(x - 2, 7, 5, 4, (120, 160, 200))
    if voll:
        bild.rechteck(x - 2, 11 - voll, 5, voll, farbe)
        bild.rechteck(x - 2, 11 - voll, 5, 1, hell)
    bild.rechteck(x, 11, 1, 2, (190, 215, 240))
    bild.rechteck(x - 2, 13, 5, 1, (190, 215, 240))


def huetchen(bild, x, unten, hoch, halb):
    """Spitzes Partyhütchen: unterste Zeile, Höhe und halbe Breite unten."""
    for k in range(hoch):
        h = halb * (hoch - 1 - k) / max(1, hoch - 1)
        for dx in range(-round(h), round(h) + 1):
            punkt = hoch > 5 and (k % 4 == 1 and (dx + 12 + 2 * (k // 4 % 2)) % 4 == 0)
            bild.setze(round(x) + dx, round(unten) - k, HUT_P if punkt or k == 0 and hoch > 3 else HUT)
    bild.setze(round(x), round(unten) - hoch, HUT_B)


def die_maus(bild, x, y, f, n, froh=False):
    """Vier Größen; liefert die Zeile, auf der das Hütchen sitzt."""
    if n == 0:
        maus(bild, x, y, f, zu_=froh and (f // 9) % 2 == 1)
        return y - 5, x - 1
    z = list((MAUS1, MAUS2, MAUS3)[n - 1])
    if zu(f, 44, 10) or froh and (f // 10) % 2:
        for k in range(2, 6):
            z[k] = z[k].replace("kk", "bb").replace("k", "b") if n < 3 or k == 4 else z[k].replace("kw", "kk")
    mal(bild, x + (0.5 if n > 1 else 0), y, z, MF)
    return (y - 6, y - 7, y - 8)[n - 1], x + (-0.5 if n == 2 else 0)


def der_kater(bild, x, y, f, n, froh=False):
    if n == 0:                                          # so groß ist er sonst
        x, y = round(x), round(y)
        mal(bild, x + 3, y, LEIB, KF)
        for k in range(4):
            bild.setze(x + 8 + (1 if k > 1 and (f // 6) % 2 else 0), y - 2 - k, KF["o"])
        katerkopf(bild, x - 1.5, y - 3, -1, zu_=zu(f, 50, 32) or froh and (f // 9) % 2)
    elif n == 1:
        stell(bild, "kater", x, y, "steht", 0, links=True, farben={"a": (255, 140, 40), "b": (20, 12, 36)})
    else:
        mal(bild, x, y, KATER2 if n == 2 else KATER3, KF)


def extra(bild, f, leer):
    n = sum(f >= t + 8 for t in SCHLUCK) if f < PLOPP + 2 else 0
    letzte = max([t + 8 for t in SCHLUCK if f >= t + 8], default=-99)
    m = n - 1 if 0 <= f - letzte < 6 and (f // 2) % 2 and f < PLOPP else n      # flackert beim Verwandeln
    trinkt = next((f - t for t in SCHLUCK if 0 <= f - t < 8), None)
    froh = f >= WIEDER + 16
    if f < SPRINGT - 8:
        glas(bild, GLAS_M, 3 - n, (235, 40, 80), (255, 150, 170))
        glas(bild, GLAS_K, 3 - n, (50, 110, 255), (150, 210, 255))
    # die Maus geht zum Glas, nippt und kommt wieder zurück
    vor = 0
    if trinkt is not None or any(-6 <= f - t < 0 for t in SCHLUCK):
        t = next(t for t in SCHLUCK if -6 <= f - t < 8)
        vor = weich(f, t - 6, t - 1)
    ziel = (GLAS_M - 6, GLAS_M - 7, GLAS_M - 8, 11)[n]
    x = -8 + (MX + 8) * weich(f, 0, 16) + (ziel - MX) * vor
    y = 13 - (huepft(f, 1, 8) if froh else 0)
    oben, hx = die_maus(bild, x, y, f, m, froh)
    if f < PLOPP + 2:
        huetchen(bild, hx, oben + 1, (2, 2, 3, 4)[m], (1, 1, 2, 3)[m])
    if SPRINGT - 8 <= f < PLOPP + 2:                    # sie streckt die Pfote aus
        p = weich(f, SPRINGT - 8, SPRINGT)
        lang = round(9 * p)
        bild.rechteck(17, 11, lang, 2, MF["b"])
        bild.rechteck(17 + lang - 2, 10, 4, 2, MF["a"])
    # der Kater
    vor_k = vor * (KX - (GLAS_K + 6, GLAS_K + 7, GLAS_K + 5, KX)[n]) if n < 3 else 0
    if f < SPRINGT:
        kx, ky = 76 - (76 - KX) * weich(f, 2, 18) - vor_k, 13
    elif f < PFOTE:                                     # der Winzling hüpft ihr auf die Pfote
        p = (f - SPRINGT) / (PFOTE - SPRINGT)
        kx, ky = KX - (KX - 26) * p, 13 - 4 * p - 7 * math.sin(math.pi * p)
    elif f < PLOPP + 2:
        kx, ky = 26, 9
    else:
        p = weich(f, PLOPP + 2, PLOPP + 16)
        kx, ky = 26 + (KX - 26) * p, 13 - round(3 * math.sin(math.pi * p))
    der_kater(bild, kx, ky, f, m, froh)
    if SCHLUCK[2] + 12 <= f < SPRINGT:
        ausruf(bild, KX, 3)
    if f >= PLOPP + 2:                                  # der Hut fällt über die Maus wie ein Zelt
        fall = weich(f, PLOPP + 2, PLOPP + 12)
        hy = round(4 + 6 * fall) - (huepft(f, 1, 8) if froh else 0)
        huetchen(bild, MX, hy, 10, 6)
        if fall == 1:                                   # nur die Augen schauen hervor
            bild.rechteck(MX - 3, hy + 1, 6, 13 - hy, MF["b"])
            if not zu(f, 40, 5):
                for s in (-2, 1):
                    bild.setze(MX + s, hy + 1, (10, 10, 20))
            bild.setze(MX - 1, hy + 2, MF["a"])
    if PLOPP <= f < PLOPP + 9:                          # plopp
        for cx in (MX, 27):
            for q in range(6):
                w = q * math.pi / 3
                r = 2 + (f - PLOPP) * 0.8
                scheibe(bild, cx + r * math.cos(w), 8 + 0.7 * r * math.sin(w), 1.6, (240, 235, 255))
    if PFOTE + 4 <= f < PLOPP - 2:
        herz(bild, 32, 3 - (f // 10) % 2)
    if froh:
        herz(bild, 25, 8 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 226)

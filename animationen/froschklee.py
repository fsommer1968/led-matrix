"""Das Glücksschwein findet im Schnee endlich ein riesiges vierblättriges Kleeblatt und will hineinbeißen, da gehen acht Augen auf, denn es sind vier grüne Frösche, die ihre Köpfe zusammenstecken. Sie lachen, zwei hüpfen dem Schwein auf den Rücken, und zusammen ziehen alle durch das Feuerwerk."""
import math

from szene import eff, szene
from _buehne import draussen, rakete, scheibe, weich
from _form import mal
from _gestalten import wurf
from _stell import zu

NAME = "froschklee"
TITEL = "Der Froschklee"
MODELL = "Opus 5.6"

HIMMEL = (26, 38, 128)
GRUEN, GRUEN_H, GRUEN_D = (50, 200, 80), (120, 240, 120), (20, 130, 60)
SCHWEIN = ["..........e..e", "..pppppppppppp", ".ppppppppppkpk", "tpppppppppnnnn", ".ppppppppponno", ".ppppppppppnnn", ".pppppppppppp.", "..pp.pp.pp.pp.", "..hh.hh.hh.hh."]
SC = {"p": (255, 130, 175), "e": (230, 60, 120), "k": (25, 5, 25), "n": (255, 185, 210), "o": (170, 30, 80), "t": (230, 60, 120), "h": (190, 60, 110)}
KX, KY = 47, 6                                          # Mitte des Kleeblatts
BLATT = [(-3, -3), (3, -3), (-3, 3), (3, 3)]
KOMMT, SIEHT, HIN, BEISST, AUGEN, HOPP, SITZT, TRABT, ENDE = 4, 36, 54, 74, 86, 106, 134, 146, 240


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for t, x, y, c in ((SITZT + 6, 54, 5, (255, 215, 80)), (SITZT + 30, 8, 4, (255, 100, 150)), (SITZT + 56, 56, 5, (110, 220, 255))):
        rakete(bild, f, t - 12, x, y, c, 4)


def frosch(bild, x, y, auf=True, f=0, n=0, klein=False):
    """Runder Frosch, Mitte bei (x, y); Augen auf oder zu."""
    x, y = round(x), round(y)
    scheibe(bild, x, y, 2 if klein else 2.6, GRUEN)
    bild.rechteck(x - 1, y - (1 if klein else 2), 2, 1, GRUEN_H)
    if auf:
        oben = y - (2 if klein else 3)
        for s in (-1, 1):
            ax = x + s * 2 - (s > 0)
            bild.rechteck(ax, oben, 2, 2, (255, 255, 255))
            bild.setze(ax + (1 if s < 0 else 0), oben + 1, (10, 20, 10))
            if zu(f, 44, 8 + 7 * n):
                bild.rechteck(ax, oben, 2, 2, GRUEN_D)
        bild.rechteck(x - 1, y + 1, 3, 1, (200, 40, 80))
    if klein:
        bild.rechteck(x - 2, y + 2, 2, 1, GRUEN_D)
        bild.rechteck(x + 1, y + 2, 2, 1, GRUEN_D)


def klee(bild, f):
    """Das Kleeblatt: vier Froschrücken und ein Stiel."""
    if f < HOPP:
        bild.rechteck(KX, KY + 3, 1, 5, GRUEN_D)        # der Stiel
        bild.rechteck(KX + 1, 13, 1, 1, GRUEN_D)
        auf = f >= AUGEN
        zuckt = (f // 3) % 2 if AUGEN - 6 <= f < AUGEN else 0
        for n, (dx, dy) in enumerate(BLATT):
            offen = f >= AUGEN + 2 * n
            hx = dx * (1.05 if auf else 1)
            frosch(bild, KX + hx + (zuckt if n % 2 else 0), KY + dy, offen, f, n)
        if not auf:                                     # die Kerbe in jedem Blatt und die Mitte
            for dx, dy in BLATT:                        # außen ist jedes Blatt ein Herz
                bild.setze(KX + dx * 1.7, KY + dy * 1.7, HIMMEL)
                bild.setze(KX + dx * 1.35, KY + dy * 1.35, GRUEN_D)
            bild.rechteck(KX, KY - 5, 1, 11, GRUEN_D)
            bild.rechteck(KX - 5, KY, 11, 1, GRUEN_D)
    else:
        bild.rechteck(KX, KY + 5, 1, 3, GRUEN_D)


def schweinort(f):
    if f < SIEHT:
        return -10 + 24 * weich(f, KOMMT, SIEHT), KOMMT < f < SIEHT - 3
    if f < HIN:
        return 14, False
    if f < BEISST:
        return 14 + 15 * weich(f, HIN, BEISST), True
    if f < AUGEN + 8:
        return 29, False
    if f < TRABT:
        return 29 - 5 * weich(f, AUGEN + 8, AUGEN + 18), f < AUGEN + 18
    u = f - TRABT                                       # es trabt vergnügt hin und her
    return 24 + 8 * math.sin(u * 0.067), True


def schwein(bild, f):
    x, geht = schweinort(f)
    z = list(SCHWEIN)
    if geht and (f // 4) % 2:
        z[7], z[8] = "...pp.pp.pp.pp", "...hh.hh.hh.hh"
    if zu(f, 52) or f >= TRABT and (f // 10) % 2:
        z[2] = z[2].replace("k", "e")
    if BEISST - 6 <= f < AUGEN:                         # das Maul geht auf
        z[5] = ".ppppppppppooo"
    hoch = 1 if geht and (f // 4) % 2 else 0
    if AUGEN + 4 <= f < AUGEN + 14:
        hoch = round(3 * math.sin(math.pi * (f - AUGEN - 4) / 10))
    mal(bild, x, 13 - hoch, z, SC)
    return x, hoch


def froesche(bild, f, sx, hoch):
    """Zwei hüpfen dem Schwein auf den Rücken, einer hüpft voraus und einer hinterher."""
    if f < HOPP:
        return
    for n, (dx, dy) in enumerate(BLATT):
        t = HOPP + 4 * n
        hopst = round(2 * abs(math.sin((f + 5 * n) * 0.24)))
        ziel = ((sx - 5, 3 - hoch), (sx, 3 - hoch), (sx - 12.5, 11 - hopst), (sx + 13, 11 - hopst))[n]
        if f < t:
            frosch(bild, KX + dx, KY + dy, True, f, n)
        else:
            p = min(1, (f - t) / 14)
            x, y = wurf(p, KX + dx, KY + dy, ziel[0], ziel[1], 2 if p < 1 else 0)
            frosch(bild, x, max(2, y), True, f, n, klein=True)


def extra(bild, f, leer):
    klee(bild, f)
    x, hoch = schwein(bild, f)
    froesche(bild, f, x, hoch)


bilder = szene("kammer", [], [eff("ausruf", SIEHT, 14, 26, 2), eff("ausruf", AUGEN + 6, 12, 31, 0), eff("herz", TRABT + 10, 30, 52, 4)], ende=ENDE, hinten=hinten, extra=extra)

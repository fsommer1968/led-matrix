"""Der Bär will endlich Winterschlaf halten, doch die Maus dreht an der großen Kurbel, und kaum schnarcht er, ist schon Frühling, der Baum blüht, wird grün, wird bunt und wieder kahl, und kaum liegt er wieder, blüht es schon wieder. Da zieht er die Kurbel heraus, nimmt sie mit unter die Pfote, und es bleibt Winter, und er schläft."""
import math

from szene import szene
from _beiwerk import ausruf, zzz
from _buehne import scheibe, weich
from _fundgrube import baerliegt
from _gestalten import maus
from _raffen import gerafft
from _sammelsurium import baerchen
from _stell import mischen

NAME = "jahreskurbel"
TITEL = "Die Kurbel der Jahreszeiten"
MODELL = "Opus 5.6"

# Himmel, Boden, Boden dunkel, Krone
WINTER = ((44, 66, 156), (240, 246, 255), (176, 194, 240), None)
FRUEHLING = ((86, 160, 232), (110, 210, 100), (60, 150, 80), (255, 150, 200))
SOMMER = ((56, 140, 236), (70, 180, 70), (40, 120, 60), (40, 170, 70))
HERBST = ((112, 106, 176), (206, 160, 70), (150, 104, 60), (255, 130, 40))
JAHR = (WINTER, FRUEHLING, SOMMER, HERBST)
# Bild, in dem das nächste Vierteljahr beginnt
WECHSEL = (44, 62, 76, 90, 128, 140, 150, 160)
DAUER = 8
GEHT, ZIEHT, ZURUECK, LIEGT, ENDE = 176, 196, 206, 228, 254
BX, KX = 13, 51
STAMM = (176, 116, 96)


def stand(f):
    """(voriges, jetziges Vierteljahr, Übergang 0 bis 1)"""
    n = sum(f >= t for t in WECHSEL)
    p = weich(f, WECHSEL[n - 1], WECHSEL[n - 1] + DAUER) if n else 1
    return JAHR[(n - 1) % 4], JAHR[n % 4], round(p * 4) / 4


def dreht(f):
    """Winkel der Kurbel: je Vierteljahr eine halbe Umdrehung."""
    return sum(weich(f, t - 7, t + DAUER) for t in WECHSEL) * math.pi


def hinten(bild, f, leer):
    a, b, p = stand(f)
    for ziel, (h, g, d) in ((bild, [mischen(a[k], b[k], p) for k in range(3)]), (leer, WINTER[:3])):
        ziel.rechteck(0, 0, 64, 14, h)
        ziel.rechteck(0, 14, 64, 1, g)
        ziel.rechteck(0, 15, 64, 1, d)


def baum(b, f):
    alt, neu, p = stand(f)
    b.rechteck(33, 8, 2, 6, STAMM)
    for x0, y0, x1, y1 in ((33, 9, 29, 5), (34, 9, 38, 5), (33, 8, 33, 2), (34, 7, 36, 3), (33, 7, 31, 3)):
        b.linie(x0, y0, x1, y1, STAMM)
    krone = neu[3] if p >= 0.5 else alt[3]
    if krone:
        gross = p if neu[3] and not alt[3] else 1 - p if alt[3] and not neu[3] else 1
        r = 1.4 + 2.2 * max(0.25, gross)
        for dx, dy in ((-3, 1), (3, 1), (0, -1), (0, 2)):
            scheibe(b, 33.5 + dx, 4 + dy, r * 0.8, krone)
        hell = tuple(min(255, c + 70) for c in krone)
        for x, y in ((30, 4), (34, 2), (37, 6), (33, 6)):
            b.setze(x, y, hell)
    if neu is HERBST or alt is HERBST and p < 1:                # die Blätter fallen
        for k in range(4):
            u = (f + 7 * k) % 22
            y = 7 + u * 0.4
            if y < 14:
                b.setze(28 + 4 * k + round(1.2 * math.sin(u * 0.5)), y, (255, 150, 50))
    if (neu is WINTER and p >= 0.5) or (alt is WINTER and p < 0.5):
        for x, y in ((29, 4), (38, 4), (33, 1), (36, 2), (31, 2)):
            b.setze(x, y, (250, 252, 255))


def kurbel(b, x, y, w):
    """Kurbel mit rotem Griff: Arm vom Ort (x, y) aus."""
    gx, gy = x + 3.4 * math.cos(w), y + 3.4 * math.sin(w)
    b.linie(round(x), round(y), round(gx), round(gy), (255, 225, 120))
    b.rechteck(round(gx) - (0 if math.cos(w) > 0 else 1), round(gy) - 1, 2, 2, (240, 50, 70))
    return gx, gy


def extra(bild, f, leer):
    baum(bild, f)
    # der Kurbelkasten
    bild.rechteck(KX - 3, 9, 7, 5, (120, 96, 214))
    bild.rechteck(KX - 3, 9, 7, 1, (170, 150, 250))
    bild.rechteck(KX, 6, 1, 4, (170, 150, 250))
    # der Bär
    legt = [(12, WECHSEL[0] + 5), (100, WECHSEL[4] + 5), (LIEGT, 999)]
    schlaeft = any(a <= f < b for a, b in legt)
    x, geht = BX, False
    if GEHT <= f < LIEGT:
        x = BX + 28 * (weich(f, GEHT, ZIEHT - 4) - weich(f, ZURUECK, LIEGT - 4))
        geht = GEHT <= f < ZIEHT - 4 or ZURUECK <= f < LIEGT - 4
    if schlaeft:
        baerliegt(bild, BX, 13, f)
        if not any(f >= b - 6 for _, b in legt):
            zzz(bild, f, 4, 5, (220, 228, 255))
    else:
        ruck = 1 if ZIEHT - 4 <= f < ZIEHT + 2 and f % 2 else 0
        baerchen(bild, x + ruck, 13, f, geht=geht, staunt=any(b <= f < b + 12 for _, b in legt), zu_=94 <= f < 100 or 6 <= f < 12)
    # die Kurbel sitzt am Kasten, später hat sie der Bär
    w = dreht(f) - math.pi / 2
    if f < ZIEHT + 2:
        gx, gy = kurbel(bild, KX, 6, w)
    elif f < LIEGT:
        gx = None
        kurbel(bild, x + 5, 10, -0.2)
    else:
        gx = None
        kurbel(bild, BX + 7, 11, -0.2)
    # die Maus dreht, zuletzt schaut sie verdutzt
    dreht_sie = any(t - 7 <= f < t + DAUER for t in WECHSEL)
    maus(bild, 59, 13 - (1 if dreht_sie and gx is not None and gy < 6 else 0), f, links=True)
    if dreht_sie and gx is not None:
        bild.linie(56, 11, round(gx) + 1, round(gy), (200, 204, 226))
    if ZIEHT + 2 <= f < ZIEHT + 20:
        ausruf(bild, 60, 2)
    for _, b in legt[:2]:
        if b <= f < b + 14:
            ausruf(bild, BX, 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 232)

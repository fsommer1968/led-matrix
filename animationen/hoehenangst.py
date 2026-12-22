"""Zwei Raketen zischen fröhlich hinauf, doch die dritte schaut nach oben und zittert, denn sie hat Höhenangst, da bindet ihr die Maus einen Luftballon um, und sie schwebt ganz langsam mit zugekniffenen Augen hinauf. Oben blinzelt sie und staunt, wie schön es ist, und platzt vor Freude als größtes Herz von allen."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import huepft, scheibe, weich
from _figurinen import zittern
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _strahlen import strahlen

NAME = "hoehenangst"
TITEL = "Die Rakete mit Höhenangst"
MODELL = "Opus 5.6"

NACHT, SCHNEE, SCHNEE_D = (18, 20, 82), (225, 232, 250), (120, 136, 192)
RAKETE = ["..r..", ".rrr.", ".www.", ".kwk.", ".www.", ".wmw.", ".www.", "rwwwr", "r...r"]
ANDERE = (((90, 170, 255), 40), ((110, 230, 130), 52))
KX = 24                                                 # hier steht die ängstliche Rakete
LOS1, LOS2, BANGE, BALLON, FEST_, STEIGT, OBEN, STAUNT, ZUENDET, HERZ, ENDE = 12, 26, 30, 64, 84, 94, 138, 146, 176, 190, 254


def kamera(f):
    """Um so viele Zeilen ist der Boden nach unten aus dem Bild gerutscht."""
    return 13 * (weich(f, STEIGT, OBEN) - weich(f, ZUENDET + 8, HERZ + 12))


def hinten(bild, f, leer):
    tief = round(kamera(f))
    for b, t in ((bild, tief), (leer, 0)):
        b.rechteck(0, 0, 64, 16, NACHT)
        for x, y in ((5, 3), (16, 9), (35, 5), (47, 11), (60, 3), (10, -8), (30, -5), (44, -9), (56, -4)):
            if y + t < 14 + t:
                b.setze(x, y + t, (180, 190, 240))
        b.rechteck(0, 14 + t, 64, 1, SCHNEE)
        b.rechteck(0, 15 + t, 64, 1, SCHNEE_D)
    for n, (farbe, x) in enumerate(ANDERE):             # die zwei mutigen platzen oben
        strahlen(bild, f, (LOS1, LOS2)[n] + 20, x, 4, ((255, 250, 210), farbe), 5, NACHT, 28)
    for n, (t, x, y) in enumerate(((OBEN + 2, 7, 5), (OBEN + 14, 57, 9), (OBEN + 26, 9, 10))):   # rundherum funkelt es
        strahlen(bild, f, t, x, y, ((255, 250, 210), ((255, 205, 60), (225, 120, 255), (120, 235, 140))[n]), 4, NACHT, 26)


def rakete(b, x, y, f, farbe=(255, 70, 90), augen="auf", feuer=False):
    z = list(RAKETE)
    if augen == "zu":
        z[3] = ".www."
        z[4] = ".kwk."
    elif augen == "weit":
        z[2], z[3] = ".kwk.", ".kwk."
        z[5] = ".wmw."
    if feuer:
        x0, y0 = round(x), round(y)
        n = 2 + (f // 2) % 2
        b.rechteck(x0 - 1, y0 + 1, 3, n - 1, (255, 200, 60))
        b.rechteck(x0, y0 + n, 1, 1, (255, 120, 40))
    mal(b, x + 0.5, y, z, {"r": farbe, "w": (250, 250, 255), "k": (24, 16, 50), "m": (255, 110, 130) if augen != "zu" else (120, 90, 140)})


def ballon(b, x, y):
    scheibe(b, x, y, 2.4, (255, 210, 60))
    b.setze(round(x) - 1, round(y) - 1, (255, 250, 210))


def extra(bild, f, leer):
    tief = round(kamera(f))
    # die zwei anderen Raketen
    for n, (farbe, x) in enumerate(ANDERE):
        t = (LOS1, LOS2)[n]
        if f < t:
            rakete(bild, x, 13 - (huepft(f, 1, 7) if f > t - 8 else 0), f, farbe)
        elif f < t + 20:
            p = (f - t) / 20
            rakete(bild, x, 12 - 15 * p * p, f, farbe, feuer=True)
    # die ängstliche
    x, y, augen = KX, 13, "auf"
    if f < BANGE:
        pass
    elif f < STEIGT:
        augen = "zu" if (f // 12) % 3 else "auf"
        if f < FEST_:
            x += zittern(f)
    elif f < ZUENDET:
        p = weich(f, STEIGT, OBEN)
        x = KX + 8 * p + (math.sin(f * 0.12) if p > 0.2 else 0)
        y = 13 + (0 if f < STAUNT else round(0.6 * math.sin(f * 0.15)))
        augen = "zu" if f < STAUNT else "weit" if f < STAUNT + 16 else "auf"
        if STAUNT + 16 < f:
            y = 13 - huepft(f, 1, 8)
    if f < ZUENDET:
        rakete(bild, x, y + (1 if STEIGT <= f < ZUENDET else 0), f, augen=augen)
    elif f < HERZ:
        p = (f - ZUENDET) / (HERZ - ZUENDET)
        rakete(bild, 32, 13 - 14 * p * p, f, augen="auf", feuer=True)
    # der Ballon
    if BALLON <= f < ZUENDET:
        if f < FEST_:
            q = weich(f, BALLON, FEST_ - 4)
            bx = -6 + (KX - 6 + 6) * q
            by = 5 - 3 * weich(f, FEST_ - 6, FEST_)
            bild.linie(round(bx), round(by) + 2, round(bx) - 3 if q < 1 else KX, 8 if q < 1 else 5, (200, 205, 235))
        else:
            bx, by = x, 2
            bild.rechteck(round(x), 4, 1, 2, (200, 205, 235))
        ballon(bild, bx, by)
    elif ZUENDET <= f < ZUENDET + 22:                   # er fliegt allein davon
        ballon(bild, 32 + (f - ZUENDET) * 0.9, 2 - (f - ZUENDET) * 0.25)
    # die Maus
    if f >= BALLON - 2:
        mx = -7 + 20 * weich(f, BALLON - 2, FEST_ - 4)
        my = 13 + tief
        if FEST_ - 6 <= f < FEST_ + 6 or f > HERZ + 14 or FEST_ + 6 < f < STEIGT + 10:
            my -= huepft(f, 2, 8)
        if my < 21:
            maus(bild, mx, my, f, schal=(255, 90, 90), zu_=f > HERZ + 14 and (f // 9) % 2 == 1)
    if BANGE <= f < BANGE + 24:
        ausruf(bild, KX - 6, 1)
    # das größte Herz von allen
    if f >= HERZ:
        u = f - HERZ
        g = min(1, 0.2 + u / 16) * (1.06 if u > 16 and (f // 7) % 2 else 1)
        for yy in range(16):
            for xx in range(18, 51):
                a, c = (xx - 34) / (10.5 * g), -(yy - 7.6) / (6.0 * g)
                h = (a * a + c * c - 1) ** 3 - a * a * c ** 3
                if h <= 0:
                    tief_ = (a * 1.35) ** 2 + (c * 1.35) ** 2 - 1
                    innen = tief_ ** 3 - (a * 1.35) ** 2 * (c * 1.35) ** 3 <= 0
                    funkelt = (xx * 7 + yy * 13 + f // 5) % 23 == 0
                    bild.setze(xx, yy, (255, 245, 220) if funkelt else (255, 110, 150) if innen else (255, 50, 100))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 214)

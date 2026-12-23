"""Die kleine grüne Knetkugel sucht einen Freund, sie knetet sich zum Kater und setzt sich neben den Kater, doch der steht auf und geht, sie knetet sich zur Tanne und stellt sich neben die Tanne, doch die sagt kein Wort. Da kommt die Maus und zieht sie in der Mitte auseinander, und nun sind es zwei Knetkugeln, die umeinander herumhüpfen."""
import math

from szene import szene
from _buehne import draussen, huepft, weich
from _form import oval, tannenbaum
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _truhe import kater, katersitzt

NAME = "knetkugel"
TITEL = "Die Knetkugel"
MODELL = "Opus 5.6"

HIMMEL = (110, 100, 214)
KNET, KNET_H, KNET_D = (150, 240, 60), (214, 255, 140), (84, 176, 40)
KNETKATER = {"o": KNET, "g": (255, 255, 255), "k": (24, 40, 40), "w": KNET_H, "n": KNET_D}
ROLLT1, KNETET1, GEHT, KUGEL1, KNETET2, KUGEL2, MAUS, ZIEHT, RISS, ENDE = 14, 34, 62, 84, 108, 142, 156, 176, 196, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):                              # die richtige Tanne
        tannenbaum(b, 54, 1, 12, farbe=(0, 96, 80), hell=(230, 240, 255))


def augen(b, x, y, f, blick=1, traurig=False):
    x, y = round(x), round(y)
    zu = f % 46 in (8, 9, 10)
    for s in (-1, 1):
        ax = x + s * 2 - (s > 0)
        if zu:
            b.rechteck(ax, y, 2, 1, KNET_D)
        else:
            b.rechteck(ax, y - 1, 2, 2, (255, 255, 255))
            b.setze(ax + (blick > 0), y, (24, 30, 60))
    if traurig:
        b.rechteck(x - 1, y + 2, 2, 1, KNET_D)
        b.setze(x - 2, y + 3, KNET_D)
        b.setze(x + 1, y + 3, KNET_D)
    else:
        b.rechteck(x - 1, y + 2, 2, 1, KNET_D)


def kugel(b, x, f, breit=3.6, hoch=3.6, blick=1, traurig=False, y=13.4):
    oval(b, x, y - hoch, breit, hoch, KNET)
    b.setze(round(x - breit * 0.5), round(y - hoch * 1.7), KNET_H)
    if hoch > 2.4:
        augen(b, x, y - hoch - 0.6, f, blick, traurig)


def knetet(f, t):
    """0 bis 1 bis 0: so platt ist die Knete gerade beim Umformen (14 Bilder ab t)."""
    u = (f - t) / 14
    return math.sin(math.pi * u) if 0 <= u <= 1 else 0


def extra(bild, f, leer):
    # der richtige Kater
    if f < GEHT:
        katersitzt(bild, 11, 13, f, augen="links" if 26 < f < 34 or 50 < f < 58 else "auf")
    elif f < GEHT + 28:
        kater(bild, 11 - 26 * weich(f, GEHT, GEHT + 28), 13, f, links=True, geht=True)
    # die Knete
    platt = max(knetet(f, t) for t in (KNETET1, KUGEL1, KNETET2, KUGEL2))
    if platt > 0.45:
        x = 24 if f < KUGEL1 + 20 else 38
        oval(bild, x, 13.4 - 2.2 + 0.6 * platt, 4 + 1.6 * platt, 2.6 - 0.8 * platt, KNET)
        bild.rechteck(x - 2 + (f // 2) % 2, 11, 3, 1, KNET_D)
    elif f < KNETET1 + 7:
        x = 34 - 10 * weich(f, ROLLT1, ROLLT1 + 16)
        kugel(bild, x, f, y=13.4 - (huepft(f, 2, 8) if ROLLT1 < f < ROLLT1 + 16 else 0), blick=-1)
    elif f < KUGEL1 + 7:
        trauert = f > GEHT + 8
        katersitzt(bild, 24, 13, f, augen="zu" if trauert and (f // 8) % 2 else "links" if f > KNETET1 + 14 else "auf", nickt=1 if trauert else 0, farben=KNETKATER)
    elif f < KNETET2 + 7:
        x = 24 + 14 * weich(f, KUGEL1 + 14, KNETET2 - 2)
        kugel(bild, x, f, y=13.4 - (huepft(f, 2, 8) if KUGEL1 + 14 < f < KNETET2 - 2 else 0))
    elif f < KUGEL2 + 7:
        tannenbaum(bild, 38, 3, 12, farbe=KNET, hell=KNET_H, stamm=False)
        bild.rechteck(37, 13, 3, 1, KNET_D)
        augen(bild, 38, 9, f, 1, traurig=f > KNETET2 + 24)
    elif f < ZIEHT:
        x = 38 - 6 * weich(f, KUGEL2 + 12, ZIEHT - 6)
        kugel(bild, x, f, traurig=f < MAUS + 8, blick=-1)
    elif f < RISS:                                      # sie wird in die Länge gezogen
        q = weich(f, ZIEHT, RISS - 2)
        a, b = 32 - 7 * q, 32 + 3 * q
        r = 3.6 - 0.5 * q
        oval(bild, a, 13.4 - r, r, r, KNET)
        dicke = max(1, round(6 * (1 - q)))
        bild.rechteck(round(a), round(10.5 - dicke / 2), round(b - a), dicke, KNET)
        kugel(bild, b, f, r, r, blick=-1)
        if q > 0.6:
            bild.rechteck(round(a) - 1, 9, 1, 1, KNET_D)
            bild.rechteck(round(a) + 1, 9, 1, 1, KNET_D)
    else:                                               # zwei Kugeln hüpfen umeinander
        fuer = f - RISS
        for k, s in enumerate((-1, 1)):
            x = (25 if s < 0 else 35) + (1.5 * math.sin(fuer * 0.13) if fuer > 14 else 0)
            kugel(bild, x, f + 9 * k, 3.1, 3.1, blick=-s, y=13.4 - huepft(f + 6 * k, 2, 11))
    # die Maus
    if f >= MAUS:
        mx = -4 + 29.5 * weich(f, MAUS, ZIEHT) - 7 * weich(f, ZIEHT, RISS - 2) - 6 * weich(f, RISS, RISS + 10)
        mx = min(mx, 32 - 3.6 - 3) if f < ZIEHT else mx
        zieht = ZIEHT <= f < RISS
        maus(bild, mx - 2.5, 13 - (huepft(f, 1, 7) if f > RISS + 10 else (f // 3) % 2 if zieht else 0), f)
    if f >= RISS + 12:
        herzen(bild, f, RISS + 12, ((29, 3),), farbe=(255, 90, 150))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)

"""Kurz vor Mitternacht hängt sich die Maus an den Zeiger der großen Uhr und bindet ihn mit einer Schleife fest, und die ganze Welt steht still, der Kater mitten im Sprung und die Rakete mitten in der Luft. In aller Ruhe malt sie dem Kater einen Schnurrbart, setzt ihm ein Hütchen auf und nascht die Torte, dann löst sie die Schleife, alles geht weiter, und der Kater wundert sich."""
import math

from szene import szene
from _beiwerk import frage
from _buehne import draussen, scheibe, weich
from _figurinen import bogen
from _gestalten import maus
from _kabinett import wenig_farben
from _manege import note
from _raffen import gerafft
from _stell import mischen
from _strahlen import strahlen
from _truhe import kater

NAME = "zeitstopp"
TITEL = "Die Maus hält die Zeit an"
MODELL = "Opus 5.6"

NACHT = (22, 30, 116)
STEIN, STEIN_D, BLATT, ZEIGER, GOLD = (214, 170, 130), (160, 112, 96), (255, 255, 255), (40, 30, 90), (255, 205, 60)
UX, UY = 53, 6                                          # Mitte der Uhr
STOPP, UNTEN, MALT, HUT, TORTE, SATT, HOCH, LOS, PENG, ENDE = 36, 58, 72, 88, 112, 150, 168, 180, 196, 254
TX = 29                                                 # die Torte
KX = 12


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)


def uhr(b, f):
    b.rechteck(46, 0, 15, 14, STEIN)
    b.rechteck(60, 0, 1, 14, STEIN_D)
    scheibe(b, UX, UY, 6, GOLD)
    scheibe(b, UX, UY, 5, BLATT)
    for dx, dy in ((0, -5), (5, 0), (0, 5), (-5, 0)):
        b.setze(UX + dx, UY + dy, STEIN_D)
    b.linie(UX, UY, UX, UY - 2, (120, 110, 200))                 # der kleine Zeiger steht schon fast auf zwölf
    p = weich(f, LOS, LOS + 8)
    w = -0.62 + 0.62 * p
    b.linie(UX, UY, UX + round(4.4 * math.sin(w)), UY - round(4.4 * math.cos(w)), ZEIGER)
    b.setze(UX, UY, ZEIGER)


def torte(b, bisse):
    b.rechteck(TX - 4, 13, 9, 1, (190, 120, 220))
    b.rechteck(TX, 12, 1, 1, (190, 120, 220))
    b.rechteck(TX - 4, 11, 9, 1, (150, 220, 255))
    breit = 7 - 2 * bisse                               # von rechts her weggeknabbert
    if breit > 0:
        b.rechteck(TX - 3, 9, breit, 2, (255, 150, 200))
        b.rechteck(TX - 3, 8, breit, 1, (255, 250, 250))
        b.rechteck(TX - 3, 7, min(breit, 2), 1, (240, 40, 70))
    else:
        b.setze(TX - 2, 10, (255, 150, 200))
        b.setze(TX + 1, 10, (255, 250, 250))


def steht(f):
    """Steht die Zeit still?"""
    return STOPP <= f < LOS


def lebenszeit(f):
    """Zeit, die für Kater und Rakete vergeht."""
    return f if f < STOPP else STOPP if f < LOS else STOPP + f - LOS


def rakete(b, t):
    y = 13 - 0.6 * max(0, t - 22)
    if 22 <= t < 22 + 16:
        x = 36
        b.rechteck(x, round(y) - 3, 2, 3, (255, 70, 90))
        b.rechteck(x, round(y) - 4, 1, 1, (255, 255, 255))
        for k in range(3):
            b.setze(x + (k + t) % 2, round(y) + k, ((255, 240, 140), (255, 160, 60), (190, 90, 40))[k])


def extra(bild, f, leer):
    t = lebenszeit(f)
    bisse = sum(f >= TORTE + 8 * k for k in range(1, 5))
    # was stehen bleibt: Kater im Sprung, Rakete, ein paar Schnipsel
    sprung = abs(math.sin((t - 16) * math.pi / 40)) if t < STOPP + 20 else 0
    ky = 13 - round(2 * sprung)
    fertig = f >= PENG
    for k in range(6):                                  # bunte Schnipsel schweben
        u = (t * 0.4 + 5 * k) % 15
        if u < 13:
            bild.setze((7, 21, 26, 34, 41, 43)[k], u, ((255, 90, 130), (255, 220, 80), (110, 230, 160), (130, 200, 255), (255, 140, 230), (255, 160, 70))[k])
    rakete(bild, t)
    kater(bild, KX, ky, t if f < PENG else f, augen="auf" if not fertig else "weit" if f < PENG + 16 else "auf", maul="auf" if f < STOPP - 14 else "zu")
    if steht(f):                                        # die Welt wird grau
        for y in range(14):
            for x in range(46):
                c = bild.px[y][x]
                if c != NACHT:
                    g = round((c[0] * 3 + c[1] * 5 + c[2] * 2) / 10 / 24) * 24
                    bild.px[y][x] = mischen((g, g, min(255, g + 40)), c, 0.12)
    torte(bild, bisse)
    uhr(bild, f)
    # Schnurrbart und Hütchen
    hx, hy = KX + 1, ky - 9
    if f >= MALT + 8:
        n = min(3, (f - MALT - 8) // 3 + 1)
        for s in (-1, 1):
            for k in range(1, n + 1):
                bild.setze(hx + s * k, ky - 4 - (1 if k == 3 else 0), (30, 16, 60))
    if f >= HUT + 10:
        for k, h in enumerate((2, 1, 0)):
            if hy - k >= 0:
                bild.rechteck(hx - h, hy - k, 2 * h + 1, 1, (90, 220, 255) if k % 2 else (255, 80, 170))
    # die Schleife am Zeiger
    if STOPP + 6 <= f < LOS:
        for dx, dy in ((-1, -1), (-1, 0), (0, 0), (1, 0), (1, -1)):
            bild.setze(UX - 2 + dx, UY - 3 + dy, (250, 40, 90))
    # die Maus
    halt = (UX - 4, UY + 2)
    if f < STOPP - 10:
        maus(bild, 42, 13, f)
    elif f < STOPP:
        x, y = bogen(weich(f, STOPP - 10, STOPP), 42, 13, *halt, 2)
        maus(bild, x, y, f)
    elif f < UNTEN - 10:                                # sie hängt am Zeiger und knotet
        maus(bild, halt[0], halt[1] + (f // 5) % 2, f)
    elif f < UNTEN:
        x, y = bogen(weich(f, UNTEN - 10, UNTEN), *halt, 40, 13, 2)
        maus(bild, x, y, f, links=True)
    elif f < MALT:
        maus(bild, 40 - 18 * weich(f, UNTEN, MALT), 13, f, links=True)
    elif f < HUT:                                       # sie malt den Schnurrbart
        maus(bild, 22, 13 - 3 * weich(f, MALT, MALT + 6), f, links=True)
        bild.linie(19, 8, 17, 9, (255, 220, 90))
    elif f < TORTE - 10:                                # und setzt ihm das Hütchen auf
        maus(bild, 22, 10, f, links=True, zu_=f > HUT + 10 and (f // 6) % 2 == 0)
        if f < HUT + 10:
            p = weich(f, HUT, HUT + 10)
            for k, h in enumerate((2, 1, 0)):
                bild.rechteck(round(19 - 6 * p) - h, round(6 - 2 * p) - k, 2 * h + 1, 1, (90, 220, 255) if k % 2 else (255, 80, 170))
    elif f < SATT:                                      # Torte!
        x = 22 + 14 * weich(f, TORTE - 10, TORTE - 2)
        maus(bild, x + (1 if (f // 4) % 2 and f > TORTE and bisse < 4 else 0), 13 - (2 if f < TORTE - 4 else 0), f, links=f >= TORTE - 3, zu_=f > TORTE and (f // 8) % 2 == 0)
        if f >= TORTE and bisse < 4 and (f // 3) % 2:
            bild.setze(32, 8, (255, 150, 200))
            bild.setze(33, 10, (255, 250, 250))
    elif f < HOCH - 8:
        maus(bild, 36 + 5 * weich(f, SATT, HOCH - 8), 13, f)
    elif f < LOS:
        x, y = bogen(weich(f, HOCH - 8, HOCH + 2), 41, 13, *halt, 2)
        maus(bild, x, y, f)
    else:                                               # sie springt ab und pfeift unschuldig
        x, y = bogen(weich(f, LOS, LOS + 10), *halt, 41, 13, 2)
        maus(bild, x, y, f, links=False)
        if f > PENG + 12 and (f // 18) % 2 == 0:
            note(bild, 45 - 1, 3 + (f // 6) % 2, (255, 235, 120))
    # Mitternacht
    for n in range(3):
        strahlen(bild, f, PENG + 14 * n, (37, 31, 36)[n], (4, 3, 5)[n], ((255, 250, 210), ((255, 90, 130), (110, 230, 160), (255, 220, 80))[n]), 4, NACHT, 32)
    if PENG + 12 <= f:
        if (f // 26) % 2 == 0:
            frage(bild, 20, 1)


bilder = wenig_farben(gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 182))

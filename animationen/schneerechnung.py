"""Im Schnee steht eine Rechnung, große Kugel plus kleine Kugel plus Möhre, und auf dem Gleichheitszeichen sitzt die Maus und wartet, was herauskommt. Eins nach dem anderen fällt vom Himmel, und es ist ein Schneemann, und dann geht es weiter, Schneemann plus Schneefrau ist gleich ein großes Herz."""
import math

from szene import szene
from _beiwerk import frage
from _buehne import scheibe
from _figurinen import bogen
from _form import mal
from _gestalten import huepft, maus
from _kabinett import wisch
from _raffen import gerafft
from _setzkasten import nacht
from basis import Bild

NAME = "schneerechnung"
TITEL = "Eins plus eins"
MODELL = "Opus 5.6"

GELB, WEISS, KOHLE, ORANGE = (255, 214, 60), (255, 255, 255), (26, 20, 56), (255, 130, 30)
HERZ = [".rrr...rrr.", "rrrrr.rrrrr", "rhhrrrrrrrr", "rhrrrrrrrrr", "rrrrrrrrrrr", ".rrrrrrrrr.", "..rrrrrrr..", "...rrrrr...", "....rrr....", ".....r....."]
ERST, TAKT, DA, FLUG, WACH, WISCH, NEU, HERZ_AB, HERZ_DA, ENDE = 8, 10, 62, 78, 128, 146, 162, 206, 216, 254
EX = 55                                                 # hier steht das Ergebnis
STERNE = ((3, 1), (24, 2), (37, 1), (61, 3))


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def plus(b, x, y=9):
    b.rechteck(round(x) - 2, y, 5, 1, GELB)
    b.rechteck(round(x), y - 2, 1, 5, GELB)


def gleich(b, x):
    b.rechteck(round(x) - 3, 9, 7, 1, GELB)
    b.rechteck(round(x) - 3, 12, 7, 1, GELB)


def kugel(b, x, unten, r):
    scheibe(b, x, unten - r, r + 0.3, WEISS)
    b.setze(x + r - 1, unten - 1, (196, 208, 246))


def nase(b, x, y):
    mal(b, x + 0.5, y + 1, ["g.ooo..", ".gooooo", "g.ooo.."], {"o": ORANGE, "g": (90, 230, 100)})


def mann(b, x, f, schleife=False, wach=True, hut=True, links=False):
    """Schneemann aus zwei Kugeln, 7 breit und 12 hoch, mit Hut oder rosa Schleife."""
    x = round(x)
    kugel(b, x, 13, 3)
    kugel(b, x, 8, 2)
    s = -1 if links else 1
    b.setze(x, 9, KOHLE)
    b.setze(x, 11, KOHLE)
    if wach and f % 50 > 3:
        b.setze(x - 1, 5, KOHLE)
        b.setze(x + 1, 5, KOHLE)
    b.rechteck(min(x + s, x + 3 * s), 6, 3, 1, ORANGE)
    if schleife:
        b.figur(x - 2, 1, ["pp.pp", "ppwpp", "pp.pp"], {"p": (255, 90, 170), "w": (255, 210, 230)})
    elif hut:
        b.rechteck(x - 2, 3, 5, 1, (130, 80, 224))
        b.rechteck(x - 1, 1, 3, 2, (130, 80, 224))


def faellt(f, t, boden):
    """Unterste Zeile eines Teils, das ab Bild t von oben auf die Zeile boden fällt (None = noch nicht da)."""
    u = (f - t) / 9
    return None if u < 0 else round(boden - 16 * (1 - min(1, u) ** 2))


def erst(b, f):
    """Kugel plus Kugel plus Möhre: jedes Teil hüpft kurz, dann fällt es rechts ins Ergebnis."""
    hopp = [round(2 * math.sin(math.pi * min(1, max(0, (f - FLUG - 16 * k) / 8)))) for k in range(3)]
    if f >= ERST:
        kugel(b, 5, 13 - hopp[0], 3)
    if f >= ERST + TAKT:
        plus(b, 13)
    if f >= ERST + 2 * TAKT:
        kugel(b, 20, 13 - hopp[1], 2)
    if f >= ERST + 3 * TAKT:
        plus(b, 27)
    if f >= ERST + 4 * TAKT:
        nase(b, 35, 11 - hopp[2])
    if f >= ERST + 5 * TAKT - 4:
        gleich(b, 45)
    if DA - 6 <= f < FLUG + 4:
        frage(b, EX, 5 + (f // 8) % 2)
    if f >= WACH:
        mann(b, EX, f)
        return
    y1, y2, y3 = faellt(f, FLUG + 6, 13), faellt(f, FLUG + 22, 8), faellt(f, FLUG + 38, 6)
    if y1 is not None:
        kugel(b, EX, y1, 3)
    if y2 is not None:
        kugel(b, EX, y2, 2)
    if y3 is not None:
        b.rechteck(EX + 1, y3, 3, 1, ORANGE)


def dann(b, f):
    """Schneemann plus Schneefrau ist gleich ein Herz."""
    mann(b, 7, f)
    if f >= NEU:
        plus(b, 16)
    y1, y2 = faellt(f, NEU + 6, 13), faellt(f, NEU + 14, 8)
    if f >= NEU + 26:
        mann(b, 26, f, schleife=True, links=True)
    else:
        if y1 is not None:
            kugel(b, 26, y1, 3)
        if y2 is not None:
            kugel(b, 26, y2, 2)
    gleich(b, 38)
    if f >= HERZ_AB + 5:
        mal(b, 53.5, 12, HERZ, {"r": (255, 60, 100) if (f // 9) % 2 else (240, 40, 80), "h": (255, 190, 210)})
    elif f >= HERZ_AB:
        mal(b, 53.5, 10, [".r.r.", "rrrrr", ".rrr.", "..r.."], {"r": (240, 40, 80)})
    elif f >= NEU + 26:
        frage(b, 53, 5 + (f // 8) % 2)


def extra(bild, f, leer):
    froh = WACH <= f < WISCH or f >= HERZ_DA
    y = 8 - (huepft(f, 2, 10) if froh else 0)
    lacht = froh and (f // 10) % 2 == 0
    if f < WISCH + 10:
        erst(bild, f)
        # die Maus kommt gelaufen und springt auf das Gleichheitszeichen
        if f < DA - 8:
            maus(bild, 70 - 25 * min(1, f / (DA - 10)), 13, f, links=True)
        else:
            mx, my = bogen((f - DA + 8) / 8, 45, 13, 45, 8, 3)
            maus(bild, mx, min(my, y) if f >= DA else my, f, links=DA + 4 <= f < FLUG + 4 and (f // 12) % 2 == 0, zu_=lacht)
    if f >= WISCH:                                      # ein Wisch, und die nächste Rechnung steht da
        b = Bild()
        b.px = [list(z) for z in leer.px]
        dann(b, f)
        maus(b, 38, y, f, links=NEU <= f < HERZ_AB - 8, zu_=lacht)
        p = min(1, (f - WISCH) / 10)
        wisch(bild, b, p) if p < 1 else setattr(bild, "px", b.px)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 195)

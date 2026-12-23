"""Die Maus hängt sich an den Zeiger der großen Uhr und dreht ihn zurück, da wird der große Bär daneben kleiner und kleiner, bis er als Baby mit dem Schnuller im Schnee sitzt. Erschrocken dreht sie vorwärts, viel zu weit, und nun steht da ein uralter Bär mit langem weißem Bart und Stock, vorsichtig schiebt sie den Zeiger genau auf zwölf, und der Bär ist wieder der alte."""
import math

from szene import szene
from _beiwerk import ausruf, baer
from _buehne import draussen, huepft, scheibe, weich
from _figurinen import bogen
from _form import mal, tannenbaum
from _fundus import faden
from _gestalten import maus
from _raffen import gerafft
from _stell import zu
from _strahlen import strahlen
from _zutaten import puff

NAME = "altersuhr"
TITEL = "Jung und alt"
MODELL = "Opus 5.6"

HIMMEL = (30, 40, 130)
GOLD, BLATT, ZEIGER = (255, 200, 60), (255, 250, 225), (40, 30, 90)
JUNG = [".bb..bb.", "bbbbbbbb", "bbkbbkbb", "bbbnnbbb", ".bnkknb.", "bbbbbbbb", "bbboobbb", "bbboobbb", ".bb..bb."]
BABY = [".bb.bb.", "bbbbbbb", "bkbbbkb", "bbpppbb", ".bpwpb.", "bbooobb", "bbb.bbb"]
BF = {"b": (190, 114, 54), "o": (235, 180, 115), "n": (245, 208, 155), "k": (24, 14, 34), "p": (255, 110, 170), "w": (255, 255, 255)}
CX, CY = 9, 7                                           # Mitte der Uhr
BX, TX = 36, 55                                         # Bär und Tanne
SPRUNG, ZURUECK, J1, KLEIN, HALT1, VOR, J2, GROSS2, ALT, HALT2, SACHT, GUT, ENDE = 14, 24, 42, 60, 74, 92, 106, 120, 138, 150, 168, 188, 254


def winkel(f):
    """Zeigerstellung in Umdrehungen, 0 = zwölf Uhr."""
    a = -0.12
    a -= 1.6 * weich(f, ZURUECK, HALT1)
    a += 3.2 * weich(f, VOR, HALT2)
    return a - 1.48 * weich(f, SACHT, GUT)


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def alter(f):
    """0 Baby, 1 jung, 2 groß, 3 uralt."""
    if f < J1:
        return 2
    if f < KLEIN:
        return 1
    if f < J2:
        return 0
    if f < GROSS2:
        return 1
    if f < ALT:
        return 2
    return 3 if f < GUT - 6 else 2


def extra(bild, f, leer):
    n = alter(f)
    # Feuerwerk um Mitternacht
    for k, (t, x, y, c) in enumerate(((GUT + 4, 25, 4, (255, 90, 130)), (GUT + 14, 46, 4, (120, 220, 255)), (GUT + 26, 25, 4, (255, 220, 80)), (GUT + 36, 46, 4, (170, 255, 130)))):
        strahlen(bild, f, t, x, y, ((255, 250, 210), c), 3 if x < 40 else 4, HIMMEL, 26)
    # die Tanne wächst mit
    oben = {0: 12, 1: 9, 2: 6, 3: 1}[n]
    if oben > 11:
        bild.rechteck(TX, 12, 1, 2, (120, 70, 45))
        bild.rechteck(TX - 1, 12, 3, 1, (40, 190, 80))
        bild.setze(TX, 11, (40, 190, 80))
    else:
        tannenbaum(bild, TX, oben, 12, (0, 150, 64), (90, 220, 110))
    # der Bär
    froh = f >= GUT
    hoch = huepft(f, 2, 9) if froh else 0
    if n == 2:
        baer(bild, BX, 13 - hoch, f, froh=froh, schreck=ZURUECK < f < J1 or GROSS2 <= f < ALT)
    elif n == 3:                                        # grau, Bart, Stock
        z = (f // 6) % 2
        baer(bild, BX, 13, f, farben={"b": (168, 150, 160), "o": (215, 200, 205)})
        bild.rechteck(BX - 3, 8, 6, 2, (255, 255, 255))
        bild.rechteck(BX - 2, 10, 4, 2, (255, 255, 255))
        bild.rechteck(BX - 1, 12, 2, 1, (255, 255, 255))
        for s in (-4, 2):                               # Brille
            bild.rechteck(BX + s, 6, 2, 1, (255, 215, 90))
        bild.rechteck(BX + 7 + z, 7, 1, 7, (255, 190, 100))
        bild.rechteck(BX + 6 + z, 7, 1, 1, (255, 190, 100))
        bild.rechteck(BX + 5, 9, 2, 1, (168, 150, 160))
    else:
        z = list(JUNG if n else BABY)
        if zu(f, 40, 8):
            z[2] = z[2].replace("k", "n")
        if n == 0 and (f // 6) % 2:                     # er nuckelt
            z[4] = ".bbwbb."
        mal(bild, BX + (0.5 if n == 0 else 0), 13, z, BF)
        if n == 0 and HALT1 <= f < VOR:                 # und weint
            for s in (-3, 3):
                u = (f + 4 * s) % 12
                bild.setze(BX + s, 9 + u // 3, (150, 220, 255))
    for t in (J1, KLEIN, J2, GROSS2, ALT, GUT - 6):     # Puff bei jeder Verwandlung
        puff(bild, BX, 9, f - t + 2, 11, (210, 220, 255), 7)
    # die Uhr
    scheibe(bild, CX, CY, 6.5, GOLD)
    scheibe(bild, CX, CY, 5.4, BLATT)
    for w in range(4):
        bild.setze(CX + 4.6 * math.cos(w * math.pi / 2), CY + 4.6 * math.sin(w * math.pi / 2), (220, 60, 90))
    a = 2 * math.pi * winkel(f)
    sx, sy = math.sin(a), -math.cos(a)
    s2 = 2 * math.pi * winkel(f) / 12
    faden(bild, CX, CY, CX + 2.6 * math.sin(s2), CY - 2.6 * math.cos(s2), (220, 60, 90))
    faden(bild, CX, CY, CX + 5 * sx, CY + 5 * sy, ZEIGER)
    bild.rechteck(CX - 2, 13, 5, 1, GOLD)
    # die Maus am Zeiger
    hx, hy = CX + 5.5 * sx, min(13, max(4, CY + 5.5 * sy + 2))
    if f < SPRUNG:
        maus(bild, 21, 13, f, links=True)
    elif f < ZURUECK - 2:
        maus(bild, *bogen((f - SPRUNG) / (ZURUECK - 2 - SPRUNG), 21, 13, hx, hy, 1), f, links=True)
    elif f < GUT + 6:
        maus(bild, hx, hy, f, links=ZURUECK <= f < HALT1 or f >= SACHT)
    else:
        x, y = bogen((f - GUT - 6) / 12, hx, hy, 21, 13, 1)
        maus(bild, x, max(4, y) - (huepft(f, 2, 8) if f > GUT + 18 else 0), f)
    if HALT1 <= f < VOR - 2 or HALT2 <= f < SACHT - 2:
        ausruf(bild, 21, 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

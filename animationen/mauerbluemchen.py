"""Auf dem Silvesterball tanzen alle Mäuse zu zweit, nur das Mauerblümchen steckt in seiner Mauer fest und lässt den Kopf hängen, denn niemand fordert es auf. Da nimmt der Frosch seinen Hut ab, der ist ein Blumentopf, er zieht, und plopp, steht es darin, und nun wirbeln die beiden schöner als alle anderen."""
import math

from szene import szene
from _allerlei import FROSCH, FROSCHF
from _beiwerk import ausruf
from _buehne import huepft, weich
from _figurinen import bogen
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import bluete, zu

NAME = "mauerbluemchen"
TITEL = "Das Mauerblümchen"
MODELL = "Opus 5.6"

HIMMEL, BODEN, BODEN_D = (40, 26, 110), (214, 130, 220), (140, 70, 170)
ZIEGEL, FUGE = (214, 104, 84), (150, 62, 72)
KOPF = [".ppp.", "pyyyp", "pkykp", "pyryp", ".ppp."]
BF = {"b": (120, 210, 255), "p": (255, 130, 200), "y": (255, 224, 80), "k": (50, 20, 60), "r": (230, 60, 90)}
STIEL, TON, TON_H = (90, 220, 110), (240, 130, 70), (255, 180, 120)
MERKT, HIN, HUT, ZIEHT, PLOPP, TANZT, ALLE, ENDE = 52, 64, 82, 98, 112, 134, 168, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, BODEN)
        b.rechteck(0, 15, 64, 1, BODEN_D)
        # die Mauer
        b.rechteck(0, 3, 12, 11, ZIEGEL)
        for k, y in enumerate((3, 6, 9, 12)):
            b.rechteck(0, y + 2 if y < 12 else 13, 12, 1, FUGE)
            for x in range(3 if k % 2 else 0, 12, 6):
                b.rechteck(x + 2, y, 1, 2, FUGE)
        b.rechteck(0, 2, 13, 1, (240, 236, 255))
    for t, x, y, c in ((ALLE + 4, 58, 3, (255, 220, 80)), (ALLE + 26, 45, 3, (110, 230, 255)), (ALLE + 48, 58, 3, (255, 90, 110))):
        bluete(bild, f, t, x, y, c, HIMMEL, 4)


def topf(b, x, y):
    x, y = round(x), round(y)
    b.rechteck(x - 3, y - 3, 7, 1, TON_H)
    b.rechteck(x - 2, y - 2, 5, 3, TON)


def bluemchen(b, x, y, f, traurig=False, dreht=False):
    """Blütenkopf mit Gesicht, 5×5, Mitte bei (x, y)."""
    z = list(KOPF)
    if traurig:
        z[3] = "pbyyp" if (f // 8) % 2 else "pyyyp"
        if (f // 8) % 2 == 0:
            z[4] = ".bpp."
    elif zu(f, 44, 12) or dreht and (f // 8) % 3 == 0:
        z[2] = "pyyyp"
    if dreht and (f // 5) % 2:
        z[0], z[4] = "p.p.p", "p.p.p"
    mal(b, x + 0.5, round(y) + 2, z, BF)


def paar(b, x, y, f, takt, k):
    """Zwei Mäuse tanzen umeinander."""
    w = f * 2 * math.pi / takt + k * 2
    for s, schal in ((1, (255, 80, 90)), (-1, (80, 170, 255))):
        px = x + s * 3.2 * math.cos(w)
        maus(b, px, y - huepft(f + 5 * (s > 0), 1, 8), f, links=s * math.cos(w) > 0, schal=schal, versatz=6 * k + 3 * s)


def extra(bild, f, leer):
    # die Paare auf dem Ball
    for k, x in enumerate((44, 57)):
        if f < ALLE:
            paar(bild, x, 13, f, 40, k)
        else:                                           # alle schauen zu und klatschen
            for s in (-1, 1):
                maus(bild, x + 3.2 * s, 13 - huepft(f + 4 * s + 7 * k, 1, 7), f, links=True, schal=(255, 80, 90) if s > 0 else (80, 170, 255), zu_=(f // 9 + k + s) % 3 == 0)
    # der Frosch
    fx = 30
    fy = 13
    if HIN <= f < HIN + 10:
        fy -= huepft(f - HIN, 2, 10)
    if ZIEHT <= f < PLOPP:
        fx += round(0.8 * math.sin(f * 0.8))
    tx, ty = 19.0, 13.0                                 # der Topf mit dem Blümchen
    if f >= TANZT:
        u = f - TANZT
        fx += round(math.sin(u * 0.17))
        fy -= huepft(u, 2, 10)
        tx += round(math.sin(u * 0.17))
        ty -= huepft(u + 10, 2, 10)
    links = f >= MERKT
    z = list(FROSCH)
    if zu(f, 52, 24) or f > TANZT and (f // 10) % 2:
        z[1] = ".gkkg..gkkg."
    if HUT + 10 <= f < ZIEHT:                           # er verbeugt sich
        z = z[:5] + z[7:]
    mal(bild, fx, fy, z, FROSCHF, links=not links)
    if f < HUT:
        topf_x, topf_y = fx + (0 if links else 0), fy - 9
        bild.rechteck(round(topf_x) - 2, round(topf_y) - 2, 5, 2, TON)
        bild.rechteck(round(topf_x) - 3, round(topf_y), 7, 1, TON_H)
    elif f < HUT + 10:
        px, py = bogen((f - HUT) / 10, fx, 4, 19, 13, 0)
        topf(bild, px, py)
    else:
        topf(bild, tx, ty)
    if MERKT <= f < HIN + 4:
        ausruf(bild, 21, 0, (255, 230, 90))
    # das Blümchen: erst in der Mauer, dann im Topf
    if f < PLOPP:
        froh = f >= HIN + 6
        haengt = 0 if froh else 2
        zieht = weich(f, ZIEHT, PLOPP) * 2 if f >= ZIEHT else 0
        kx, ky = 16 + zieht, 6 + haengt
        bild.linie(11, 9, 14, 9, STIEL)
        bild.linie(14, 9, round(kx), round(ky) + 2, STIEL)
        if zieht:                                       # der Arm des Frosches
            bild.rechteck(19, 8, max(0, round(fx) - 24), 2, FROSCHF["g"])
        bluemchen(bild, kx, ky, f, traurig=not froh)
    elif f < PLOPP + 10:
        p = (f - PLOPP) / 10
        kx, ky = bogen(p, 18, 6, 19, 4, 0.5)
        bild.linie(round(kx), round(ky) + 3, round(kx), min(10, round(ky) + 6), STIEL)
        bluemchen(bild, kx, ky, f)
        topf(bild, tx, ty)
        for k in range(4):                              # Bröckchen aus der Mauer
            u = f - PLOPP
            bild.setze(12 + k * 0.4 * u * 0.6, 9 - u * 0.3 * (k % 2) + 0.07 * u * u, FUGE)
    else:
        neigt = round(0.9 * math.sin((f - TANZT) * 0.17 + 1)) if f >= TANZT else 0
        bild.linie(round(tx), round(ty) - 4, round(tx) + neigt, round(ty) - 6, STIEL)
        bild.setze(round(tx) + 1, round(ty) - 5, STIEL)
        bluemchen(bild, round(tx) + neigt, round(ty) - 9, f, dreht=f >= TANZT)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

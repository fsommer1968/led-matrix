"""Der rosa Wurm mit dem Zylinder hat zum Silvestertanz keine Partnerin, da schaut aus dem Loch nebenan ein zweites rosa Ende heraus, er verneigt sich und tanzt mit ihm, doch sooft er daran zieht, zieht es an ihm selbst, denn es ist sein eigener Schwanz. Traurig lässt er den Hut hängen, da taucht aus dem dritten Loch eine Wurmdame mit Schleife auf, und die beiden schmiegen sich zu einem Herz zusammen."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _buehne import weich
from _manege import herzen, note
from _raffen import gerafft
from _stell import zu
from _strahlen import strahlen

NAME = "wurmtanz"
TITEL = "Der Wurm sucht eine Tänzerin"
MODELL = "Opus 5.6"

HIMMEL = (26, 32, 120)
SCHNEE, ERDE, GANG = (232, 238, 255), (120, 140, 210), (54, 60, 140)
ROSA, ROSA_D, LILA, LILA_D = (255, 130, 160), (225, 90, 130), (255, 190, 110), (240, 140, 60)
HUT, BAND = (120, 80, 220), (255, 220, 70)
A, B, C = 13, 27, 47                                    # die drei Löcher
KOMMT, SIEHT, GRUSS, TANZ, ZIEHT, AHA, TRAURIG, DAME, TAUCHT, NEBEN, HERZ, ENDE = 4, 30, 44, 58, 94, 122, 140, 156, 172, 190, 204, 254
OB = 12                                                 # Zeile der Schneedecke


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, OB, HIMMEL)
        b.rechteck(0, OB, 64, 1, SCHNEE)
        b.rechteck(0, OB + 1, 64, 15 - OB, ERDE)
        for x in (A, B, C):
            b.rechteck(x - 2, OB, 6, 1, GANG)
            b.rechteck(x - 1, OB + 1, 4, 1, GANG)


def hals(b, x, hoch, neig, farbe, dunkel, bauch=0):
    """Wurmkörper, drei Pixel dick, wächst aus dem Loch bei x; neig = Bogen oben, bauch = Bogen in der Mitte. Liefert die Spitze."""
    n = max(0, round(hoch * 2))
    px, py = x, OB
    for k in range(n + 1):
        u = k / 2
        q = u / max(1, hoch)
        px = x + neig * q * q + bauch * math.sin(math.pi * min(1, q * 1.15))
        py = OB - u
        b.rechteck(round(px), round(py), 3, 1, dunkel if round(u) % 3 == 2 else farbe)
    return round(px) + 1, round(py)


def kopf(b, x, y, f, blick, farbe, froh=False, traurig=False, versatz=0):
    """Kopf 5 breit und 4 hoch, Mitte x, unterste Zeile y."""
    b.rechteck(x - 2, y - 3, 5, 4, farbe)
    k = (30, 16, 50)
    if froh and (f // 10) % 3 or zu(f, 46, 9 + versatz):
        b.setze(x - 1, y - 2, k)
        b.setze(x + 1, y - 2, k)
    else:
        for dx in (-1, 1):
            b.setze(x + dx, y - 2, (255, 255, 255))
        b.setze(x + (1 if blick > 0 else -1), y - 2, k)
        b.setze(x + (-1 if blick > 0 else 1), y - 2, k)
    if traurig:
        b.rechteck(x - 1, y, 3, 1, k)
    else:
        b.rechteck(x, y, 2 if blick > 0 else 1, 1, (200, 30, 80))
        if blick <= 0:
            b.setze(x - 1, y, (200, 30, 80))


def zylinder(b, x, y, schief=0):
    b.rechteck(x - 2, y, 5, 1, HUT)
    b.rechteck(x - 1 + schief, y - 2, 3, 2, HUT)
    b.rechteck(x - 1 + schief, y - 1, 3, 1, BAND)


def schleife(b, x, y):
    for dx, dy in ((-2, -1), (-2, 0), (-1, 0), (0, 0), (1, 0), (2, 0), (2, -1)):
        b.setze(x + dx, y + dy, (90, 220, 255))


def extra(bild, f, leer):
    wieg = math.sin(f * math.pi / 13)
    # der Gang unter dem Schnee wird sichtbar, sobald er es merkt
    if ZIEHT <= f < TAUCHT:
        p = weich(f, ZIEHT, ZIEHT + 8) - weich(f, TAUCHT - 8, TAUCHT)
        if p > 0.5:
            bild.rechteck(A - 1, 13, B - A + 4, 3, GANG)
            bild.rechteck(A, 13, 3, 1, ROSA)
            bild.rechteck(B, 13, 3, 1, ROSA)
            for x in range(A, B + 3):
                bild.rechteck(x, 14, 1, 1, ROSA_D if (x + (f // 3 if f < AHA else 0)) % 4 == 0 else ROSA)
    # der Wurm mit dem Hut
    if f < TAUCHT + 4:
        hoch = 6.4 * weich(f, KOMMT - 4, KOMMT + 14)
        neig, hut_tief, ruck = 0, 0, 0
        if GRUSS <= f < TANZ:                           # er verneigt sich
            q = math.sin(math.pi * (f - GRUSS) / (TANZ - GRUSS))
            neig, hoch = 4 * q, hoch - 2 * q
        elif TANZ <= f < ZIEHT:
            neig = 3 * wieg
        elif ZIEHT <= f < AHA:                          # er zieht, und es zieht an ihm
            ruck = (f - ZIEHT) % 14
            neig, hoch = 3, 6.4 - (2.6 if ruck > 7 else 0)
        elif f >= TRAURIG:
            hoch = 4.6 - 9 * weich(f, TAUCHT - 6, TAUCHT + 4)
        if hoch > 0.3:
            x, y = hals(bild, A, hoch, neig, ROSA, ROSA_D)
            blick = 1 if f < KOMMT + 18 and (f // 9) % 2 or f > SIEHT - 4 else -1
            traurig = f >= AHA + 6
            kopf(bild, x, y, f, blick, ROSA, traurig=traurig)
            zylinder(bild, x, y - 4, 0)
            if traurig and f < TAUCHT - 4:
                u = f % 14
                bild.setze(x + 2, y - 1 + u // 4, (170, 230, 255))
        # sein eigener Schwanz im Loch nebenan
        if SIEHT - 10 <= f:
            h2 = 5.4 * weich(f, SIEHT - 10, SIEHT + 4)
            n2 = 0
            if TANZ <= f < ZIEHT:
                n2 = 3 * wieg
            elif ZIEHT <= f < AHA:
                h2 = 5.4 + (1.6 if ruck > 7 else 0)
                n2 = -3 if ruck <= 7 else -1
            elif f >= TRAURIG:
                h2 = 5.4 - 8 * weich(f, TRAURIG, TRAURIG + 12)
            if h2 > 0.3:
                x2, y2 = hals(bild, B, h2, n2, ROSA, ROSA_D)
                bild.rechteck(x2 - 1, y2 - 1, 3, 1, ROSA)
                bild.setze(x2, y2 - 2, ROSA)
        if TANZ <= f < ZIEHT:
            for n, (nx, c) in enumerate(((5, (255, 230, 100)), (36, (130, 230, 255)))):
                if (f // 13 + n) % 2:
                    note(bild, nx, 2 + (f // 6) % 2, c)
        elif SIEHT <= f < GRUSS:
            ausruf(bild, 21, 0)
        elif AHA <= f < TRAURIG:
            frage(bild, 20, 0)
    # die Wurmdame und der glückliche Wurm daneben
    if f >= DAME:
        hoch = 6 * weich(f, DAME, DAME + 14)
        eng = weich(f, HERZ - 8, HERZ + 4)
        z = 0.7 * wieg if f >= HERZ else 0
        x, y = hals(bild, C, hoch, -eng + z, LILA, LILA_D, 3.4 * eng)
        kopf(bild, x, y, f, -1, LILA, froh=f >= HERZ, versatz=8)
        schleife(bild, x, y - 4)
        if DAME + 12 <= f < NEBEN - 6:
            herzen(bild, f, DAME + 12, ((37, 5),))
    if f >= NEBEN - 8:                                  # er kommt im Nachbarloch heraus
        x0 = C - 7
        bild.rechteck(x0 - 2, OB, 6, 1, GANG)
        bild.rechteck(x0 - 1, OB + 1, 4, 1, GANG)
        hoch = 6 * weich(f, NEBEN - 6, NEBEN + 8)
        eng = weich(f, HERZ - 8, HERZ + 4)
        z = 0.7 * wieg if f >= HERZ else 0
        if hoch > 0.3:
            x, y = hals(bild, x0, hoch, eng * 0.6 + z, ROSA, ROSA_D, -3.4 * eng)
            kopf(bild, x, y, f, 1, ROSA, froh=f >= HERZ)
            zylinder(bild, x, y - 4)
    if f >= HERZ:
        g = 1 if (f // 9) % 2 else 0                    # zwischen ihnen schlägt ein Herz
        for dx, dy, n in ((-2, 0, 2), (1, 0, 2), (-2, 1, 5), (-1, 2, 3), (0, 3, 1)):
            bild.rechteck(C - 2 + dx, 8 + dy - g, n, 1, (255, 40, 90))
        for t, x, y, c in ((HERZ + 4, 18, 5, (120, 220, 255)), (HERZ + 18, 59, 5, (255, 220, 80)), (HERZ + 28, 8, 5, (255, 120, 200))):
            strahlen(bild, f, t, x, y, ((255, 250, 210), c), 4, HIMMEL, 26)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

"""Im Autoscooter stoßen Bär und Kater lachend zusammen, und bei jedem Rums sprüht über ihnen ein Feuerwerk, nur die kleine Maus wird von niemandem angestoßen und schaut traurig. Da kommen beide von links und rechts zugleich, sie fliegt im hohen Bogen hinaus und landet auf dem Kopf des Bären, und von dort lenkt sie ihn."""
import math

from szene import szene
from _beiwerk import BAER, BAERF, ausruf, herz
from _buehne import weich
from _form import mal
from _gestalten import wurf
from _raffen import gerafft
from _requisiten import KATER, KATERF
from _stell import zu
from _strahlen import strahlen
from _truhe import mausvorn

NAME = "autoscooter"
TITEL = "Die Maus im Autoscooter"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D = (24, 22, 88), (90, 84, 150), (56, 50, 110)
LAMPEN = ((255, 80, 90), (255, 210, 60), (90, 200, 255), (120, 230, 130))
RUMS1, RUMS2, TRAURIG, FAEHRT, KOMMEN, RUMS3, LANDET, FEST, ENDE = 34, 66, 76, 98, 112, 140, 164, 176, 254


def hinten(bild, f, leer):
    for b, g in ((bild, f), (leer, 0)):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, BODEN)
        b.rechteck(0, 15, 64, 1, BODEN_D)
        for k in range(16):                             # Lämpchen an der Decke laufen
            b.rechteck(4 * k + 1, 0, 2, 1, LAMPEN[(k + g // 8) % 4])


def wagen(b, x, breit, farbe, hoch):
    """Wagen mit dickem Gummirand; Unterkante auf Zeile 13."""
    x = round(x)
    l = x - breit // 2
    b.rechteck(l + 1, 14 - hoch, breit - 2, hoch - 1, farbe)
    b.rechteck(l + 1, 14 - hoch, breit - 2, 1, tuple(min(255, c + 70) for c in farbe))
    b.rechteck(l, 12, breit, 2, (30, 26, 54))
    for s in (l + 2, l + breit - 3):
        b.setze(s, 14 - hoch + 1, (255, 245, 160))


def extra(bild, f, leer):
    # Wege: Bär, Kater und Maus
    if f < RUMS1:
        bx, kx = 24 + 6 * weich(f, 12, RUMS1) ** 2, 57 - 13 * weich(f, 12, RUMS1) ** 2
    elif f < RUMS2:
        aus = weich(f, RUMS1, RUMS1 + 14) - weich(f, RUMS1 + 16, RUMS2) ** 2
        bx, kx = 30 - 6 * aus, 44 + 12 * aus
    elif f < KOMMEN:
        p = weich(f, RUMS2, RUMS2 + 14)
        bx, kx = 30 - 6 * p + 30 * weich(f, RUMS2 + 14, FAEHRT), 44 + 32 * weich(f, RUMS2, RUMS2 + 24)
        bx = min(55, bx)
        if f > FAEHRT:
            kx = -10
    elif f < RUMS3:
        p = weich(f, KOMMEN, RUMS3) ** 2
        bx, kx = 55 - 12.5 * p, -10 + 31 * p
    else:
        aus = weich(f, RUMS3, RUMS3 + 14)
        bx, kx = 42.5 + 5 * aus, 21 - 9 * aus
        if f > FEST:                                    # der Bär fährt, wohin die Maus lenkt
            bx += 5 * math.sin((f - FEST) * 0.09)
            kx += 2 * math.sin((f - FEST) * 0.13)
    mx = 6 + 26 * weich(f, FAEHRT, KOMMEN + 6)
    wx = mx if f < RUMS3 else 32 - 5 * weich(f, RUMS3, RUMS3 + 20)
    rums = any(t <= f < t + 8 for t in (RUMS1, RUMS2, RUMS3))
    froh = f >= FEST
    # Stangen zur Decke, oben sprühen Funken
    for x, y in ((bx + 5, 5), (kx - 5, 5), (wx + 3, 8)):
        bild.rechteck(round(x), 1, 1, y + 5, (120, 120, 180))
        if (f // 3 + round(x)) % 5 == 0:
            bild.setze(round(x) - 1, 1, (255, 255, 190))
            bild.setze(round(x) + 1, 2, (255, 255, 190))
    for n, (t, x, y) in enumerate(((RUMS1, 37, 5), (RUMS2, 37, 5), (RUMS3, 32, 5), (FEST + 6, 29, 5), (FEST + 30, 32, 5), (FEST + 54, 29, 5))):
        strahlen(bild, f, t, x, y, ((255, 250, 210), ((255, 90, 120), (110, 230, 140), (110, 180, 255), (255, 200, 60))[n % 4]), 4, WAND, 20)
    # Kater im blauen Wagen
    ky = 9 - (1 if rums and (f // 2) % 2 else 0)
    z = list(KATER)
    if zu(f, 50, 9) or froh and (f // 9) % 2 or rums:
        z[3] = "ooooooo"
    mal(bild, kx + 0.5, ky, z, KATERF)
    wagen(bild, kx, 13, (50, 120, 255), 4)
    # Bär im roten Wagen
    by = 9 - (1 if rums and (f // 2) % 2 else 0)
    z = list(BAER[:6])
    if zu(f, 50, 20) or froh and (f // 9) % 2 or rums:
        z[2] = "bbnbbbbnbb"
    if not TRAURIG < f < RUMS3:
        z[5] = ".bbbkkbbb."
    mal(bild, bx, by, z, BAERF)
    wagen(bild, bx, 13, (235, 40, 60), 4)
    # die Maus im kleinen gelben Wagen
    if f < RUMS3:
        traurig = RUMS1 + 8 < f < FAEHRT
        mausvorn(bild, mx, 11, f, schreck=f > RUMS3 - 14)
        if traurig:
            u = f % 20
            if u < 12:
                bild.setze(mx - 2, 10 + u // 4, (130, 210, 255))
    elif f < LANDET:
        x, y = wurf((f - RUMS3) / (LANDET - RUMS3), 32, 10, bx, 4, 2)
        mausvorn(bild, x, max(4, y), f, schreck=True)
    else:
        mausvorn(bild, bx - 0.5, 4, f, froh=froh)
        if froh:                                        # sie zieht an seinen Ohren wie an einem Lenkrad
            s = 1 if math.cos((f - FEST) * 0.09) > 0 else -1
            bild.setze(bx + 3 * s, 3, (255, 150, 180))
    wagen(bild, wx, 9, (250, 190, 30), 3)
    if KOMMEN + 8 <= f < RUMS3:
        ausruf(bild, 32, 2)
    if froh:
        herz(bild, 60, 2 + (f // 10) % 2) if bx < 50 else None


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 196)

"""Bei jedem Knall zuckt der große Hund zusammen und zittert. Da klettert die winzige Maus auf seinen Kopf und klappt ihm erst das linke Schlappohr herunter und dann das rechte und hält sie fest. Nun ist es ganz leise, er macht vorsichtig die Augen auf, und die beiden schauen zusammen das bunte Feuerwerk an."""
import math

from szene import szene
from _brotdose import himmelsfeuer
from _gestalten import maus
from _form import mal
from _kramkiste import winternacht
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import herzchen
from _stell import zu

NAME = "maus_troestet_den_hund"
TITEL = "Ohren zu, es knallt"
MODELL = "Opus 5.6"

HIMMEL = (14, 22, 84)
FELL, HELL, OHR, OHR_I, DUNKEL = (232, 178, 110), (255, 236, 206), (176, 92, 54), (236, 150, 130), (30, 16, 40)
M = 32
KOMMT, SPRUNG, OBEN, LINKS, RECHTS, HAELT, MUTIG, ENDE = 74, 96, 110, 122, 142, 154, 176, 276
FEUER = ((16, 9, 5, 5, (255, 90, 120)), (48, 55, 5, 5, (255, 214, 60)), (84, 56, 5, 5, (110, 220, 255)), (160, 8, 5, 5, (130, 240, 130)), (184, 58, 5, 4, (255, 130, 220)), (204, 8, 5, 5, (255, 214, 60)), (222, 58, 5, 4, (255, 150, 60)), (240, 9, 5, 5, (110, 220, 255)))


def hund(b, dx, f, ohren, augen, froh):
    """Großer Hund von vorn: Kopf 19 breit, Zeile 5 bis 13; ohren = (links, rechts) von 0 (steht vor Schreck ab) bis 1 (liegt an)."""
    x = M + dx
    for y, h in ((5, 6), (6, 8), (7, 9), (8, 9), (9, 9), (10, 9), (11, 9), (12, 8), (13, 7)):
        b.rechteck(x - h, y, 2 * h + 1, 1, FELL)
    for y, h in ((9, 3), (10, 4), (11, 4), (12, 4), (13, 3)):
        b.rechteck(x - h, y, 2 * h + 1, 1, HELL)
    for s, o in zip((-1, 1), ohren):
        ex = x + s * 5
        if augen == "auf" and not zu(f, 54, 20):        # Augen
            b.rechteck(ex - 1, 7, 2, 3, DUNKEL)
            b.setze(ex - 1, 7, (255, 255, 255))
        elif augen == "halb":
            b.rechteck(ex - 1, 8, 2, 2, DUNKEL)
        elif augen == "froh":
            b.rechteck(ex - 1, 7, 2, 1, DUNKEL)
            b.setze(ex - 2, 8, DUNKEL)
            b.setze(ex + 1, 8, DUNKEL)
        else:                                           # fest zugekniffen
            b.rechteck(ex - 1, 8, 3, 1, DUNKEL)
            b.setze(ex - s, 7, DUNKEL)
        if o < 0.5:                                     # das Ohr steht zur Seite ab, man sieht hinein
            for k, (o0, h) in enumerate(((5, 4), (4, 5), (3, 6), (2, 6), (1, 6), (1, 5), (2, 3))):
                b.rechteck(x + s * (8 + k), o0, 1, h, OHR)
                if 1 < k < 6:
                    b.rechteck(x + s * (8 + k), o0 + 2, 1, h - 3, OHR_I)
        else:                                           # es liegt an der Backe
            for y, w in ((5, 3), (6, 4), (7, 4), (8, 4), (9, 4), (10, 4), (11, 3)):
                b.rechteck(x + s * 9 - (w - 1 if s < 0 else 0), y, w, 1, OHR)
    b.rechteck(x - 1, 9, 3, 1, DUNKEL)
    b.setze(x, 10, DUNKEL)
    if froh:
        b.rechteck(x - 2, 11, 5, 1, DUNKEL)
        b.rechteck(x - 1, 12, 3, 1, (255, 110, 140))
    else:
        zick = (f // 3) % 2 if augen == "fest" else 0   # vor Angst schlottert der Mund
        for k in range(-2, 3):
            b.setze(x + k, 12 - (k + zick) % 2 * (augen == "fest"), DUNKEL)


def extra(bild, f, leer):
    winternacht(bild, leer, ((2, 11), (62, 12)), HIMMEL)
    himmelsfeuer(bild, f, FEUER, HIMMEL)
    bang = f < HAELT
    schreck = any(t + 2 <= f < t + 24 for t, *_ in FEUER) and bang
    zittert = (f // 2) % 2 if schreck else 0
    ohren = (1 if f >= LINKS + 6 else 0, 1 if f >= RECHTS + 6 else 0)
    augen = "auf" if f < 18 else "fest" if f < HAELT + 10 else "halb" if f < MUTIG else "froh" if (f // 16) % 3 == 2 else "auf"
    hund(bild, zittert, f, ohren, augen, f >= MUTIG)
    if schreck:                                         # Zitterstriche
        for s in (-1, 1):
            bild.rechteck(M + s * (15 + zittert), 8, 1, 2, (150, 200, 255))
            bild.rechteck(M + s * (15 + zittert), 11, 1, 2, (150, 200, 255))
    # die winzige Maus klettert hinauf und klappt ihm die Ohren herunter
    if f >= KOMMT:
        halten = f >= HAELT
        links = False
        if f < SPRUNG:
            x, y = wegpunkt(f, ((KOMMT, -6), (SPRUNG, 13))), 13 - (f // 3) % 2
        elif f < OBEN:
            p = (f - SPRUNG) / (OBEN - SPRUNG)
            x, y = 13 + (M - 13) * p ** 1.5, max(4, round(13 - 9 * p ** 0.6 - 3 * math.sin(math.pi * p)))
        else:
            x = wegpunkt(f, ((OBEN, M), (LINKS, M - 6), (LINKS + 8, M - 6), (RECHTS, M + 6), (RECHTS + 8, M + 6), (HAELT + 4, M)))
            y = 4
            links = OBEN <= f < LINKS + 8 or HAELT - 4 <= f < HAELT + 4
            if LINKS <= f < LINKS + 6 or RECHTS <= f < RECHTS + 6:
                y = 3 + (f // 2) % 2
        if halten:                                      # von vorn: sie hält beide Ohren mit ausgestreckten Armen fest
            z = ["..aa..aa..", "..abbbba..", "..bkbbkb..", "..bbnnbb..", "bbbssssbbb"]
            if zu(f, 44, 8):
                z[2] = "..bbbbbb.."
            mal(bild, M + 0.5, 4, z, {"a": (255, 120, 160), "b": (206, 210, 232), "k": (18, 12, 34), "n": (255, 120, 160), "s": (255, 214, 60)})
        else:
            maus(bild, x, y, f, links=links, schal=(255, 214, 60))
    if MUTIG + 14 <= f:
        herzchen(bild, 48, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 208)

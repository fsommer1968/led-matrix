"""Der Bär hat eine rote Zipfelmütze, und ihr Zipfel ist so lang, dass er hinter ihm durch den Schnee schleift. Hase und Maus haben keine und zittern im Schneegestöber. Da legt er ihnen den langen Zipfel über die Köpfe, erst dem Hasen und dann der Maus, und nun haben alle drei zusammen eine einzige warme Mütze."""
from szene import szene
from _form import strich
from _gestalten import huepft
from _knopfdose import mausvorne, sitzbaer
from _kramkiste import winternacht
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import herzchen
from _spielkiste import haeschen

NAME = "eine_muetze_fuer_drei"
TITEL = "Eine Mütze für drei"
MODELL = "Opus 5.6"

HIMMEL = (30, 50, 140)
ROT, ROT_D, WEISS = (236, 40, 62), (176, 20, 52), (255, 255, 255)
HEBT, OBEN, HASE_DRIN, MAUS_DRIN, WARM, ENDE = 48, 70, 126, 154, 176, 268
BX, HX, MXX = 10, 28, 45                                # Plätze am Schluss
BODEN = ((15, 2), (19, 5), (21, 9), (24, 12), (28, 12), (32, 12), (36, 12), (39, 12))
HOCH = ((15, 2), (19, 2), (23, 2), (27, 2), (31, 2), (35, 1), (39, 1), (42, 1))
HASE = ((15, 2), (19, 4), (24, 5), (28, 5), (33, 5), (38, 3), (45, 2), (51, 4))
ALLE = ((15, 2), (19, 4), (24, 5), (28, 5), (33, 6), (38, 6), (45, 5), (52, 8))


def zwischen(a, b, p):
    return [(x0 + (x1 - x0) * p, y0 + (y1 - y0) * p) for (x0, y0), (x1, y1) in zip(a, b)]


def haube(b, x, breit):
    """Das Stück Mütze auf einem Kopf: roter Buckel mit weißem Rand auf Zeile 8."""
    h = breit // 2
    b.rechteck(x - h + 1, 5, breit - 2, 1, ROT)
    b.rechteck(x - h, 6, breit, 2, ROT)
    b.rechteck(x - h, 8, breit, 1, WEISS)


def extra(bild, f, leer):
    winternacht(bild, leer, (), HIMMEL)
    for k in range(9):                                  # es schneit
        bild.setze((k * 23 + f // 2) % 66 - 1, (k * 7 + f * 0.45) % 16 - 1, (214, 226, 255))
    warm = f >= WARM
    # Hase und Maus kommen unter den hochgehaltenen Zipfel
    hx = wegpunkt(f, ((OBEN + 4, 48), (OBEN + 34, HX)))
    mx = wegpunkt(f, ((OBEN + 10, 58), (OBEN + 40, MXX)))
    zittert = lambda da, v: (f // 2 + v) % 2 if f < da else 0
    geht_h, geht_m = OBEN + 4 <= f < OBEN + 34, OBEN + 10 <= f < OBEN + 40
    haeschen(bild, hx + zittert(OBEN + 4, 0), 13 - ((f // 3) % 2 if geht_h else 0), f, froh=warm)
    mausvorne(bild, mx + zittert(OBEN + 10, 1), 13 - ((f // 3) % 2 if geht_m else 0), f, froh=warm)
    sitzbaer(bild, BX, 13, f, blick=1 if f < WARM else 0, augen="froh" if warm else "auf", mund="froh" if warm else "zu")
    # die Mütze: Rand auf dem Kopf vom Bären, dann der lange Zipfel
    if f < HEBT:
        weg = list(BODEN)
    elif f < OBEN:
        weg = zwischen(BODEN, HOCH, wegpunkt(f, ((HEBT, 0), (OBEN, 1))))
    elif f < HASE_DRIN:
        weg = zwischen(HOCH, HASE, wegpunkt(f, ((HASE_DRIN - 14, 0), (HASE_DRIN, 1))))
    else:
        weg = zwischen(HASE, ALLE, wegpunkt(f, ((MAUS_DRIN - 14, 0), (MAUS_DRIN, 1))))
    strich(bild, [(x, y + 1) for x, y in weg], ROT_D, 2)
    strich(bild, weg, ROT, 2)
    bild.rechteck(BX - 4, 0, 9, 1, ROT)
    bild.rechteck(BX - 5, 1, 11, 2, ROT)
    bild.rechteck(BX - 6, 3, 12, 1, WEISS)
    if f >= HASE_DRIN:
        haube(bild, HX, 9)
    if f >= MAUS_DRIN:
        haube(bild, MXX, 9)
    ex, ey = weg[-1]
    bild.rechteck(round(ex), round(ey) - 1, 3, 4, WEISS)
    bild.rechteck(round(ex) - 1, round(ey), 5, 2, WEISS)
    if warm:
        herzchen(bild, 59, 5 - huepft(f, 1, 12))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)

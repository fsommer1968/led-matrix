"""Im Park steht eine lange verschneite Bank, und die Maus setzt sich darauf, dann kommt das Küken und dann der Hase. Da macht die Bank am einen Ende zwei Augen auf und wedelt am anderen mit dem Schwanz, denn sie ist ein sehr langer Dackel, und er spaziert mit allen dreien auf dem Rücken davon."""
from szene import szene
from _fundgrube import kueken
from _gestalten import huepft, maus, wurf
from _kramkiste import winternacht
from _raffen import gerafft
from _setzkasten import SCHNEE
from _spielkiste import haeschen
from _stell import zu

NAME = "bank_hat_vier_beine"
TITEL = "Die Bank hat vier Beine"
MODELL = "Opus 5.6"

HIMMEL, WEISS = (28, 48, 136), (252, 253, 255)
FELL, FELL_D, OHR, K = (222, 130, 58), (168, 88, 40), (140, 66, 34), (24, 14, 34)
X0, LANG = 9, 33                                        # linkes Ende und Länge der Bank
WACH, GEHT, ENDE = 158, 204, 302
#        wer, Platz auf der Bank, kommt
GAESTE = (("maus", 35, 16), ("kueken", 25, 60), ("hase", 14, 100))


def bank(b, x0, f):
    """Erst eine lange verschneite Bank, dann ein langer Dackel; x0 = linkes Ende."""
    x0 = round(x0)
    geht = f >= GEHT
    for k, dx in enumerate((1, 5, LANG - 7, LANG - 3)):
        v = (f // 4 + k) % 2 if geht else 0
        b.rechteck(x0 + dx + v, 12, 2, 2, FELL_D)
    b.rechteck(x0, 9, LANG, 3, FELL)
    b.rechteck(x0, 10, LANG, 1, FELL_D if f < WACH + 14 else FELL)
    b.rechteck(x0, 11, LANG, 1, FELL_D if f >= WACH + 14 else FELL)
    b.rechteck(x0 - (f < WACH), 8, LANG + 2 * (f < WACH), 1, WEISS)
    if f >= WACH:                                       # der Schwanz kommt hoch und wedelt
        hoch = min(4, (f - WACH) // 4)
        w = (f // 4) % 2 if f >= WACH + 16 else 0
        for k in range(hoch):
            b.rechteck(x0 - 1 - k // 2 - (w if k > 1 else 0), 9 - k, 2, 1, FELL)
    # rechts ein Schneehäufchen, darunter der Kopf
    kx = x0 + LANG
    p = min(1, max(0, (f - WACH - 6) / 14))
    ruck = (f // 2) % 2 if WACH - 14 <= f < WACH + 14 else 0
    if p > 0:
        h = 5
        b.rechteck(kx - 1, h + 1, 8, 6, FELL)           # Kopf
        b.rechteck(kx + 7, h + 4, 4, 3, FELL)           # Schnauze
        b.rechteck(kx + 9, h + 4, 2, 1, K)
        b.rechteck(kx - 1, h + 2, 3, 6, OHR)            # Schlappohr
        if zu(f, 52, 12) or f >= GEHT and (f // 10) % 2:
            b.rechteck(kx + 4, h + 3, 2, 1, K)
        else:
            b.rechteck(kx + 3, h + 2, 3, 2, WEISS)
            b.rechteck(kx + (4 if f < GEHT else 5), h + 2, 1, 2, K)
        if f >= WACH + 24:
            b.rechteck(kx + 7, h + 6, 3, 1, (200, 60, 70))
    if p < 1:
        hoch = round(8 * (1 - p))
        for k in range(hoch):
            w = (6, 6, 6, 6, 5, 5, 4, 2)[k]
            b.rechteck(kx + 5 - w + ruck, 13 - k, 2 * w, 1, WEISS if k >= hoch - 1 else SCHNEE)
        if p > 0:
            for k in range(6):
                u = (f + 3 * k) % 12
                b.rechteck(round(kx + 11 + 0.5 * u), round(6 + 0.6 * u), 2, 1, WEISS)


def gast(b, wer, x, y, f, links, froh):
    if wer == "maus":
        maus(b, x, y, f, links=links, schal=(255, 90, 160))
    elif wer == "kueken":
        kueken(b, x, y, f, links=links)
    else:
        haeschen(b, x, y, f, froh=froh)


def extra(bild, f, leer):
    winternacht(bild, leer, ((3, 2), (48, 1), (59, 4)), HIMMEL)
    x0 = X0 + max(0, f - GEHT) * 0.56
    bank(bild, x0, f)
    schub = round(x0) - X0
    for wer, platz, t in GAESTE:
        auf = t + 14
        if f < t:
            continue
        if f < auf:                                     # kommt von links gelaufen
            gast(bild, wer, -5 + 9 * (f - t) / 14, 13 - (f // 3) % 2, f, False, False)
        elif f < auf + 10:                              # springt hinauf
            x, y = wurf((f - auf) / 10, 4, 13, X0 + 5, 7, 0.4 if wer == "hase" else 1)
            gast(bild, wer, x, y, f, False, False)
        else:
            weg = max(1, (platz - X0 - 5) / 0.55)
            p = min(1, (f - auf - 10) / weg)
            x = X0 + 5 + (platz - X0 - 5) * p
            hop = (f // 3) % 2 if p < 1 and wer != "hase" else 0
            schreck = huepft(f - WACH - 10, 2, 10) if WACH + 10 <= f < WACH + 20 and wer != "hase" else 0
            gast(bild, wer, x + schub, 7 - hop - schreck, f, False, f >= GEHT)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)

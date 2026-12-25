"""Die Maus malt mit ihrem Leuchtstab eine 3 in die dunkle Luft und dann eine 2 und eine 1. Zuletzt kommt die große Null, und da malt sie ihr noch zwei Augen und einen Mund hinein. Die Null lacht, wird rund und ist der Mond, und ringsum platzt das Feuerwerk."""
import math

from szene import szene
from _brotdose import himmelsfeuer
from _form import anteil, oval, strich
from _gestalten import huepft, maus
from _kramkiste import abgetastet, winternacht
from _krimskrams import wegpunkt
from _raffen import gerafft
from _stell import mischen, zu

NAME = "null_bekommt_ein_gesicht"
TITEL = "Die Null bekommt ein Gesicht"
MODELL = "Opus 5.6"

NACHT, LICHT, SPITZE = (14, 22, 84), (110, 236, 255), (255, 255, 255)
MOND, KRATER, DUNKEL, ROSA = (255, 236, 164), (226, 196, 120), (70, 36, 70), (226, 70, 100)
CX, CY = 38, 6                                          # Mitte der gemalten Zeichen
DREI = [(34, 2), (36, 0), (40, 0), (42, 2), (42, 4), (39, 6), (42, 8), (42, 10), (40, 12), (36, 12), (34, 10)]
ZWEI = [(34, 2), (36, 0), (40, 0), (42, 2), (42, 4), (34, 12), (43, 12)]
EINS = [(35, 3), (38, 0), (38, 12)]
NULL = [(38, 0), (41, 0), (43, 2), (43, 10), (41, 12), (36, 12), (34, 10), (34, 2), (36, 0), (38, 0)]
N = 50
MALT = ((14, 22, DREI), (52, 22, ZWEI), (90, 16, EINS), (122, 26, NULL))
AUGEN, MUND, LEBT, STEIGT, OBEN, FEUER, ENDE = 172, 184, 202, 222, 246, 240, 310
ORTE = [abgetastet(p, N + 1) for _, _, p in MALT]


def stabspitze(f):
    """Ort, an dem gerade gemalt wird, oder nichts."""
    for (t, d, _), orte in zip(MALT, ORTE):
        if t - 6 <= f < t:
            return orte[0]
        if t <= f < t + d:
            return orte[round(N * (f - t) / d)]
    if AUGEN <= f < AUGEN + 5:
        return (CX - 1, CY - 1)
    if AUGEN + 5 <= f < AUGEN + 10:
        return (CX + 2, CY - 1)
    if MUND <= f < MUND + 12:
        return (CX - 2 + 4 * (f - MUND) / 11, CY + 2)
    return None


def extra(bild, f, leer):
    winternacht(bild, leer, ((5, 2), (24, 1), (61, 9)))
    # die Ziffern verblassen, bevor die nächste kommt
    for k, ((t, d, _), orte) in enumerate(zip(MALT, ORTE)):
        ende = MALT[k + 1][0] - 4 if k < 3 else LEBT
        if t <= f < ende:
            n = round(N * anteil(f, t, t + d))
            hell = 1 if f < ende - 6 else 0.6 if f < ende - 3 else 0.3
            strich(bild, orte[:n + 1], mischen(NACHT, LICHT, hell), 2)
    # die Null bekommt Augen und Mund und wird zum Mond
    mx, my = round(wegpunkt(f, ((STEIGT, CX), (OBEN, 32)))), CY + (0 if f < STEIGT else round(0.8 * math.sin((f - STEIGT) / 11)))
    if f >= AUGEN:
        voll = anteil(f, LEBT - 4, LEBT + 12)            # die Null füllt sich und wird rund
        gx = mx + (0.5 if f < STEIGT else 0)
        if voll > 0:
            rx, ry = 4.9 + 0.8 * voll, 6.2 - 0.5 * voll
            oval(bild, gx if voll < 1 else mx, my + 0.4 * (1 - voll), rx, ry, mischen(NACHT, MOND, 0.4 + 0.6 * voll))
            if voll >= 1:
                for dx, dy in ((4, -2), (3, 4), (-4, 2), (0, -5)):
                    bild.setze(mx + dx, my + dy, KRATER)
        c = DUNKEL if voll >= 0.4 else LICHT
        lid = f >= LEBT + 8 and (zu(f, 48, 20) or f > FEUER + 20 and (f // 10) % 2)
        weit = 2 if voll >= 1 else 1
        for k, s in enumerate((-1, 1)):
            if f >= AUGEN + 5 * k:
                ax = round(mx) + (weit * s if voll >= 1 else (0 if s < 0 else 2))
                if lid:
                    bild.rechteck(ax - (s < 0), round(my) - 1, 2, 1, c)
                else:
                    bild.rechteck(ax - (0 if voll >= 1 else 1) * (s < 0), round(my) - 2, 1, 2, c)
        if f >= MUND:
            p = anteil(f, MUND, MUND + 11)
            cm = ROSA if voll >= 0.4 else LICHT
            bogen = ((-3, 1), (-2, 2), (-1, 3), (0, 3), (1, 3), (2, 2), (3, 1)) if voll >= 1 else ((-1, 1), (0, 2), (1, 2), (2, 1))
            for k, (dx, dy) in enumerate(bogen):
                if p * (len(bogen) - 0.5) >= k:
                    bild.setze(round(mx) + dx, round(my) + dy, cm)
    # die Maus mit dem Leuchtstab
    froh = f >= LEBT
    hop = huepft(f, 2, 9) if froh else 0
    mausx = 17
    maus(bild, mausx, 13 - hop, f, schal=(255, 90, 120))
    ort = stabspitze(f)
    tx, ty = (22, 6) if ort is None else (21 + (ort[0] - CX) * 0.35, 5 + (ort[1] - CY) * 0.35)
    if froh:
        ty -= hop - 1
    strich(bild, [(mausx + 3, 10 - hop), (tx, ty + 1)], (190, 150, 240))
    bild.rechteck(round(tx), round(ty), 2, 2, SPITZE if ort and (f // 2) % 2 else LICHT)
    if ort:                                             # dort, wo gemalt wird, funkelt es
        x, y = round(ort[0]), round(ort[1])
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)) if (f // 2) % 2 else ((0, 0), (1, 1), (-1, -1), (1, -1), (-1, 1)):
            bild.setze(x + dx, y + dy, SPITZE)
    himmelsfeuer(bild, f, ((FEUER, 55, 5, 5, (255, 90, 120)), (FEUER + 12, 8, 5, 4, (255, 214, 60)), (FEUER + 28, 54, 6, 5, (130, 240, 130)),
                           (FEUER + 40, 9, 6, 4, (255, 130, 220))), NACHT)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 212)

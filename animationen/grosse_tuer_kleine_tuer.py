"""In der Wand sind zwei Türchen, ein riesiges und ein winziges, und die Maus steht dazwischen. Das riesige rumpelt so gewaltig, dass sie sich fürchtet, doch heraus kommt nur ein winziges Küken. Da rumpelt auch das winzige, ein langer Rüssel schiebt sich heraus, und plopp, steht der große Elefant da."""
import math

from szene import szene
from _beiwerk import ausruf
from _fundgrube import kueken
from _fundus import elefant
from _gestalten import huepft, maus
from _krimskrams import puffchen, wegpunkt
from _raffen import gerafft
from _setzkasten import herzchen
from _stell import zimmer
from _tiere import ELEFANTF
from _form import strich
from _wundertuete import verkleinert

NAME = "grosse_tuer_kleine_tuer"
TITEL = "Großes Türchen, kleines Türchen"
MODELL = "Opus 5.6"

WAND, ROT, GOLD, INNEN = (60, 52, 128), (214, 40, 66), (255, 196, 80), (22, 14, 50)
RUMPEL1, AUF1, KUEKEN, LACHT, RUMPEL2, AUF2, RUESSEL, PLOPP, FROH, ENDE = 18, 50, 58, 82, 104, 132, 138, 168, 190, 246
EX = 47


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (176, 116, 80), (110, 70, 62))


def tuer(b, x0, x1, y0, auf, dx=0):
    """Türchen mit goldenem Rahmen; auf 0 bis 1: der Flügel schwenkt nach links weg."""
    x0, x1, dx = x0 + dx, x1 + dx, 0
    b.rechteck(x0 - 1, y0 - 1, x1 - x0 + 3, 15 - y0, GOLD)
    b.rechteck(x0, y0, x1 - x0 + 1, 14 - y0, INNEN)
    breit = round((x1 - x0 + 1) * (1 - 0.85 * auf))
    b.rechteck(x0 + dx, y0, breit, 14 - y0, ROT)
    if auf < 0.5:
        b.rechteck(x0 + dx + breit - 3 if breit > 6 else x0 + dx + breit - 2, (y0 + 13) // 2, 1, 2 if y0 < 5 else 1, GOLD)


def extra(bild, f, leer):
    wackelt = lambda a, e: (1 if (f // 2) % 2 else -1) if a <= f < e and ((f - a) % 16 < 10) else 0
    w1, w2 = wackelt(RUMPEL1, AUF1), wackelt(RUMPEL2, AUF2)
    tuer(bild, 3, 16, 2, min(1, max(0, (f - AUF1) / 8)), w1)
    tuer(bild, 56, 60, 9, min(1, max(0, (f - AUF2) / 6)), w2)
    if w1:                                              # es rumpelt: Striche neben der Tür
        for y in (3, 7, 11):
            bild.rechteck(19, y, 2 + (f // 3) % 2, 1, (255, 236, 160))
    if w2:
        for y in (9, 11):
            bild.rechteck(52, y, 2, 1, (255, 236, 160))
    # das Küken
    if f >= KUEKEN:
        kx = wegpunkt(f, ((KUEKEN, 9), (LACHT, 22)))
        kueken(bild, kx, 13 - (huepft(f, 2, 8) if f >= FROH else (f // 3) % 2 if f < LACHT else 0), f, links=False)
    # erst der Rüssel, dann der ganze Elefant
    if RUESSEL <= f < PLOPP:
        lang = 12 * min(1, (f - RUESSEL) / 14)
        punkte = [(57 - q, 11 + 1.2 * math.sin(q * 0.5 + f * 0.35)) for q in range(round(lang) + 1)]
        strich(bild, punkte, ELEFANTF["b"], 2)
    if f >= PLOPP:
        p = min(1, 0.4 + 0.6 * (f - PLOPP) / 7)
        froh = f >= FROH
        hoch = -math.pi * 0.12 * math.sin((f - FROH) / 7) if froh else 0
        r = ((0, 0), (3, -1 + hoch), (5, -4 + hoch * 2), (7, -5 + hoch * 3)) if froh else ((0, 0), (2, 2), (3, 5), (5, 6))
        ex = EX + 4 * (1 - p)
        verkleinert(bild, lambda e, x, y: elefant(e, x, y, f, r, links=True, froh=froh), ex, 13, p)
        puffchen(bild, 52, 9, f - PLOPP, (255, 255, 255), 8)
    # die Maus dreht sich hin und her
    froh = f >= FROH
    mx = wegpunkt(f, ((RUMPEL1, 33), (RUMPEL1 + 16, 40), (AUF1 + 20, 40), (LACHT, 33), (RUMPEL2 + 6, 33), (RUMPEL2 + 20, 30), (PLOPP, 30), (PLOPP + 8, 29)))
    links = f < RUMPEL2 + 4
    bang = RUMPEL1 + 8 <= f < AUF1 + 8
    hop = huepft(f, 2, 8) if LACHT <= f < RUMPEL2 or froh else huepft(f, 3, 9) if PLOPP <= f < PLOPP + 10 else 0
    maus(bild, mx + ((f // 2) % 2 if bang else 0), 13 - hop, f, links=links, schal=(90, 220, 255))
    if RUMPEL1 + 10 <= f < AUF1 + 6:
        ausruf(bild, 40, 2)
    if RUESSEL + 6 <= f < PLOPP:
        ausruf(bild, 31, 2)
    if froh:
        herzchen(bild, 28, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)

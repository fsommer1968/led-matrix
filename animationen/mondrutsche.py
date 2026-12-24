"""Die Maus klettert eine endlose Leiter hinauf, an der Wolke vorbei und am Mond, bis es nicht mehr höher geht. Und wozu das alles? Oben beginnt die längste Rutsche der Welt, sie saust im Zickzack am Mond und an der Wolke vorbei hinunter und landet mitten in einem großen rosa Pudding, und Hase und Bär freuen sich mit."""
import math

from szene import szene
from _allerlei import wolke
from _beiwerk import frage
from _figurinen import zittern
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _sammelsurium import baerchen, mond
from _schwenk import Blick, flaeche
from _setzkasten import SCHATTEN, SCHNEE, herzchen, sternenfeld
from _spielkiste import haeschen
from _wunderkiste import spritzer

NAME = "mondrutsche"
TITEL = "Die längste Rutsche der Welt"
MODELL = "Opus 5.6"

HIMMEL = (16, 26, 96)
TIEF = 78                                               # Bodenzeile der hohen Bühne
OBEN_Y = 9                                              # so hoch oben ist die Plattform
LX = 7                                                  # die Leiter
# der Weg der Rutsche auf der hohen Bühne, im Zickzack
BAHN = ((13, 9), (55, 24), (22, 40), (55, 56), (32, 71))
KLETTERT, OBEN, LOS, PLUMPS, FROH, ENDE = 20, 92, 112, 176, 190, 256
STERNE = sternenfeld(16, 1, 62, 61)
PUDDING, PUDDING_H, TELLER = (255, 150, 180), (255, 215, 228), (150, 210, 255)
GELB, ROT = (255, 206, 70), (255, 90, 110)
PX = 26                                                 # Mitte des Puddings


def hinten(bild, f, leer):
    flaeche(leer, HIMMEL)
    flaeche(bild, HIMMEL)


def rutschort(p):
    """Ort auf der Rutsche, p von 0 bis 1, nach der Länge verteilt."""
    laengen = [math.hypot(c - a, d - b) for (a, b), (c, d) in zip(BAHN, BAHN[1:])]
    weg = p * sum(laengen)
    for (a, b), (c, d), n in zip(BAHN, BAHN[1:], laengen):
        if weg <= n:
            return a + (c - a) * weg / n, b + (d - b) * weg / n, c > a
        weg -= n
    return BAHN[-1][0], BAHN[-1][1], False


def mausort(f):
    """Ort der Maus auf der hohen Bühne: Mitte, Fußzeile, schaut nach links?"""
    if f < KLETTERT:
        return wegpunkt(f, ((2, 15), (KLETTERT - 4, LX))), TIEF - 1, True
    if f < OBEN:
        return LX, TIEF - 1 - (TIEF - 1 - OBEN_Y) * (f - KLETTERT) / (OBEN - KLETTERT), False
    if f < LOS:
        return wegpunkt(f, ((OBEN, LX), (LOS - 8, 12))), OBEN_Y, False
    if f < PLUMPS:
        u = (f - LOS) / (PLUMPS - LOS)
        x, y, rechts = rutschort(min(1, u ** 1.15))
        return x, y - 1, not rechts
    return PX, TIEF - 4, False


def extra(bild, f, leer):
    mx, my, links = mausort(f)
    mitte = 8.5 if f < OBEN else 8.5 - 2 * min(1, (f - OBEN) / 20) if f < LOS else 6.5
    b = Blick(bild, 0, max(0, min(TIEF - 14, round(my - mitte))))
    for x, y in STERNE:
        if x > 12:
            b.setze(x, y, (170, 184, 245))
    b.rechteck(0, TIEF, 64, 1, SCHNEE)
    b.rechteck(0, TIEF + 1, 64, 2, SCHATTEN)
    mond(b, 28, 27, 4.3, f, blick=1 if mx > 30 else -1, mund="froh")
    wolke(b, 52, 40, f, links=True)
    for y in range(OBEN_Y + 1, TIEF):                   # die Leiter
        for s in (-2, 2):
            b.setze(LX + s, y, (214, 150, 90))
        if y % 3 == 0:
            b.rechteck(LX - 1, y, 3, 1, (170, 110, 66))
    b.rechteck(LX - 3, OBEN_Y + 1, 9, 1, ROT)
    for (x0, y0), (x1, y1) in zip(BAHN, BAHN[1:]):      # die Rutsche, zwei Zeilen dick
        s = 1 if x1 > x0 else -1
        for x in range(x0, x1 + s, s):
            y = round(y0 + (y1 - y0) * (x - x0) / (x1 - x0))
            b.setze(x, y + 1, GELB)
            b.setze(x, y, GELB if (x // 4) % 2 else ROT)
    # unten warten der Pudding, der Hase und der Bär
    froh = f >= FROH
    haeschen(b, 45, TIEF - 1 - (huepft(f, 2, 10) if froh else 0), f, froh=froh)
    baerchen(b, 57, TIEF - 1 - (huepft(f + 4, 2, 10) if froh else 0), f, froh=froh)
    if f >= PLUMPS:
        maus(b, mx, my - (huepft(f, 1, 9) if froh else 0), f, schal=(90, 230, 140), zu_=froh and (f // 9) % 2 == 0)
    b.rechteck(PX - 9, TIEF - 1, 19, 1, TELLER)
    b.rechteck(PX - 7, TIEF - 4, 15, 3, PUDDING)
    b.rechteck(PX - 6, TIEF - 5, 13 if f < PLUMPS else 3, 1, PUDDING_H)
    if f >= PLUMPS:
        b.rechteck(PX + 4, TIEF - 5, 3, 1, PUDDING_H)
        spritzer(b, PX, TIEF - 7, f - PLUMPS, PUDDING, 9, 2.4, 14)
    else:
        maus(b, mx, my - (1 if KLETTERT <= f < OBEN and (f // 4) % 2 else 0) + (zittern(f) if LOS - 6 <= f < LOS else 0), f, links=links, schal=(90, 230, 140))
    if 34 <= f < 60:                                    # wie weit denn noch?
        frage(bild, 14, 3)
    if froh:
        herzchen(bild, 15, 2 + (f // 10) % 2)
        herzchen(bild, 51, 0 + (f // 10 + 1) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)

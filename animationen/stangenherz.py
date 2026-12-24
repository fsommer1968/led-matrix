"""Kater und Maus haben jeder eine Zuckerstange, und keiner will seine hergeben. Sie schieben sie aufeinander zu, da stoßen die beiden Stangen zusammen, neigen sich zueinander und sind auf einmal ein großes rot-weißes Herz, und die zwei schauen sich an und haben sich lieb."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _gestalten import huepft, maus
from _raffen import gerafft
from _setzkasten import herzchen
from _stell import zimmer
from _truhe import kater

NAME = "stangenherz"
TITEL = "Zwei Zuckerstangen"
MODELL = "Opus 5.6"

WAND, ROT, WEISS = (30, 76, 120), (240, 36, 60), (255, 255, 255)
MX = 32
# die rechte Stange: einmal aufrecht, einmal als halbes Herz; x von der Mitte aus gerechnet, von unten nach oben
GERADE = ((0, 13), (0, 11), (0, 9), (0, 7), (0, 5), (0, 3.4), (-0.8, 2), (-2.2, 1.4), (-3.7, 2), (-4.3, 3.4), (-4.3, 4.6))
HERZ = ((0.4, 13), (2.4, 11.2), (4.6, 9.4), (6.5, 7.4), (7.4, 5.2), (7.2, 3.2), (6, 1.6), (4.4, 1), (2.8, 1.2), (1.6, 1.8), (0.8, 2.6), (0.4, 3.4))
KOMMT, SCHIEBT, STOSS, WIRD, FERTIG, FUELLT, ENDE = 30, 52, 98, 104, 142, 158, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (206, 128, 76), (134, 80, 60))


def stange(b, x, s, p, dreht=0.0):
    """Zuckerstange mit Haken zur Mitte (s = 1: die rechte); p = 0 aufrecht bei x, p = 1 halbes Herz um x."""
    punkte = [(a[0] + (c[0] - a[0]) * p, a[1] + (c[1] - a[1]) * p) for a, c in zip(GERADE, HERZ)]
    weg = 0.0
    for (x0, y0), (x1, y1) in zip(punkte, punkte[1:]):
        lang = math.hypot(x1 - x0, y1 - y0)
        n = max(2, round(lang * 3))
        for k in range(n):
            px, py = x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n
            c = ROT if int((weg + lang * k / n) / 2.2) % 2 == 0 else WEISS
            gx, gy = round(x + s * px + dreht * (13 - py)), round(py)
            b.setze(gx, gy, c)
            b.setze(gx + s, gy, c)
        weg += lang


def extra(bild, f, leer):
    # beide schieben ihre Stange zur Mitte
    q = weich(f, SCHIEBT, STOSS)
    p = weich(f, WIRD, FERTIG)
    stoss = 1 if STOSS <= f < WIRD and (f // 2) % 2 else 0
    puls = f >= FUELLT and (f // 9) % 2
    if f >= FUELLT - 10:                                # das Herz füllt sich von unten
        voll = weich(f, FUELLT - 10, FUELLT + 12)
        for y in range(3, 13):
            if y >= 13 - 11 * voll:
                h = (0, 0, 0, 6, 7, 7, 7, 6, 5, 4, 3, 1, 0)[y]
                bild.rechteck(MX - h + 1, y, 2 * h - 1, 1, (255, 130, 170) if puls else (250, 90, 140))
    for s in (-1, 1):
        weit = 13 if s > 0 else 14
        x = MX + s * (weit - (weit - 5) * q - 5 * p) + s * stoss
        stange(bild, x if p < 1 else MX + (s > 0) * 0, s, p)
    froh = f >= FERTIG + 6
    mx = -6 + 19 * weich(f, 0, KOMMT) + 9 * q - 9 * p
    kx = 78 - 27 * weich(f, 0, KOMMT) - 8 * q + 7 * p
    schiebt = SCHIEBT < f < STOSS
    maus(bild, mx + (1 if schiebt and (f // 5) % 2 else 0), 13 - (huepft(f, 2, 10) if froh else 0), f, zu_=froh and (f // 10) % 2 == 0)
    kater(bild, kx, 13, f, links=True, geht=f < KOMMT or schiebt, augen="zu" if froh and (f // 9) % 3 == 0 else "auf")
    if STOSS <= f < WIRD + 14:
        ausruf(bild, round(mx) - 1, 2)
    if froh and f >= FUELLT + 16:
        herzchen(bild, 13, 2 + (f // 10) % 2, (255, 90, 130))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)

"""Jede Rakete, die platzt, macht ein rundes Loch in die dunkle Nacht, und dahinter ist schon heller Tag. Eine nach der anderen steigt auf, bis die ganze Nacht weggeplatzt ist und die Neujahrssonne scheint, und die Maus gähnt und geht nach Hause."""
import math

from szene import szene
from _allerlei import sonne
from _buehne import weich
from _gestalten import maus
from _raffen import gerafft
from _setzkasten import SCHATTEN, SCHNEE, aufstieg
from _stell import mischen
from _zutaten import zett

NAME = "nachtloecher"
TITEL = "Löcher in der Nacht"
MODELL = "Opus 5.6"

NACHT, TAG = (12, 16, 74), (62, 146, 236)
HAEUSER = ((1, 9, 6, (150, 60, 90)), (12, 8, 5, (90, 80, 170)), (47, 9, 6, (70, 120, 150)))
# wann und wo es platzt, wie groß das Loch wird und in welcher Farbe
LOECHER = ((22, 26, 5, 6.5, (255, 90, 110)), (46, 12, 4, 6, (255, 214, 60)), (68, 50, 5, 7, (90, 220, 255)), (88, 40, 2, 7, (255, 130, 220)), (104, 21, 7, 8, (140, 240, 120)),
           (118, 60, 6, 9, (255, 160, 60)), (130, 3, 6, 9, (200, 130, 255)), (142, 34, 8, 24, (255, 90, 110)), (150, 14, 10, 30, (255, 214, 60)))
SONNE, GAEHNT, HEIM, ABEND, DUNKEL, ENDE = 150, 168, 182, 208, 238, 254
MX, TUER = 35, 52


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, NACHT)
        for x, y in ((6, 3), (18, 1), (26, 7), (38, 5), (45, 2), (57, 4), (62, 9)):
            b.setze(x, y, (190, 200, 250))
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)


def haus(b, x, breit, hoch, wand, licht):
    """Kleines Haus mit verschneitem Dach; Boden auf Zeile 13."""
    b.rechteck(x, 14 - hoch, breit, hoch, wand)
    for k in range(3):
        b.rechteck(x - 1 + k, 13 - hoch - k, breit + 2 - 2 * k, 1, (240, 244, 255))
    b.rechteck(x + 1, 16 - hoch, 2, 2, (255, 226, 120) if licht else (70, 90, 150))


def extra(bild, f, leer):
    # die Löcher: dahinter ist Tag
    abend = weich(f, ABEND, DUNKEL)
    tag = mischen(TAG, NACHT, round(abend * 6) / 6)
    for t, x, y, r, farbe in LOECHER:
        u = f - t
        if u < 0:
            continue
        rr = r * min(1, u / 8)
        for py in range(14):
            for px in range(64):
                d = math.hypot(px - x, py - y)
                if d <= rr:
                    bild.px[py][px] = tag
                elif u < 11 and r < 10 and d <= rr + 1.1:   # der Rand glüht noch in der Farbe der Rakete
                    bild.px[py][px] = farbe
    # hinter den ersten Löchern ziehen weiße Wölkchen und ein Vogel: dort ist wirklich schon Tag
    if f < ABEND:
        for cx, cy in ((25, 5), (45, 2), (13, 3)):
            for dx, dy, n in ((-2, 0, 5), (-1, -1, 3)):
                for k in range(n):
                    px, py = cx + dx + k + (f // 22) % 3, cy + dy
                    if bild.hole(px, py) == tag:
                        bild.setze(px, py, (255, 255, 255))
    if abend > 0.6:                                     # am Abend kommen die Sterne wieder
        for x, y in ((6, 3), (18, 1), (26, 7), (38, 5), (45, 2), (57, 4), (62, 9)):
            bild.setze(x, y, (190, 200, 250))
    # die Neujahrssonne geht auf und am Abend wieder unter
    if f >= SONNE and f < DUNKEL + 4:
        y = 18 - 13 * weich(f, SONNE, SONNE + 18) + 14 * weich(f, ABEND - 4, DUNKEL)
        if y < 17:
            sonne(bild, 25, y, f, r=3, strahlt=f < ABEND + 6)
    # Raketen und Splitter
    for t, x, y, r, farbe in LOECHER:
        if r < 10:
            aufstieg(bild, f - t + 14, x, y, 13, 14, farbe)
            aufstieg(bild, f - t + 14, x + 1, y, 13, 14, farbe)
        u = f - t
        if 0 <= u < 13 and r < 10:
            for k in range(8):
                w = k * math.pi / 4 + 0.4
                q = r * min(1, u / 8) + 1.5 + u * 0.25
                bild.setze(x + q * math.cos(w), y + q * math.sin(w), farbe) if y + q * math.sin(w) < 13 else None
    bild.rechteck(0, 14, 64, 1, SCHNEE)
    bild.rechteck(0, 15, 64, 1, SCHATTEN)
    dunkel = f < 136 or f >= DUNKEL - 4
    for x, breit, hoch, wand in HAEUSER:
        haus(bild, x, breit, hoch, wand, dunkel)
    # die Tür im rechten Haus, dahin geht die Maus schlafen
    zu_haus = f >= HEIM + 20
    bild.rechteck(TUER - 1, 9, 3, 5, (255, 214, 120) if HEIM + 4 <= f < HEIM + 20 else (110, 60, 40))
    if not zu_haus:
        mx = MX + (TUER - MX) * weich(f, HEIM, HEIM + 20)
        maus(bild, mx, 13, f, links=f < HEIM and (f // 30) % 2 == 1 and f < GAEHNT, zu_=GAEHNT <= f < HEIM - 4 and (f // 7) % 4 > 0)
        if GAEHNT <= f < HEIM:                          # sie gähnt: ein kleines Z
            zett(bild, f - GAEHNT, MX + 4, 5, (20, 40, 120))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 185)

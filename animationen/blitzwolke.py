"""Die dicke dunkle Wolke will mitfeiern, doch die weißen Wolken rücken von ihr ab, und eine Träne fällt genau auf die einzige Rakete, da macht es nur noch pfff, und alle sind enttäuscht. Die Wolke erschrickt und bekommt Schluckauf, und bei jedem Hicks zuckt ein bunter Blitz heraus, rot, grün und blau, und das ist das schönste Feuerwerk von allen."""
import math

from szene import szene
from _allerlei import wolke
from _beiwerk import frage
from _buehne import draussen, huepft, weich
from _gestalten import maus
from _raffen import gerafft
from _strahlen import strahlen

NAME = "blitzwolke"
TITEL = "Die Gewitterwolke feiert mit"
MODELL = "Opus 5.6"

NACHT = (12, 16, 74)
DUNKEL, DUNKEL_D = (112, 118, 176), (74, 80, 140)
WEG, WEINT, TROPFT, PFFF, HICKS, ENDE = 24, 50, 74, 88, 122, 254
WX = 32
HICKSER = tuple(HICKS + 16 * k for k in range(8))
FARBEN = ((255, 80, 100), (110, 255, 130), (110, 200, 255), (255, 220, 80), (255, 130, 230))


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for x, y in ((3, 8), (20, 10), (45, 9), (61, 7), (52, 11)):
        bild.setze(x, y, (150, 160, 230))


def rakete(b, f):
    """Die einzige Rakete steht im Schnee; nass geworden, sackt sie zusammen."""
    if f < PFFF:
        b.rechteck(WX, 10, 1, 1, (255, 90, 90))
        b.rechteck(WX - 1, 11, 3, 2, (255, 240, 240))
        b.rechteck(WX - 1, 12, 3, 1, (255, 90, 90))
        b.rechteck(WX, 13, 1, 1, (230, 170, 100))
        if f > 30 and (f // 3) % 2:                     # die Lunte glimmt
            b.setze(WX + 1, 13, (255, 220, 90))
    else:
        b.rechteck(WX - 2, 13, 3, 1, (255, 240, 240))
        b.setze(WX + 1, 13, (255, 90, 90))
        b.setze(WX + 2, 12, (255, 90, 90))
        u = f - PFFF
        if u < 26:                                      # pfff
            for k in range(3):
                v = u - 5 * k
                if 0 <= v < 14:
                    b.rechteck(round(WX - 1 + math.sin(v * 0.5 + k)), 12 - v // 3, 2, 1, (170, 176, 200))


def blitz(b, f, t, n):
    """Ein bunter Blitz zuckt auf beiden Seiten aus der Wolke und endet in einer Blume."""
    u = f - t
    if not 0 <= u < 30:
        return
    c = FARBEN[n % len(FARBEN)]
    for s in (-1, 1):
        x, y = WX + s * 8, 5
        ex, ey = WX + s * (24 + 2 * (n % 2)), (6, 5)[n % 2]
        ecken = [(x, y - 2), (x + s * 5, y - 0), (x + s * 6, y - 4), (ex - s, ey - 1)]
        if u < 7:
            for (a, p), (d, q) in zip(ecken, ecken[1:]):
                b.linie(round(a), round(p), round(d), round(q), c)
                b.linie(round(a), round(p) + 1, round(d), round(q) + 1, (255, 255, 255) if u < 3 else c)
        if u >= 4:
            strahlen(b, f, t + 4, ex, ey, (c, (255, 250, 220)), 5, dauer=16)


def extra(bild, f, leer):
    ab = weich(f, WEG, WEG + 22)
    # die weißen Wolken rücken ab
    for s in (-1, 1):
        x = WX + s * (20 + 24 * ab)
        if abs(x - WX) < 41:
            wolke(bild, x, 4, f + 9 * (s > 0), laune="wuetend" if f > WEG - 10 else "zu" if f < 6 else "froh", links=s > 0)
    rakete(bild, f)
    # die dunkle Wolke
    hick = [t for t in HICKSER if t <= f < t + 5]
    y = 4 - (1 if hick else 0) + (round(0.6 * math.sin(f * 0.1)) if f < HICKS else 0)
    if f < WEG:
        laune = "froh"
    elif f < HICKS - 6:
        laune = "traurig"
    elif hick:
        laune = "zu"
    else:
        laune = "froh"
    x = WX
    if PFFF + 6 <= f < HICKS:
        x += (f // 2) % 2 if f < PFFF + 16 else 0
    for n, t in enumerate(HICKSER):
        blitz(bild, f, t, n)
    wolke(bild, x, y, f, DUNKEL, DUNKEL_D, laune=laune)
    # eine Träne fällt auf die Rakete
    if WEINT <= f < PFFF:
        for t in (WEINT, TROPFT):
            u = f - t
            if 0 <= u < 10:
                bild.setze(WX - 1, 6 + u * 0.1, (130, 210, 255))
            yy = 7 + max(0, u - 4) * 0.7
            if 4 <= u and yy < (11 if t == TROPFT else 10):
                bild.rechteck(WX, round(yy), 1, 2, (130, 210, 255))
    # die Zuschauer stehen unter der Wolke, die Blitze gehen über sie hinweg
    froh = f >= HICKS + 6
    enttaeuscht = PFFF + 8 <= f < HICKS
    maus(bild, 20, 13 - (huepft(f, 1, 6) if froh else 0), f, zu_=enttaeuscht and (f // 9) % 2 == 0, schal=(255, 210, 80))
    maus(bild, 44, 13 - (huepft(f + 4, 1, 6) if froh else 0), f, links=True, zu_=enttaeuscht and (f // 9) % 2 == 0, schal=(110, 230, 130), versatz=7)
    if PFFF + 8 <= f < HICKS - 2:
        frage(bild, 19, 2, (255, 225, 90))
        frage(bild, 43, 2, (255, 225, 90))

bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

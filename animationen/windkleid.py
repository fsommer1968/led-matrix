"""Der Wind weht dem Bären den Hut vom Kopf, dem Kind den roten Schal und der Maus die Handschuhe, da bleiben die Sachen mitten in der Luft stehen, denn der unsichtbare Wind hat sie angezogen, weil er selbst so friert. Es beginnt zu schneien, und die Flocken bleiben an ihm hängen, bis man ihn endlich sieht, einen runden, lächelnden Kerl, der den Hut lüpft."""
import math

from szene import szene
from _beiwerk import ausruf, baer, frage
from _buehne import draussen, huepft, weich
from _figurinen import kind
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _stell import zu

NAME = "windkleid"
TITEL = "Der Wind friert"
MODELL = "Opus 5.6"

HIMMEL = (52, 84, 190)
HUT, BAND, SCHAL, HAND = (90, 40, 150), (255, 200, 60), (240, 40, 60), (255, 210, 50)
BLAEST, HUTFORT, SCHALFORT, HANDFORT, STEHT, FROST, FLOCKEN, VOLL, GRUSS, ENDE = 8, 20, 30, 40, 72, 84, 100, 160, 174, 254
WX = 47                                                 # hier steht der Wind


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def hut(b, x, y):
    """Melone, 7 breit und 3 hoch, unterste Zeile y."""
    x, y = round(x), round(y)
    b.rechteck(x - 3, y, 7, 1, HUT)
    b.rechteck(x - 2, y - 2, 5, 2, HUT)
    b.rechteck(x - 2, y - 1, 5, 1, BAND)


def schal(b, x, y, f, breit=6, weht=0):
    x, y = round(x), round(y)
    b.rechteck(x - breit // 2, y, breit, 1, SCHAL)
    if weht:                                            # er flattert waagerecht
        for k in range(4):
            b.setze(x + breit // 2 + k, y + round(math.sin(f * 0.6 + k)), SCHAL)
    else:
        b.rechteck(x + breit // 2 - 2, y + 1, 2, 3, SCHAL)
        b.rechteck(x + breit // 2 - 2, y + 2, 2, 1, (255, 170, 170))


def handschuh(b, x, y):
    b.rechteck(round(x) - 1, round(y) - 1, 2, 2, HAND)


def flug(f, t0, x0, y0, x1, y1, hoch, phase):
    """Wirbelnder Weg eines verwehten Dings."""
    p = weich(f, t0, STEHT)
    w = math.sin(math.pi * p)
    return x0 + (x1 - x0) * p + 5 * w * math.sin(f * 0.22 + phase), max(2, y0 + (y1 - y0) * p - hoch * w + 2 * w * math.cos(f * 0.22 + phase))


def gestalt(x, y):
    """Gehört der Punkt zur Gestalt des Windes?"""
    return math.hypot((x - WX) / 1.05, y - 6) <= 2.9 or math.hypot((x - WX) / 1.15, y - 11) <= 3.3


def extra(bild, f, leer):
    weht = BLAEST <= f < STEHT + 6
    if weht:                                            # Windstriche
        for k in range(5):
            u = (f * 2.1 + 17 * k) % 84 - 10
            y = (2, 5, 8, 11, 4)[k]
            for q in range(7):
                bild.setze(u + q, y + round(0.8 * math.sin(q * 0.8 + k)), (150, 190, 250))
    # die drei, die ihre Sachen verlieren
    staunt = STEHT <= f < VOLL
    froh = f >= GRUSS
    neig = 1 if weht and (f // 5) % 2 else 0
    baer(bild, 7, 13, f, schreck=HUTFORT <= f < HUTFORT + 24 or STEHT <= f < STEHT + 20, froh=froh)
    kind(bild, 19, 13 - (huepft(f, 2, 9) if froh else 0), f, froh=froh, farben={"r": (60, 200, 120), "b": (250, 150, 60)})
    maus(bild, 28, 13 - (huepft(f + 4, 2, 8) if froh else 0), f)
    if f < HUTFORT:
        hut(bild, 7 + neig, 2)
    if f < SCHALFORT:
        schal(bild, 19, 11, f)
    if f < HANDFORT:
        handschuh(bild, 26, 12)
        handschuh(bild, 31, 12)
    if STEHT + 4 <= f < STEHT + 20:
        ausruf(bild, 33, 1)
    elif FROST + 8 <= f < FLOCKEN + 24:
        frage(bild, 33, 1)
    # der Wind selbst: erst unsichtbar, dann aus Schnee
    bibber = (1 if (f // 2) % 2 else 0) if FROST <= f < VOLL - 16 else 0
    dicht = weich(f, FLOCKEN + 6, VOLL)
    if dicht > 0:
        for y in range(3, 15):
            for x in range(WX - 5, WX + 6):
                if gestalt(x, y):
                    zufall = ((x * 37 + y * 91 + x * y * 7) % 97) / 97
                    if zufall < dicht * 1.02:
                        bild.setze(x + bibber, y, (255, 255, 255) if (x - WX) + (y - 9) < 4 else (206, 220, 250))
    if FLOCKEN <= f < GRUSS + 30:                       # es schneit
        for k in range(12):
            y = (f * 0.4 + 7 * k) % 17 - 1
            x = 35 + (k * 11 + round(1.5 * math.sin(f / 8 + k))) % 27
            if y < 13:
                bild.setze(x, y, (255, 255, 255))
    if f >= VOLL - 8:                                   # sein Gesicht
        k = (40, 50, 120)
        for s in (-2, 2):
            if zu(f, 46, 10) or f > GRUSS + 20 and (f // 12) % 3 == 0:
                bild.rechteck(WX + s - (s > 0), 6, 2, 1, k)
            else:
                bild.rechteck(WX + s, 5, 1, 2, k)
        bild.rechteck(WX - 1, 7, 3, 1, (240, 90, 120))
    # Hut, Schal und Handschuhe an ihm
    if f >= HUTFORT:
        if f < STEHT:
            hut(bild, *flug(f, HUTFORT, 7, 2, WX, 3, 0, 0))
        else:
            g = weich(f, GRUSS, GRUSS + 8) - weich(f, GRUSS + 26, GRUSS + 34) + weich(f, GRUSS + 44, GRUSS + 52) - weich(f, GRUSS + 66, GRUSS + 74)
            hut(bild, WX + bibber + 5 * g, 3 + 0.4 * g)
    if f >= SCHALFORT:
        if f < STEHT:
            schal(bild, *flug(f, SCHALFORT, 19, 11, WX, 8, 5, 2), f, weht=1)
        else:
            schal(bild, WX + bibber, 8, f, breit=7)
    if f >= HANDFORT:
        if f < STEHT:
            handschuh(bild, *flug(f, HANDFORT, 26, 12, WX - 5, 10, 5, 4))
            handschuh(bild, *flug(f, HANDFORT, 31, 12, WX + 6, 10, 7, 1))
        elif f < VOLL - 16:                             # er reibt sich die Hände
            r = (f // 4) % 2
            handschuh(bild, WX - 1 + bibber, 10 + r)
            handschuh(bild, WX + 2 + bibber, 11 - r)
        else:
            handschuh(bild, WX - 5, 10)
            handschuh(bild, WX + 6 + 2 * weich(f, GRUSS, GRUSS + 8) - 2 * weich(f, GRUSS + 26, GRUSS + 34) + 2 * weich(f, GRUSS + 44, GRUSS + 52) - 2 * weich(f, GRUSS + 66, GRUSS + 74), 10 - 5 * (weich(f, GRUSS, GRUSS + 8) - weich(f, GRUSS + 26, GRUSS + 34) + weich(f, GRUSS + 44, GRUSS + 52) - weich(f, GRUSS + 66, GRUSS + 74)))
    if froh:
        herzen(bild, f, GRUSS + 12, ((36, 5), (57, 8)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 204)

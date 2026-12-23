"""Zwei kleine Magnete haben sich lieb, doch sooft sie aufeinander zulaufen, schiebt sie eine unsichtbare Kraft wieder auseinander, denn Rot steht vor Rot. Traurig sitzen sie da, bis die Maus den einen einfach umdreht, und klack, kleben sie aneinander und lassen sich nicht mehr los."""
import math

from szene import szene
from _beiwerk import herz
from _buehne import draussen, huepft, weich
from _gestalten import maus
from _raffen import gerafft
from _stell import zu

NAME = "magnetliebe"
TITEL = "Die beiden Magnete"
MODELL = "Opus 5.6"

HIMMEL = (54, 58, 150)
ROT, ROT_H, BLAU, BLAU_H = (250, 50, 70), (255, 140, 140), (60, 140, 255), (150, 205, 255)
ANLAUF = ((12, 26, 40), (46, 58, 72), (78, 88, 102))     # (Start, Stoß, wieder draußen)
TRAURIG, MAUS_DA, DREHT, UM, KLACK, TANZT, ENDE = 104, 130, 140, 158, 172, 190, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def magnet(b, x, y, f, blau_links, breit=13, laune="froh", geht=False, versatz=0):
    """Stabmagnet mit Gesicht, 13 breit und 7 hoch samt Füßchen, Mitte unten bei (x, y)."""
    x0, y = round(x) - breit // 2, round(y)
    halb = breit // 2
    a, c = ((BLAU, BLAU_H), (ROT, ROT_H)) if blau_links else ((ROT, ROT_H), (BLAU, BLAU_H))
    b.rechteck(x0, y - 6, halb + 1, 6, a[0])
    b.rechteck(x0 + halb + 1, y - 6, breit - halb - 1, 6, c[0])
    b.rechteck(x0, y - 6, halb + 1, 1, a[1])
    b.rechteck(x0 + halb + 1, y - 6, breit - halb - 1, 1, c[1])
    s = (f // 4) % 2 if geht else 0
    if breit > 8:
        b.rechteck(x0 + 3 - s, y, 2, 1, (230, 236, 255))
        b.rechteck(x0 + breit - 5 + s, y, 2, 1, (230, 236, 255))
    m = x0 + halb
    if breit < 9:
        return
    k, w = (24, 18, 50), (255, 255, 255)
    zu_ = zu(f, 50, 14 + versatz) or laune == "froh" and (f // 9 + versatz) % 3 == 0
    for dx in (-3, 2):
        if zu_:
            b.rechteck(m + dx, y - 4, 2, 1, k)
        else:
            b.rechteck(m + dx, y - 5, 2, 2, w)
            dy = 0 if laune == "traurig" else 0
            b.rechteck(m + dx + (0 if versatz else 1), y - 5 + (laune == "traurig"), 1, 2 - (laune == "traurig"), k)
    if laune == "traurig":
        b.rechteck(m - 1, y - 2, 3, 1, k)
        b.setze(m - 2, y - 1, k)
        b.setze(m + 2, y - 1, k)
    else:
        b.setze(m - 2, y - 2, k)
        b.setze(m + 2, y - 2, k)
        b.rechteck(m - 1, y - 1, 3, 1, k)


def extra(bild, f, leer):
    lx, rx, geht, laune = 11.0, 50.0, False, "froh"
    for t, stoss, raus in ANLAUF:
        if t <= f < raus:
            q = ((f - t) / (stoss - t)) ** 1.5 if f < stoss else 1 - weich(f, stoss, raus)
            lx, rx = 11 + 9 * q, 50 - 7 * q
            geht = True
            if stoss - 3 <= f < stoss + 8:              # die unsichtbare Kraft
                for y in range(5, 14):
                    d = (y + f // 2) % 2
                    bild.setze(30 - d, y, (255, 230, 120))
                    bild.setze(33 + d, y, (255, 230, 120))
    if TRAURIG <= f < KLACK - 8:
        laune = "traurig"
    breit, blau_rechts = 13, True
    if DREHT <= f < UM:                                 # die Maus dreht ihn herum
        u = f - DREHT
        breit = max(3, round(abs(13 * math.cos(math.pi * u / (UM - DREHT)))) | 1)
        if u > (UM - DREHT) / 2:
            blau_rechts = False
    elif f >= UM:
        blau_rechts = False
    if f >= UM:
        q = weich(f, UM + 4, KLACK) ** 2
        lx, rx = 11 + 14 * q, 50 - 12 * q
        geht = f < KLACK
    h = 0
    if f >= TANZT:                                      # sie hüpfen und wiegen sich gemeinsam
        h = huepft(f - TANZT, 2, 9)
        s = round(3 * math.sin((f - TANZT) * 0.1))
        lx, rx = lx + s, rx + s
    if f >= KLACK - 4:
        laune = "froh"
    magnet(bild, lx, 13 - h, f, True, 13, laune, geht)
    magnet(bild, rx, 13 - h, f, not blau_rechts, breit, laune, geht, versatz=5)
    if KLACK <= f < KLACK + 14:                         # klack!
        for s in (-1, 1):
            for k in range(3):
                q = (f - KLACK) // 2
                if q < 5:
                    bild.setze(31.5 + s * (1 + q), 5 - k * (q + 1) // 3, (255, 255, 190))
    if f >= TANZT + 4:
        herz(bild, 31 + round(3 * math.sin((f - TANZT) * 0.1)), 0, (255, 100, 170))
    # die Maus
    if f >= MAUS_DA - 14:
        x = 70 - 9 * weich(f, MAUS_DA - 14, MAUS_DA) if f < UM else 61 - 3 * weich(f, KLACK, KLACK + 8)
        froh = f > KLACK
        y = 13 - ((f // 3) % 2 if DREHT <= f < UM else huepft(f, 2, 7) if froh else 0)
        maus(bild, x - 1, y, f, links=True, zu_=froh and (f // 9) % 2 == 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

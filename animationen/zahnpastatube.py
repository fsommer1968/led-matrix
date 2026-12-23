"""Die Maus hüpft auf die große Tube, und heraus kommt eine rot-weiß geringelte Schlange, die sich zur Zuckerstange biegt. Der Kater schleckt begeistert daran, da schäumt es ihm aus dem Maul, und bunte Blasen steigen auf, und als der Schaum weg ist, blitzen seine Zähne wie zwei Sterne."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import scheibe, weich
from _gestalten import huepft, maus
from _raffen import gerafft
from _stell import zimmer
from _truhe import katersitzt

NAME = "zahnpastatube"
TITEL = "Die Zuckerstange aus der Tube"
MODELL = "Opus 5.6"

WAND = (66, 44, 124)
TUBE, TUBE_D, STREIF = (120, 230, 240), (60, 160, 200), (255, 90, 130)
HOPSER = (16, 34, 52, 70)                               # hier landet die Maus auf der Tube
FERTIG, KOMMT, SCHLECKT, SCHAUM, SAUBER, ENDE = 88, 92, 118, 142, 200, 254
KX = 55
# der Weg der Paste: am Boden entlang, hinauf und oben der Haken
WEG = [(25 + k, 12) for k in range(12)] + [(37, 12 - k) for k in range(9)] + [(37.6, 2.6), (39, 2), (40, 2), (41, 2), (42.4, 2.6), (43, 4), (43, 5), (43, 6), (43, 7)]


def druck(f):
    """Wie flach ist die Tube schon (0 bis 1)?"""
    return sum(weich(f, t, t + 8) for t in HOPSER) / 4


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (226, 150, 110), (150, 84, 90))


def tube(b, platt, wackelt=0):
    """Liegende Tube von Spalte 3 bis 24, unten auf Zeile 13; platt macht sie von hinten her flacher."""
    for x in range(3, 22):
        p = (x - 3) / 18
        voll = 1 + 5.4 * min(1, p * 2.2)                # Falz hinten, rund nach vorn
        h = round(voll * (1 - 0.62 * platt * (1 if x < 18 else 0.7)))
        h = max(1, h)
        b.rechteck(x, 14 - h, 1, h, TUBE)
        b.setze(x, 13, TUBE_D)
        if h > 3:
            b.setze(x, 14 - h // 2 - 1, STREIF)
            b.setze(x, 14 - h // 2, STREIF)
        if x < 5:
            b.rechteck(x, 13 - (x == 3), 1, 1, TUBE_D)
    b.rechteck(22, 11, 3, 3, (255, 255, 255))
    b.rechteck(24, 11, 1, 3, (200, 210, 240))


def oben(platt):
    """Oberkante der Tube dort, wo die Maus hüpft."""
    return 14 - max(1, round(6.4 * (1 - 0.62 * platt)))


def paste(b, n, ab=0):
    for k in range(ab, min(n, len(WEG))):
        x, y = WEG[k]
        farbe = (255, 60, 80) if (k // 3) % 2 else (255, 255, 255)
        b.rechteck(round(x), round(y), 2, 2, farbe)


def extra(bild, f, leer):
    platt = druck(f)
    # die Paste wächst mit jedem Hopser, später schleckt der Kater die Spitze ab
    n = len(WEG) * platt
    weg = 5 * weich(f, SCHLECKT + 4, SCHAUM)
    paste(bild, round(n - weg))
    tube(bild, platt)
    # die Maus hüpft auf der Tube
    y = oben(platt) - 1
    if f < HOPSER[0]:
        x, hoch = 13, 5 * abs(math.sin(math.pi * min(1, f / HOPSER[0])))
        hoch = min(hoch, 3)
    elif f < HOPSER[-1]:
        u = (f - HOPSER[0]) % 18
        x, hoch = 13, 0 if u < 6 else 3 * math.sin(math.pi * (u - 6) / 12)
    else:
        x, hoch = 13, huepft(f, 1, 7) if f > SAUBER + 8 else 0
    maus(bild, x, max(4, y - round(hoch)), f, zu_=f > SAUBER + 8 and (f // 9) % 2 == 0)
    # der Kater
    if f >= KOMMT:
        kx = KX + 14 * (1 - weich(f, KOMMT, SCHLECKT - 6))
        nah = -6 * weich(f, SCHLECKT - 6, SCHLECKT) + 6 * weich(f, SCHAUM, SCHAUM + 10)
        kx += nah
        schleckt = SCHLECKT <= f < SCHAUM
        augen = "links" if f < SCHLECKT else "zu" if schleckt or SAUBER < f and (f // 16) % 3 == 1 else "weit" if f < SCHAUM + 24 else "auf"
        katersitzt(bild, kx, 13 - ((f // 4) % 2 if f < SCHLECKT - 6 else 0), f, augen=augen, maul="zunge" if schleckt and (f // 5) % 2 else "zu")
        kx = round(kx)
        if SCHAUM <= f < SAUBER:                        # Schaum quillt aus dem Maul und wird wieder weniger
            dick = 3.2 * weich(f, SCHAUM, SCHAUM + 14) * (1 - weich(f, SAUBER - 16, SAUBER))
            if dick > 0.4:
                for dx, dy, r in ((0, 0, 0), (-2, 1, -0.6), (2, 1, -0.6), (0, 2, -0.4)):
                    if dick + r > 0.5:
                        scheibe(bild, kx + dx * dick / 3, 9 + dy * dick / 3, max(0.5, (dick + r) * 0.8), (255, 255, 255))
                bild.setze(kx - 1 + (f // 6) % 3, 9, (190, 214, 255))
        elif f >= SAUBER:                               # strahlend weiße Zähne
            for dx in (-3, 3, -1, 1):                   # dunklere Schnauze, damit die Zähne leuchten
                bild.setze(kx + dx, 8 if abs(dx) > 1 else 7, (255, 190, 120))
            bild.rechteck(kx - 2, 8, 5, 1, (255, 255, 255))
            bild.rechteck(kx - 1, 9, 3, 1, (150, 24, 60))
            for t, dx in ((SAUBER + 4, -7), (SAUBER + 18, 7), (SAUBER + 32, -7)):
                u = f - t
                if 0 <= u < 10:
                    r = 1 + (2 <= u < 8)
                    for q in range(-r, r + 1):
                        bild.setze(kx + dx + q, 7, (255, 250, 180))
                        bild.setze(kx + dx, 7 + q, (255, 250, 180))
    # bunte Blasen steigen auf
    if f >= SCHAUM + 8:
        for k in range(6):
            u = f - SCHAUM - 8 - 8 * k
            if 0 <= u < 26:
                bx = (KX - 6, KX + 6, KX - 9, KX + 7, KX - 7, KX + 6)[k] + round(math.sin(u * 0.4 + k))
                by = 9 - u * 0.4
                c = ((255, 140, 210), (140, 230, 255), (255, 230, 110))[k % 3]
                for dx, dy in ((0, -1), (1, 0), (0, 1), (-1, 0)):
                    bild.setze(bx + dx, by + dy, c)
    if FERTIG - 12 <= f < KOMMT + 6:
        ausruf(bild, 22, 1)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 255)

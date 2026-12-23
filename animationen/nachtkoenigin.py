"""Alle warten vor dem dicken Kaktus darauf, dass seine Knospe aufgeht, denn das tut sie nur ein einziges Mal im Jahr. Einer nach dem anderen schläft ein, und genau um Mitternacht öffnet sich die riesige Blüte und sprüht goldene Funken wie ein Feuerwerk, dass alle vor Staunen aufwachen."""
import math

from szene import szene
from _buehne import draussen, scheibe, weich
from _figurinen import hase
from _flohmarkt import eule
from _gestalten import huepft, maus
from _raffen import gerafft
from _sammelsurium import baerchen
from _zutaten import zett

NAME = "nachtkoenigin"
TITEL = "Die Königin der Nacht"
MODELL = "Opus 5.6"

KX = 32
GRUEN, GRUEN_H, TOPF, TOPF_H = (40, 170, 90), (130, 226, 130), (226, 104, 60), (255, 160, 100)
ROSA, WEISS, GOLD = (255, 100, 180), (255, 244, 250), (255, 214, 60)
MUEDE = (44, 66, 88, 108)                               # so schlafen sie ein
ZWOELF, OFFEN, WACH, ENDE = 146, 168, 164, 254


def hinten(bild, f, leer):
    draussen(bild, leer)
    for b in (bild, leer):
        for x, y in ((3, 2), (22, 2)):
            b.setze(x, y, (130, 140, 190))


def bluete(b, x, y, r, f):
    """Große Blüte mit acht spitzen Blättern um (x, y)."""
    for py in range(int(y - r - 1), int(y + r + 2)):
        for px in range(int(x - r - 1), int(x + r + 2)):
            dx, dy = px - x, py - y
            d, w = math.hypot(dx, dy), math.atan2(dy, dx)
            rand = r * (0.72 + 0.28 * math.cos(8 * w))
            if d <= rand + 0.3:
                b.setze(px, py, GOLD if d < min(1.5, r * 0.3) else WEISS if d < r * 0.6 else ROSA)


def extra(bild, f, leer):
    # der Mond zieht hinüber, so vergeht die Zeit
    m = min(1, f / ZWOELF)
    scheibe(bild, round(41 + 6 * m), 2, 2.1, (255, 240, 180))
    # der Kaktus im Topf
    bild.rechteck(KX - 2, 6, 5, 6, GRUEN)
    bild.rechteck(KX - 1, 5, 3, 1, GRUEN)
    for x, a, e in ((KX - 5, 7, 9), (KX + 5, 6, 8)):
        bild.rechteck(x, a, 1 if x > KX else 1, e - a + 1, GRUEN)
        bild.rechteck(min(x, KX), e, abs(x - KX), 1, GRUEN)
    for x, y in ((KX - 1, 7), (KX + 1, 9), (KX - 1, 10), (KX - 5, 8), (KX + 5, 7)):
        bild.setze(x, y, GRUEN_H)
    bild.rechteck(KX - 4, 11, 9, 1, TOPF_H)
    bild.rechteck(KX - 3, 12, 7, 2, TOPF)
    # Knospe und Blüte
    q = weich(f, ZWOELF, OFFEN)
    if q <= 0:
        zuckt = 1 if ZWOELF - 14 <= f and (f // 2) % 2 else 0
        bild.rechteck(KX - 1 + zuckt, 3, 3, 2, ROSA)
        bild.setze(KX + zuckt, 2, ROSA)
        bild.setze(KX + zuckt, 4, WEISS)
    else:
        bluete(bild, KX, 5, 1.6 + 4.2 * q, f)
        for k in range(10):                             # Funken sprühen im Bogen heraus
            u = ((f - ZWOELF - 8) * 0.035 + k * 0.273) % 1
            if f > ZWOELF + 8 + 2 * k:
                s = -1 if k % 2 else 1
                weit = 9 + (k * 5) % 15
                x, y = KX + s * (5 + weit * u), 5 - (5 + k % 3) * math.sin(math.pi * u) * 0.8 + 1.5 * u * u
                if y >= 0 and u < 0.9:
                    bild.setze(x, y, (255, 255, 255) if u < 0.2 else GOLD if u < 0.65 else (236, 130, 40))
    # die vier warten, schlafen ein und wachen auf
    wach = f >= WACH
    schlaeft = [t <= f < WACH for t in MUEDE]
    h = [huepft(f, 2, 9, 3 * k) if f >= WACH + 18 else 0 for k in range(4)]
    froh = f >= WACH + 18
    hase(bild, 6, 13 - h[0], 10 if schlaeft[0] else f, versatz=0, froh=froh)
    baerchen(bild, 19, 13 - h[1], f, zu_=schlaeft[1], froh=froh, staunt=wach and not froh)
    maus(bild, 46, 13 - h[2], f, links=True, zu_=schlaeft[2] or froh and (f // 9) % 2)
    eule(bild, 56, 13 - h[3], f, zu_=schlaeft[3], froh=froh, weit=wach and not froh, blick=-1)
    if schlaeft[0] and f > MUEDE[0] + 8:
        zett(bild, f, 9, 4)
    if schlaeft[3] and f > MUEDE[3] + 6:
        zett(bild, f + 20, 57, 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 180)

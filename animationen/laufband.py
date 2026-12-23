"""Der dicke Weihnachtsmann soll auf dem Laufband rennen und bleibt nach ein paar Schritten müde stehen, da hängt ihm die Maus einen Keks an die Angel vor die Nase, und nun rennt und rennt er hinterher und wird immer schlanker. Endlich macht er einen Satz und erwischt den Keks, und plopp, ist der runde Bauch wieder da."""
import math

from szene import szene
from _beiwerk import ausruf, tropfen
from _buehne import huepft, weich
from _figurinen import paket
from _form import oval
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _requisiten import SANTA, SANTAF
from _stell import zimmer, zu
from _wunderkiste import keks

NAME = "laufband"
TITEL = "Auf dem Laufband"
MODELL = "Opus 5.6"

WAND = (44, 84, 170)
MUEDE, ANGEL, RENNT, SATZ, PLOPP, ENDE = 46, 76, 92, 186, 204, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)


def dicke(f):
    if f < RENNT:
        return 4
    if f < PLOPP:
        return 4 - 5 * weich(f, RENNT + 6, SATZ - 10)
    return 5


def weihnachtsmann(b, x, y, f, n, rennt, zu_=False):
    """Kopf und Bart wie immer, darunter ein Kugelbauch, der mit n wächst und schrumpft."""
    x, y, rot = round(x), round(y), SANTAF["r"]
    fuesse = ((-2, 1), (-1, 2), (-3, 3), (-1, 2))[(f // rennt) % 4] if rennt else (-2, 1)
    for dx in fuesse:
        b.rechteck(x + dx, y, 2, 1, SANTAF["k"])
    rx = 3 + 0.75 * n
    oval(b, x, y - 3.4, rx, 2.6 + 0.12 * max(0, n), rot)
    for px in range(round(x - rx), round(x + rx) + 1):
        if b.hole(px, y - 3) == rot:
            b.setze(px, y - 3, SANTAF["y"])
    b.rechteck(x + round(rx) - 1, y - 5, 2, 1, SANTAF["h"])      # die Hand vorn
    z = list(SANTA[:8])
    if zu_ or zu(f, 50, 20):
        z[4] = z[4].replace("k", "h")
    z[7] = "..wwww.."
    b.figur(x - 4, y - 12 + 1, z, SANTAF)


def extra(bild, f, leer):
    # das Laufband
    laeuft = f < MUEDE or RENNT <= f < SATZ
    weg = f * 0.6 if f < MUEDE else MUEDE * 0.6 + max(0, min(f, SATZ) - RENNT) * 1.4
    bild.rechteck(12, 13, 34, 1, (60, 64, 110))
    for k in range(12, 46):
        if (k + round(weg)) % 6 < 2:
            bild.setze(k, 13, (190, 200, 240))
    bild.rechteck(11, 14, 36, 1, (150, 160, 210))
    bild.rechteck(46, 9, 1, 5, (150, 160, 210))
    bild.rechteck(45, 8, 3, 1, (150, 160, 210))
    bild.setze(46, 8, (90, 240, 120) if laeuft else (255, 60, 60))
    # die Maus auf der Kiste mit der Angel
    paket(bild, 56, 13, 9, 5, (150, 70, 220), (255, 225, 90))
    kopf = f >= MUEDE + 6 and f < ANGEL - 6 and (f // 6) % 2
    maus(bild, 56, 7 - (huepft(f, 1, 8) if f > PLOPP + 6 else 0), f, links=not kopf, zu_=f > PLOPP + 6 and (f // 9) % 2 == 0)
    # der Weihnachtsmann
    n = dicke(f)
    x, y = 24, 12
    if f < MUEDE:
        y -= (f // 6) % 2
    elif RENNT <= f < SATZ:
        x += 2 * math.sin(f * 0.12)
        y -= (f // 3) % 2
    elif f >= SATZ:
        u = f - SATZ
        if u < 14:
            x, y = 24 + 7 * u / 14, 12 - 3 * math.sin(math.pi * u / 14) * 0.7
        else:
            x = 31 - 5 * weich(f, SATZ + 14, PLOPP + 4)
    if f < MUEDE or f >= SATZ + 14:
        rennt = 6 if f < MUEDE else 0
    else:
        rennt = 3 if RENNT <= f < SATZ else 0
    weihnachtsmann(bild, x, y, f, n, rennt, zu_=MUEDE + 4 <= f < ANGEL or f > PLOPP + 8 and (f // 12) % 3 > 0)
    if 24 < f < ANGEL:
        tropfen(bild, f, 18, 2, weit=-1)
        tropfen(bild, f + 5, 31, 1)
    # Angel und Keks
    if f >= ANGEL - 8:
        q = weich(f, ANGEL - 8, ANGEL)
        sx, sy = 54 - 14 * q, 5 - 4 * q
        bild.linie(53, 5, round(sx), round(sy), (236, 170, 96))
        if f < SATZ + 10:
            wippt = round(math.sin(f * 0.25))
            if q > 0.9:
                bild.rechteck(round(sx), 1, 1, 3, (255, 255, 255))
                keks(bild, sx, 5 + (wippt if RENNT < f else 0))
        elif q > 0.9:
            bild.rechteck(round(sx), 1, 1, 3, (255, 255, 255))
    if ANGEL + 2 <= f < RENNT:
        ausruf(bild, 32, 1, (255, 225, 90))
    if SATZ + 14 <= f < PLOPP:                          # Krümel
        for k in range(4):
            bild.setze(38 + k % 3, 5 + (f + 3 * k) % 8, (240, 176, 90))
    if PLOPP <= f < PLOPP + 8:
        for k in range(8):
            w = k * math.pi / 4
            r = 8 + (f - PLOPP) // 2
            bild.setze(29 + r * math.cos(w), 9 + r * 0.6 * math.sin(w), (255, 235, 120))
    if f >= PLOPP + 10:
        herzen(bild, f, PLOPP + 10, ((13, 4),), farbe=(255, 90, 140))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

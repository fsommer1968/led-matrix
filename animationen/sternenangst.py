"""Der kleine Stern fürchtet sich im Dunkeln, er kneift die Augen zu und zittert. Vorsichtig macht er ein Auge auf, und da ist es rings um ihn herum hell, denn er leuchtet ja selbst, und je mehr er sich freut, desto weiter reicht sein Licht, bis unten im Schnee Maus, Hase und Bär zu sehen sind und ihm winken."""
import math

from szene import szene
from _beiwerk import herz
from _buehne import draussen, weich
from _figurinen import zittern
from _flohmarkt import tanne
from _gestalten import huepft, maus
from _raffen import gerafft
from _sammelsurium import baerchen
from _schmuckkasten import gesichtstern
from _spielkiste import haeschen

NAME = "sternenangst"
TITEL = "Der Stern, der sich im Dunkeln fürchtet"
MODELL = "Opus 5.6"

HIMMEL, DUNKEL = (44, 60, 150), (4, 5, 24)
SX, SY = 32, 6
EINS, BEIDE, STAUNT, FROH, ENDE = 66, 100, 118, 146, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for z in leer.px:
        for x in range(64):
            z[x] = DUNKEL


def radius(f):
    r = 7.5
    r += 0.6 * math.sin(f / 5) if f < BEIDE else 0
    r += 2.5 * weich(f, EINS, EINS + 14)
    r += 5 * weich(f, STAUNT, STAUNT + 16)
    r += 24 * weich(f, FROH, FROH + 50)
    return r


def extra(bild, f, leer):
    froh = f >= FROH + 40
    tanne(bild, 21, 13, (40, 170, 110), (150, 100, 90))
    tanne(bild, 43, 13, (40, 170, 110), (150, 100, 90))
    maus(bild, 6, 13 - (huepft(f, 2, 12) if froh else 0), f, zu_=f < FROH + 34)
    haeschen(bild, 14, 13 - (huepft(f + 5, 2, 13) if froh else 0), f, froh=f < FROH + 26)
    baerchen(bild, 55, 13 - (huepft(f + 8, 2, 14) if froh else 0), f, zu_=f < FROH + 40)
    r = radius(f)
    for y in range(16):
        for x in range(64):
            d = math.hypot(x - SX, (y - SY) * 1.1) - r
            if d > 0:
                p = 0.5 if d < 2.6 else 1
                bild.px[y][x] = tuple(round((v + (w - v) * p) / 6) * 6 for v, w in zip(bild.px[y][x], DUNKEL)) if p < 1 else DUNKEL
    if f < EINS:
        augen, mund = "fest", "bang"
    elif f < BEIDE:
        augen, mund = "eins", "bang"
    elif f < STAUNT + 14:
        augen, mund = "auf", "o"
    else:
        augen, mund = "froh" if (f // 16) % 3 == 0 and f > FROH else "auf", "froh"
    x = SX + (zittern(f) if f < EINS and (f // 14) % 3 < 2 else 0)
    gelb = (214, 160, 50) if f < EINS else (255, 214, 60)
    gesichtstern(bild, x, SY, 6.3, f, augen, mund, gelb)
    if f >= FROH + 56:
        for hx, hy in ((21, 1), (42, 1)):
            herz(bild, hx, hy + (f // 10 + hx) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)

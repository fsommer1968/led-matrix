"""Die dicke graue Wolke möchte auch mitfeiern, doch wo sie hinkommt, regnet es, und alle laufen vor ihr davon, traurig hängt sie am Himmel. Da schießt ihr die Maus eine Tüte Konfetti in den Bauch, es kitzelt, sie wird ganz bunt, und nun regnet es Konfetti, und alle tanzen darunter."""
import math

from szene import szene
from _allerlei import wolke
from _buehne import draussen, huepft, weich
from _figurinen import hase, kind
from _gestalten import maus
from _manege import herzen, note
from _pfad import pfad
from _raffen import gerafft
from _stell import mischen

NAME = "konfettiwolke"
TITEL = "Die Wolke feiert mit"
MODELL = "Opus 5.6"

NACHT = (22, 30, 108)
GRAU, GRAU_D, ROSA, ROSA_D = (150, 158, 190), (104, 112, 150), (255, 190, 226), (240, 130, 190)
REGEN = (100, 180, 255)
BUNT = ((255, 90, 120), (255, 220, 70), (110, 220, 255), (150, 240, 130), (255, 160, 70))
KOMMT1, WEG1, KOMMT2, WEG2, TRAURIG, MAUS_, SCHUSS, TRIFFT, KICHERT, REGNET, ENDE = 20, 48, 66, 92, 104, 122, 146, 154, 156, 176, 254
WEG = [(0, -12, 0), (KOMMT1, -12, 0), (WEG1, 16, 0), (KOMMT2, 16, 0), (WEG2, 46, 0), (TRAURIG, 46, 0), (TRAURIG + 16, 32, 0), (ENDE, 32, 0)]


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)


def extra(bild, f, leer):
    wx = pfad(f, WEG)[0]
    kichert = KICHERT <= f < REGNET
    if kichert:
        wx += (f // 2) % 2 * 2 - 1
    bunt_ = weich(f, TRIFFT, REGNET)
    regnet = KOMMT1 + 8 <= f < TRIFFT and f % 60 < 52
    # Regen oder Konfetti
    if regnet:
        dichte = 5 if f < TRAURIG else 3
        for k in range(dichte):
            y = 9 + (f * 0.55 + 2.3 * k) % 5
            x = wx - 6 + (12 // max(1, dichte - 1)) * k
            if y < 13.5:
                bild.rechteck(round(x), round(y), 1, 1, REGEN)
    if f >= REGNET:
        for k in range(24):
            u = f - REGNET - (3 * k) % 38
            if u < 0:
                continue
            u %= 38
            x = 32 + ((k * 19) % 59 - 29) * min(1, 0.35 + u / 26) + math.sin(u * 0.3 + k)
            y = 8 + u * 0.2
            if y < 13.5:
                bild.setze(x, y, BUNT[k % 5])
        for k in range(16):
            if f > REGNET + 24 + 3 * k:
                bild.setze((k * 13 + 4) % 64, 14, BUNT[k % 5])
    # die Wolke
    laune = "froh" if f < WEG1 - 6 or f >= TRIFFT else "traurig"
    farbe, dunkel = mischen(GRAU, ROSA, round(bunt_ * 5) / 5), mischen(GRAU_D, ROSA_D, round(bunt_ * 5) / 5)
    wolke(bild, wx, 3 + (1 if f >= REGNET and (f // 10) % 2 else 0), f, farbe, dunkel, "zu" if kichert and (f // 6) % 2 else laune)
    if f >= TRIFFT:                                     # bunte Tupfen im Bauch
        for k in range(6):
            bild.setze(wx - 6 + 2.4 * k, 6 + (1 if f >= REGNET and (f // 10) % 2 else 0), BUNT[k % 5])
    # Hase und Kind tanzen, laufen weg und kommen wieder
    tanz = lambda v: huepft(f + v, 2, 8)
    if f < KOMMT1 + 12:
        hx, kx, geht, links = 15, 25, False, False
    elif f < KOMMT2 + 8:
        p = weich(f, KOMMT1 + 12, WEG1)
        hx, kx, geht, links = 15 + 28 * p, 25 + 30 * p, 0 < p < 1, False
    elif f < REGNET + 6:                                # und vor ihr her aus dem Bild
        p = weich(f, KOMMT2 + 4, KOMMT2 + 22)
        hx, kx, geht, links = 43 + 28 * p, 55 + 28 * p, 0 < p < 1, False
    else:
        p = weich(f, REGNET + 6, REGNET + 28)
        hx, kx, geht, links = -16 + 24 * p, -6 + 24 * p, p < 1, False
    froh = f < KOMMT1 + 8 or f > REGNET + 28 or (WEG1 <= f < KOMMT2)
    hase(bild, hx, 13 - (tanz(0) if froh else 0), f, links=links, geht=geht, froh=froh)
    kind(bild, kx, 13 - (tanz(5) if froh else 0), f, links=links, geht=geht, froh=froh)
    if froh and f < KOMMT1 + 4 or f > REGNET + 28:
        note(bild, 1 if f > 100 else 40, 3 + (f // 6) % 2, (255, 235, 120))
    # die Maus mit der Konfettitüte
    if f >= MAUS_:
        mx = 66 - 20 * weich(f, MAUS_, SCHUSS - 8)
        mt = tanz(2) if f > REGNET + 6 else 0
        maus(bild, mx, 13 - mt, f, links=True)
        if f < REGNET + 6:                              # Spitztüte
            tx = round(mx) - 5
            for k in range(4):
                bild.rechteck(tx - k, 12 - k, 2 + k // 2, 1, ((255, 80, 110), (255, 230, 120))[k % 2])
    if SCHUSS <= f < TRIFFT:
        p = (f - SCHUSS) / (TRIFFT - SCHUSS)
        for k in range(7):
            q = max(0, p - 0.05 * (k % 4))
            bild.setze(38 - 5 * q + (k % 3) - 1, 8 - 3 * q + (k % 2), BUNT[k % 5])
    if f > REGNET + 30:
        herzen(bild, f, REGNET + 30, ((55, 4), (13, 3)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

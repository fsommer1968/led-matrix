"""Der große rote Pfeil zeigt nach rechts, und alle rennen nach rechts, da dreht er sich um, und alle rennen nach links, und wieder nach rechts, bis sie außer Atem sind. Da zeigt er nach oben, und alle schauen hinauf. Es zischt, und der Pfeil fliegt selbst davon und platzt zum schönsten Feuerwerk."""
import math

from szene import szene
from _beiwerk import tropfen
from _buehne import weich
from _figurinen import zittern
from _gestalten import huepft, maus
from _krimskrams import dreh, wegpunkt
from _raffen import gerafft
from _sammelsurium import baerchen
from _setzkasten import NACHT, SCHATTEN, SCHNEE, feuerblume, sternenfeld
from _fundgrube import kueken

NAME = "pfeil_sagt_wo"
TITEL = "Wo der Pfeil hinzeigt"
MODELL = "Opus 5.6"

PFEIL = ["......r...", "......rr..", "rrrrrrrrr.", "rrrrrrrrrr", "rrrrrrrrr.", "......rr..", "......r..."]
RF = {"r": (255, 50, 60)}
STERNE = sternenfeld(16, -20, 6, 62)
# (Bild, Winkel in Grad): er dreht sich in 8 Bildern
ZEIGT = ((0, 0), (52, 180), (92, 360), (134, 270))
ZISCHT, FLIEGT, PLATZT, RUNTER, UNTEN, ENDE = 158, 172, 196, 214, 236, 282


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, NACHT)
        if b is leer:
            boden(b, 0)


def boden(b, kam):
    for x, y in STERNE:
        b.setze(x, y + kam, (190, 200, 250))
    b.rechteck(0, 14 + kam, 64, 1, SCHNEE)
    b.rechteck(0, 15 + kam, 64, 1, SCHATTEN)


def winkel(f):
    w = 0.0
    for (t0, a), (t1, b) in zip(ZEIGT, ZEIGT[1:]):
        if f >= t1:
            w = a + (b - a) * weich(f, t1, t1 + 9)
    return w


def extra(bild, f, leer):
    kam = round(14 * (weich(f, FLIEGT, PLATZT) - weich(f, RUNTER, UNTEN)))
    boden(bild, kam)
    froh = f >= UNTEN
    # alle rennen, wohin er zeigt; dann stehen sie außer Atem links und rechts
    laeuft = f < ZEIGT[3][0] - 2
    links = 52 + 4 <= f < 92 + 4
    s = wegpunkt(f, ((0, -40), (50, 13), (58, 13), (90, -13), (98, -13), (128, 8), (134, 0)))
    muede = 134 <= f < 158
    for n, (art, x0) in enumerate((("baer", 9), ("maus", 20), ("kueken", 44), ("maus2", 54))):
        x = x0 + s
        rennt = laeuft and (f < 50 or 57 <= f < 90 or 97 <= f < 134)
        hop = (1 if rennt and (f // 3 + n) % 2 else 0) + (huepft(f + 3 * n, 2, 9) if froh else 0)
        y = 13 - hop + kam
        if y > 24:
            continue
        zu_ = muede and (f // 6 + n) % 3 == 0 or froh and (f // 10 + n) % 2 == 0
        if art == "baer":
            baerchen(bild, x, y, f, geht=rennt, zu_=zu_, staunt=ZISCHT <= f < PLATZT)
        elif art == "kueken":
            kueken(bild, x, y, f, links=links, geht=rennt, zu_=zu_)
        else:
            maus(bild, x, y, f, links=links or art == "maus2" and f >= 134, schal=(90, 230, 140) if art == "maus" else (255, 214, 60), zu_=zu_, versatz=9 * n)
        if muede:
            tropfen(bild, f + 4 * n, round(x) + 3, 6)
    # der Pfeil
    if f < PLATZT:
        w = winkel(f)
        y, x = 3, 31.5
        if f >= ZEIGT[3][0]:                            # aufrecht braucht er mehr Platz nach unten
            y = 3 + 1.5 * weich(f, 134, 142)
        if ZISCHT <= f < FLIEGT:
            x += zittern(f)
        if f >= FLIEGT:                                 # die Kamera steigt mit, zuletzt schwebt er oben
            y = 4.5 + round(2 * math.sin(math.pi * (f - FLIEGT) / (PLATZT - FLIEGT)))
        dreh(bild, x, y, PFEIL, RF, math.radians(w))
        if f >= ZISCHT:                                 # Feuerschweif
            lang = 2 + round(4 * weich(f, ZISCHT, FLIEGT + 6)) + (f // 2) % 2
            for k in range(lang):
                c = ((255, 255, 220), (255, 214, 60), (255, 140, 40), (230, 70, 50))[min(3, k // 2)]
                b = 3 if k < 3 else 1
                bild.rechteck(math.floor(x) - b // 2, math.floor(y) + 6 + k, b, 1, c)
    u = f - PLATZT
    if u >= 0:
        cy = 7 - 14 + kam
        feuerblume(bild, u, 32, cy, (255, 60, 80), 8, 46)
        feuerblume(bild, u - 5, 32, cy, (255, 214, 60), 5, 40)
        for n, (t, x, y, c) in enumerate(((10, 14, 0, (90, 210, 255)), (15, 50, 1, (120, 240, 130)), (42, 21, 3, (255, 120, 210)), (46, 52, 3, (255, 214, 60)), (56, 37, 4, (255, 80, 90)), (66, 21, 3, (120, 240, 130)))):
            feuerblume(bild, u - t, x, y + (kam if t > 30 else kam - 8), c, 4 if t < 30 else 3, 30)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)

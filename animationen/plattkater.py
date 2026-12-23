"""Ein riesiger Schneeball rollt über den Kater, und der liegt danach platt wie ein Blatt Papier im Schnee, die Maus holt schnell die Luftpumpe und pumpt ihn wieder auf. Doch sie pumpt zu viel, kugelrund steigt er in die Luft, dann saust er pfeifend kreuz und quer umher und landet wieder schlank neben ihr."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import draussen, huepft, scheibe, weich
from _form import oval
from _gestalten import maus
from _manege import herzen
from _pfad import pfad
from _raffen import gerafft
from _truhe import kater, katersitzt

NAME = "plattkater"
TITEL = "Der platte Kater"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE_S = (56, 116, 220), (190, 206, 246)
OR, HELL, GRUEN, DUNKEL, ROSA = (255, 140, 40), (255, 245, 230), (120, 255, 120), (20, 12, 36), (255, 90, 130)
KX = 26
KOMMT, TRIFFT, VORBEI, MAUS_, ZUPFT, PUMPE, PUMPT, VOLL, STEIGT, SAUST, LANDET, ENDE = 14, 40, 62, 66, 80, 94, 104, 160, 172, 190, 226, 254

WEG_ = [(SAUST, 30, 6), (SAUST + 7, 9, 4), (SAUST + 14, 34, 8), (SAUST + 20, 8, 8), (SAUST + 26, 34, 3), (SAUST + 31, 14, 5), (LANDET, 26, 9)]


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def dick(b, x, y, rx, ry, f, augen="auf", schwanz=True):
    """Der Kater als Kissen: Mitte (x, y), halbe Breite rx, halbe Höhe ry."""
    oval(b, x, y, rx, ry, OR)
    if ry >= 2:
        oval(b, x, y + ry * 0.55, rx * 0.6, ry * 0.4, HELL)
    for s in (-1, 1):                                   # Ohren
        ox = round(x + s * rx * 0.6)
        oy = round(y - ry * 0.85)
        b.rechteck(ox - 1, oy - 1, 3, 2, OR)
        b.setze(ox, oy - 2, OR)
    ay = round(y - ry * 0.25)
    d = max(2, round(rx * 0.4))
    for s in (-1, 1):
        ax = round(x + s * d)
        if augen == "zu":
            b.rechteck(ax - 1, ay, 2, 1, DUNKEL)
        else:
            b.rechteck(ax - 1, ay - (1 if ry > 3 else 0), 2, 2 if ry > 3 else 1, GRUEN)
            b.setze(ax if s < 0 else ax - 1, ay, DUNKEL)
    b.rechteck(round(x) - 0, ay + 1, 1, 1, ROSA)
    if schwanz:
        b.rechteck(round(x - rx) - 3, round(y) - 1, 3, 1, OR)
        b.rechteck(round(x - rx) - 4, round(y) - 3, 1, 2, OR)


def platt(b, x, f, kante=0):
    """Platt wie Papier von oben gesehen: eine flache Katzenform im Schnee; kante = die Maus hebt den Rand."""
    b.rechteck(x - 9, 12, 19, 2, OR)
    b.rechteck(x - 11, 13, 23, 1, HELL)
    for ox in (x - 6, x + 4):
        b.rechteck(ox, 11, 3, 1, OR)
    for ox in (x - 5, x + 4):
        b.rechteck(ox, 12, 2, 1, GRUEN)
        b.setze(ox + (f // 12) % 2, 12, DUNKEL)
    b.setze(x, 12, ROSA)
    for k in range(4):                                  # der Rand rechts wölbt sich hoch
        if kante:
            b.rechteck(x + 9 + k, 12 - round(kante * k / 3), 1, 2, OR)


def pumpe(b, x, f, hub):
    b.rechteck(x - 1, 8, 3, 5, (240, 60, 80))
    b.rechteck(x - 2, 13, 5, 1, (90, 90, 130))
    b.rechteck(x, 4 + hub, 1, 4 - hub, (220, 226, 250))
    b.rechteck(x - 2, 3 + hub, 5, 1, (90, 90, 130))


def extra(bild, f, leer):
    # der Kater vor dem Unglück
    if f < TRIFFT:
        kater(bild, KX, 13, f, links=True, augen="weit" if f > KOMMT + 8 else "auf")
        if KOMMT + 8 <= f:
            ausruf(bild, KX + 6, 0)
    if KOMMT <= f < VORBEI + 6:                         # der Schneeball
        x = -8 + 80 * (f - KOMMT) / (VORBEI + 6 - KOMMT)
        if f >= TRIFFT:
            platt(bild, KX, f)
        scheibe(bild, x, 7, 6.5, (250, 252, 255))
        w = f * 0.35
        for k in range(3):
            a = w + k * 2.1
            bild.rechteck(round(x + 4 * math.cos(a)), round(7 + 4 * math.sin(a)), 2, 1, SCHNEE_S)
            bild.setze(x + 2 * math.cos(a + 1), 7 + 2 * math.sin(a + 1), SCHNEE_S)
    elif VORBEI + 6 <= f < PUMPT:
        kante = 3 if ZUPFT <= f < PUMPE - 2 and (f // 5) % 2 else 0
        if f >= PUMPE + 2:
            bild.rechteck(KX + 9, 12, 36 - KX, 1, (90, 90, 130))
        platt(bild, KX, f, kante)
    elif PUMPT <= f < STEIGT:                           # Hub um Hub wird er dicker
        n = min(7, (f - PUMPT) // 8 + weich((f - PUMPT) % 8, 0, 5))
        rx = 9 - 0.5 * min(n, 3) - 0.0 * n
        ry = 1.2 + 0.72 * n
        rx = max(6.2, rx)
        bild.rechteck(KX + 3, 12, 42 - KX, 1, (90, 90, 130))    # der Schlauch
        dick(bild, KX, 13 - ry, rx, ry, f, "auf" if n < 5 or (f // 6) % 2 else "weit")
    elif STEIGT <= f < SAUST:                           # kugelrund schwebt er davon
        p = weich(f, STEIGT, SAUST)
        ry = 6.2 - 0.8 * p
        dick(bild, KX + 4 * p, max(6.8 - 0.4 * p, 0.85 * ry + 2.4), 6.2, ry, f, "auf")
    elif SAUST <= f < LANDET:                           # und nun geht die Luft wieder heraus
        x, y = pfad(f, WEG_)
        q = 1 - (f - SAUST) / (LANDET - SAUST)
        x0, y0 = pfad(f - 3, WEG_)
        for k in range(1, 5):
            bild.rechteck(round(x + (x0 - x) * (1.2 + 0.7 * k)), round(y + (y0 - y) * (1.2 + 0.7 * k)), 2 if k < 3 else 1, 1, (240, 246, 255))
        ry = 3 + 2.4 * q
        dick(bild, x, min(12.5 - ry, max(y, 0.85 * ry + 2.4)), 3.4 + 2.4 * q, ry, f, "zu", False)
    else:
        katersitzt(bild, KX, 13, f, augen="zu" if f < LANDET + 8 else "auf", maul="zunge" if f > LANDET + 12 and (f // 10) % 2 else "zu")
    # die Maus mit der Pumpe
    if f >= MAUS_:
        if f < ZUPFT:
            maus(bild, 66 - 25 * weich(f, MAUS_, ZUPFT - 2), 13 - (f // 4) % 2, f, links=True)
        elif f < PUMPE:
            maus(bild, 41, 13, f, links=True)
            if f < ZUPFT + 12:
                ausruf(bild, 41, 2)
        elif f < SAUST + 8:
            hub = 0
            if PUMPT <= f < VOLL:
                u = (f - PUMPT) % 8
                hub = round(3 * (u / 4 if u < 4 else (8 - u) / 4))
            rein = weich(f, PUMPE - 2, PUMPE + 6)
            pumpe(bild, 46, f, hub)
            maus(bild, 41 + 11 * rein, 13 - (1 if hub < 2 and PUMPT <= f < VOLL else 0), f, links=True)
            if STEIGT <= f:
                ausruf(bild, 52, 1)
        else:
            pumpe(bild, 46, f, 0)
            maus(bild, 52, 13 - (huepft(f, 2, 7) if f > LANDET + 6 else 0), f, links=True)
    if f >= LANDET + 6:
        herzen(bild, f, LANDET + 6, ((37, 6),))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

"""Es ist stockdunkel, und die Maus sieht nur zwei grüne Augen. Da platzt eine Rakete, und einen Augenblick lang ist es hell, dort drüben steht der Kater und schaut unschuldig weg und pfeift. Es wird dunkel, und bei der nächsten Rakete steht er viel näher, und bei der dritten direkt neben ihr. Sie zittert, doch da setzt er ihr nur ein Hütchen auf."""
import math

from szene import szene
from _beiwerk import ausruf, note
from _figurinen import zittern
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _sammelsurium import hut
from _schatulle import seitenkater
from _setzkasten import SCHATTEN, SCHNEE, feuerblume, herzchen

NAME = "knall_fuer_knall"
TITEL = "Zwei Augen kommen näher"
MODELL = "Opus 5.6"

DUNKEL, HELL = (6, 8, 30), (40, 60, 160)
BODEN_D, SCHATTEN_D = (30, 36, 84), (18, 22, 56)
MX = 9
PLAETZE = (54, 41, 24)                                  # hier steht der Kater bei jedem Knall (Mitte)
KNALL = (40, 92, 144)
FARBEN = ((255, 90, 120), (255, 210, 70), (110, 220, 255))
ORTE = ((30, 5), (18, 5), (44, 5))
DAUER = 24
HUT, SITZT, FEST, ENDE = 178, 194, 204, 268


def licht(f):
    """Wie hell es gerade ist, 0 bis 1."""
    if f >= HUT - 8:
        return min(1, (f - HUT + 8) / 8)
    for t in KNALL:
        if t <= f < t + DAUER:
            return 1 if f < t + DAUER - 6 else (t + DAUER - f) / 6
    return 0


def hinten(bild, f, leer):
    p = round(licht(f) * 3) / 3
    for b, q in ((leer, 0), (bild, p)):
        def m(a, c):
            return tuple(round(v + (w - v) * q) for v, w in zip(a, c))
        b.rechteck(0, 0, 64, 14, m(DUNKEL, HELL))
        b.rechteck(0, 14, 64, 1, m(BODEN_D, SCHNEE))
        b.rechteck(0, 15, 64, 1, m(SCHATTEN_D, SCHATTEN))


def extra(bild, f, leer):
    p = licht(f)
    n = sum(1 for t in KNALL if f >= t)
    fest = f >= SITZT
    # wo der Kater ist: im Dunkeln schleicht er weiter
    x = wegpunkt(f, ((KNALL[0] + DAUER, PLAETZE[0]), (KNALL[1] - 6, PLAETZE[1]), (KNALL[1] + DAUER, PLAETZE[1]), (KNALL[2] - 6, PLAETZE[2])))
    schleicht = p == 0 and KNALL[0] < f < KNALL[2]
    vorher = [list(z) for z in bild.px]
    maus(bild, MX + (zittern(f) if KNALL[1] <= f < HUT + 6 else 0), 13 - (huepft(f, 1, 9) if f >= FEST else 0), f, schal=(255, 90, 150))
    if p < 1:                                           # die Maus ist im Dunkeln nur zu ahnen
        for yy in range(5, 14):
            for xx in range(MX - 5, MX + 6):
                if bild.px[yy][xx] != vorher[yy][xx]:
                    bild.px[yy][xx] = tuple(round(v * (0.6 + 0.4 * p)) for v in bild.px[yy][xx])
    if p > 0:
        unschuldig = f < HUT - 8                        # er schaut in die Luft und pfeift
        # beim Knall steht er abgewandt da, die Augen zu, als wäre nichts, und pfeift
        seitenkater(bild, x - (1 if unschuldig else 0), 13, f, links=not unschuldig, augen="zu" if unschuldig or f >= FEST and (f // 10) % 2 == 0 else "auf", nickt=1 if HUT <= f < SITZT else 0)
        if unschuldig:
            note(bild, f, round(x) + 6, 3, (255, 235, 120))
    else:                                               # im Dunkeln leuchten nur die Augen
        offen = f % 40 not in (12, 13, 14)
        if offen and f > 6:
            for dx in (-3, 1):
                bild.rechteck(round(x) + dx, 7, 2, 2 if not schleicht or (f // 5) % 4 else 1, (110, 255, 110))
    # der Knall
    for k, t in enumerate(KNALL):
        if f < t + DAUER:
            feuerblume(bild, f - t, ORTE[k][0], ORTE[k][1], FARBEN[k], 5, DAUER + 4)
    if any(t + 3 <= f < t + DAUER - 4 for t in KNALL[1:]):
        ausruf(bild, MX - 5, 3)
    # das Hütchen
    if HUT <= f:
        q = min(1, (f - HUT) / (SITZT - HUT))
        hx = 17 + (MX - 17) * q
        hop = huepft(f, 1, 9) if f >= FEST else 0
        hut(bild, round(hx), 8 - hop if q >= 1 else round(9 - 5 * math.sin(math.pi * q) - q), "party")
    if f >= FEST:
        for k, (t, x0, y0) in enumerate(((0, 42, 4), (14, 56, 5), (26, 48, 4), (38, 59, 4), (48, 42, 5))):
            feuerblume(bild, f - FEST - t, x0, y0, FARBEN[k % 3], 4, 28)
        herzchen(bild, 16, 0 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)

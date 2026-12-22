"""Die bunte Sprungfeder steigt ganz von allein Stufe für Stufe die Treppe hinunter, der Kater schaut ihr mit großen Augen nach und macht es ihr nach, da wird sein Leib lang und länger. Er wölbt sich von Stufe zu Stufe wie die Feder, und unten vor dem Christbaum schnappt er mit einem Hopser wieder zusammen."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import huepft, weich
from _raffen import gerafft
from _requisiten import katerkopf
from _stell import zimmer
from _truhe import baumlicht, kater

NAME = "treppenkater"
TITEL = "Der Kater als Sprungfeder"
MODELL = "Opus 5.6"

WAND = (40, 40, 116)
STUFE, STUFE_D, LAEUFER = (170, 100, 70), (112, 62, 60), (226, 44, 74)
BUNT = ((255, 70, 90), (255, 190, 40), (90, 220, 110), (80, 170, 255), (220, 110, 255))
TREPPE = ((0, 17, 10), (17, 29, 12))       # (von, bis, Zeile der Trittfläche)
FEDER = ((14, 10), (23, 12), (34, 14), (45, 14))         # wo die Feder jeweils steht (x, Trittfläche)
KATZE = ((5, 10), (20, 12), (34, 14))
LOS, TAKT, STAUNT, SPRUNG, KTAKT, ZU, ENDE = 14, 22, 84, 106, 34, 174, 246


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    for b in (bild, leer):
        for x0, x1, y in TREPPE:
            b.rechteck(x0, y, x1 - x0, 14 - y, STUFE)
            b.rechteck(x1 - 1, y, 1, 14 - y, STUFE_D)
            b.rechteck(x0, y, x1 - x0, 1, LAEUFER)
            b.rechteck(x1 - 1, y, 1, 2, LAEUFER)
        b.rechteck(54, 2, 3, 1, (255, 215, 60))
        b.rechteck(55, 1, 1, 3, (255, 215, 60))


def bogenpunkt(p, a, b, hoch):
    """Punkt auf dem Bogen von Stufe a nach Stufe b; p von 0 bis 1."""
    w = p * math.pi
    m = (1 - math.cos(w)) / 2
    return a[0] + (b[0] - a[0]) * m, a[1] - 2 + (b[1] - a[1]) * m - hoch * math.sin(w), w


def feder(b, f):
    k = (f - LOS) // TAKT
    u = (f - LOS) - k * TAKT
    if f < LOS or k >= 3:
        n = 0 if f < LOS else 3
        x, y = FEDER[n]
        wippt = 1 if f >= LOS and f < LOS + 3 * TAKT + 6 and (f // 2) % 2 else 0
        for i in range(4 + wippt):
            b.rechteck(x - 2, y - 1 - i, 5, 1, BUNT[i % 5])
        return
    a, z = FEDER[k], FEDER[k + 1]
    p = min(1, u / (TAKT - 3))
    t1, t0 = min(1, 2 * p), max(0, 2 * p - 1)
    if p < 0.5:                                         # was noch auf der alten Stufe liegt
        for i in range(round(4 * (1 - 2 * p))):
            b.rechteck(a[0] - 2, a[1] - 1 - i, 5, 1, BUNT[i % 5])
    else:
        for i in range(round(4 * (2 * p - 1))):
            b.rechteck(z[0] - 2, z[1] - 1 - i, 5, 1, BUNT[i % 5])
    n = 16
    for i in range(n + 1):
        q = i / n
        if t0 <= q <= t1:
            x, y, w = bogenpunkt(q, a, z, 6)
            # jeder Ring steht quer zum Bogen
            for r in (-1.6, -0.8, 0, 0.8, 1.6):
                b.setze(x + r * math.cos(w), y - r * math.sin(w) * 0.9, BUNT[(i // 2) % 5])


def langer_kater(b, k, p, f):
    """Der Kater wölbt sich von Stufe k zur nächsten: erst greifen die Vorderpfoten hinüber, dann kommt das Hinterteil nach."""
    a, z = KATZE[k], KATZE[k + 1]
    t1, t0 = min(1, 1.7 * p), max(0, 1.7 * p - 0.7)
    o, d = (255, 140, 40), (206, 88, 24)
    n = 26
    letzte = None
    for i in range(n + 1):
        q = t0 + (t1 - t0) * i / n
        x, y, w = bogenpunkt(q, a, z, 6)
        c = d if (i // 3) % 3 == 1 else o
        b.rechteck(round(x) - 1, round(y) - 2, 3, 4, c)
        letzte = (x, y)
        if i == 0:                                      # Hinterpfoten und Schwanz
            b.rechteck(round(x) - 2, round(y) - 1, 4, 3, o)
            for j in range(4):
                b.setze(round(x) - 3 - (1 if j > 1 else 0), round(y) - 1 - j, o)
    katerkopf(b, round(letzte[0]) + 2.5, max(6, round(letzte[1]) + 1), 1)
    b.rechteck(round(letzte[0]), round(letzte[1]) + 1, 4, 1, (255, 245, 230)) if t1 >= 1 else None


def extra(bild, f, leer):
    baumlicht(bild, 55, 4, 12, f, voll=f >= ZU)
    feder(bild, f)
    if f < SPRUNG:
        staunt = STAUNT <= f < SPRUNG
        kater(bild, 8, 9, f, augen="weit" if staunt else "auf")
        if staunt:
            ausruf(bild, 16, 1)
        return
    k = (f - SPRUNG) // KTAKT
    if k < 2:
        langer_kater(bild, k, min(1, (f - SPRUNG - k * KTAKT) / (KTAKT - 2)), f)
        return
    # unten schnappt er zusammen und hüpft
    u = f - ZU
    x = 34
    hoch = round(4 * abs(math.sin(u * math.pi / 14))) if u < 14 else huepft(f, 2, 9) if u > 24 else 0
    kater(bild, x + 2 * weich(f, ZU, ZU + 10) - 1, 13 - hoch, f, augen="zu" if u > 30 and (f // 9) % 2 else "auf")
    if u > 20:
        herz(bild, 24, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 220)

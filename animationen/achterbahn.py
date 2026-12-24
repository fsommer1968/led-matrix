"""Auf dem Türchen steht eine große 8, und die Maus gibt ihr einen Schubs. Da kippt sie um, wird immer größer und ist eine Bahn mit zwei Schleifen, und ein rotes und ein blaues Auto sausen darauf im Kreis. In der Mitte krachen sie fast zusammen, da lässt das blaue das rote vor, und beide hupen fröhlich."""
import math

from szene import szene
from _beiwerk import ausruf, note
from _buehne import weich
from _figurinen import zittern
from _gestalten import maus
from _krimskrams import dreh, wegpunkt
from _raffen import gerafft
from _schwenk import flaeche
from _setzkasten import NACHT, SCHATTEN, SCHNEE, herzchen, tuerchen

NAME = "achterbahn"
TITEL = "Die Acht legt sich hin"
MODELL = "Opus 5.6"

GELB, GRAS = (255, 214, 60), (20, 96, 70)
STUPS, KIPPT, LIEGT, START, STOPP, WEITER, ENDE = 22, 28, 60, 64, 146, 172, 262
STERNE = ((4, 2), (15, 5), (55, 1), (61, 6))


ACHT = ["..yyyyy..", ".yyyyyyy.", ".yy...yy.", ".yy...yy.", "..yyyyy..", "..yyyyy..", ".yy...yy.", "yy.....yy", "yy.....yy", ".yyyyyyy.", "..yyyyy.."]


def ort(w, q, cx, cy, breit, hoch):
    """Punkt der Acht, die um den Anteil q (0 aufrecht, 1 liegend) gekippt ist."""
    lang, quer = math.sin(w), math.sin(2 * w)
    x, y = lang * breit, quer * hoch
    a = (1 - q) * math.pi / 2
    return cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a)


def acht(b, q, cx, cy, breit, hoch, dick, farbe=GELB):
    for k in range(260):
        x, y = ort(2 * math.pi * k / 260, q, cx, cy, breit, hoch)
        b.rechteck(round(x - (dick - 1) / 2), round(y - (dick - 1) / 2), dick, dick, farbe)


# Fahrt: Winkel auf der Bahn; bei 0 und bei pi liegt die Kreuzung
ROT = ((START, 0.9), (STOPP - 12, 4 * math.pi - 0.62), (STOPP, 4 * math.pi - 0.27), (WEITER - 4, 4 * math.pi - 0.27), (WEITER + 12, 4 * math.pi + 0.9), (ENDE, 4 * math.pi + 0.9 + 6.4))
BLAU = ((START, 2.1 + math.pi), (STOPP - 38, 4 * math.pi + 0.75), (STOPP - 12, 5 * math.pi - 0.62),
        (STOPP, 5 * math.pi - 0.27), (WEITER - 16, 5 * math.pi - 0.27), (WEITER - 6, 5 * math.pi - 0.62),
        (WEITER + 8, 5 * math.pi - 0.62), (WEITER + 30, 5 * math.pi + 0.9), (ENDE, 5 * math.pi + 0.9 + 5.6))


def fahrt(f, punkte):
    """Gleichmäßig zwischen den Punkten, damit die Autos nicht ruckeln."""
    if f <= punkte[0][0]:
        return punkte[0][1]
    for (t0, a), (t1, b) in zip(punkte, punkte[1:]):
        if f < t1:
            return a + (b - a) * (f - t0) / (t1 - t0)
    return punkte[-1][1]


def auto(b, w, farbe, scheibe):
    """Kleines Auto von oben, 5 lang und 5 breit mit Rädern; in den Kurven dreht es sich mit."""
    x, y = ort(w, 1, 32, 7.5, 24, 5.2)
    dx, dy = 24 * math.cos(w), 10.4 * math.cos(2 * w)
    x, y, laengs = round(x), round(y), abs(dx) >= abs(dy)
    r = (1 if dx >= 0 else -1) if laengs else (1 if dy >= 0 else -1)

    def punkt(vor, seit, c):                            # vor = in Fahrtrichtung, seit = zur Seite
        b.setze(x + (vor * r if laengs else seit), y + (seit if laengs else vor * r), c)
    for v in (-2, 2):
        for s in (-2, 2):
            punkt(v - (v > 0), s, (24, 18, 50))
    for v in range(-2, 3):
        for s in (-1, 0, 1):
            punkt(v, s, farbe)
    for s in (-1, 0, 1):
        punkt(1, s, scheibe)
    punkt(2, -1, (255, 255, 220))
    punkt(2, 1, (255, 255, 220))


def hinten(bild, f, leer):
    flaeche(leer, NACHT)


def tuerbild(b, f):
    """Der Anfang: das Türchen mit der Acht, daneben die Maus."""
    b.rechteck(0, 0, 64, 14, NACHT)
    for x, y in STERNE:
        b.setze(x, y, (190, 200, 250))
    b.rechteck(0, 14, 64, 1, SCHNEE)
    b.rechteck(0, 15, 64, 1, SCHATTEN)
    tuerchen(b, 22, 41)


def extra(bild, f, leer):
    if f < LIEGT:
        tuerbild(bild, f)
        p = weich(f, KIPPT + 10, LIEGT - 6)
        if p > 0:                                       # der Platz wird grün: von der Mitte her geht die Wiese auf
            r = 40 * p
            for y in range(16):
                for x in range(64):
                    if math.hypot(x - 31.5, (y - 7.5) * 1.6) <= r:
                        bild.px[y][x] = GRAS
        z = zittern(f) if STUPS <= f < KIPPT + 4 else 0
        g = weich(f, KIPPT + 10, LIEGT - 4)
        if f < KIPPT + 13:
            dreh(bild, 32 + z, 7, ACHT, {"y": GELB}, math.pi / 2 * weich(f, KIPPT, KIPPT + 12))
        else:
            acht(bild, 1, 31.5 + 0.5 * g, 7.5, 4.6 + 19.4 * g, 4.4 + 0.8 * g, 2 if g < 0.4 else 3)
        if f < KIPPT + 12:
            x = wegpunkt(f, ((2, 6), (18, 15), (STUPS, 18), (STUPS + 5, 15), (KIPPT + 12, 2)))
            maus(bild, x, 13, f, links=f > STUPS + 3, schal=(90, 200, 255))
        return
    bild.rechteck(0, 0, 64, 16, GRAS)
    acht(bild, 1, 32, 7.5, 24, 5.2, 3)
    if f >= START:
        wr, wb = fahrt(f, ROT), fahrt(f, BLAU)
        auto(bild, wb, (40, 90, 255), (170, 225, 255))
        auto(bild, wr, (240, 40, 60), (170, 225, 255))
    if STOPP - 6 <= f < WEITER - 18:
        ausruf(bild, 32, 0, (255, 255, 255))
    if WEITER - 10 <= f < WEITER + 18:                  # danke!
        herzchen(bild, 31, 0)
    for t, x in ((WEITER + 30, 30), (WEITER + 38, 34), (WEITER + 62, 30), (WEITER + 70, 34)):       # sie hupen sich zu
        if t <= f < t + 14:
            note(bild, f, x - 1, 1, (255, 255, 255))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)

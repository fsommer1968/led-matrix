"""Jemand im langen Mantel fährt auf Skiern genau auf eine Tanne zu, und danach läuft eine Spur vor dem Stamm vorbei und die andere dahinter, ratlos kratzt sich der Bär am Kopf. An der nächsten Tanne bleibt der Mantel hängen, und nun sieht man es: Darunter steckten zwei Mäuse, jede auf einem Ski."""
from szene import szene
from _beiwerk import BAER, BAERF, ausruf, frage
from _buehne import huepft, weich
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _schelme import fahrtwind
from _schwenk import Blick, flaeche
from _stell import zu

NAME = "zweispurig"
TITEL = "Die Spur um den Baum"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SPUR = (92, 160, 240), (238, 244, 255), (140, 160, 214)
TANNE, TANNE_H, STAMM = (0, 118, 54), (40, 176, 86), (150, 92, 56)
SKI, HUT, MANTEL, MANTEL_H = (250, 90, 40), (60, 40, 120), (110, 60, 190), (166, 120, 236)
B1, B2 = 27, 100                                        # die beiden Tannen auf der breiten Bühne
OBEN, UNTEN = 11, 15                                    # Zeilen der beiden Spuren
VORBEI, BAER_, WUNDERT, SCHWENK, DA, HAENGT, LACHT, ENDE = 58, 62, 84, 116, 134, 156, 184, 254


def hinten(bild, f, leer):
    flaeche(leer, HIMMEL)
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 8, HIMMEL)
        b.rechteck(0, 8, 64, 8, SCHNEE)


def fahrer_x(f):
    """Mitte des Mantels auf der Bühne."""
    if f < VORBEI:
        return -8 + 80 * f / VORBEI
    return 50 + 50 * min(1, max(0, f - DA) / (HAENGT - DA))


def tanne(b, x):
    for k in range(10):
        h = (0, 1, 2, 1, 2, 3, 4, 3, 4, 5)[k]
        b.rechteck(x - h, k + 1, 2 * h + 1, 1, TANNE)
        b.setze(x - h, k + 1, TANNE_H)
    b.rechteck(x - 1, 11, 2, 3, STAMM)
    b.rechteck(x - 1, 0, 3, 1, (255, 255, 255))


def mantel(b, x, f, haengt=False):
    """Großer Mantel mit Hut, 9 breit und 13 hoch."""
    x = round(x)
    y = 1
    b.rechteck(x - 2, y - 1, 5, 2, HUT)
    b.rechteck(x - 4, y + 1, 9, 1, HUT)
    if haengt:                                          # schmal und leer am Zweig
        b.rechteck(x - 1, y + 2, 4, 1, (255, 215, 80))
        for k in range(5):
            b.rechteck(x - 1, y + 3 + k, 4, 1, MANTEL)
            b.setze(x + 2, y + 3 + k, MANTEL_H)
        b.rechteck(x + 3, y + 3 + (f // 12) % 2, 1, 4, MANTEL)
        return
    b.rechteck(x - 2, y + 2, 5, 2, (20, 14, 40))        # tief im Kragen
    b.setze(x + 1, y + 2, (255, 255, 255))
    b.rechteck(x - 3, y + 4, 7, 1, (255, 215, 80))
    for k in range(8):
        h = 3 + (k > 2)
        b.rechteck(x - h, y + 5 + k, 2 * h + 1, 1, MANTEL)
        b.setze(x + h, y + 5 + k, MANTEL_H)


def ski(b, x, y):
    b.rechteck(round(x) - 4, y, 9, 1, SKI)
    b.setze(round(x) + 5, y - 1, SKI)


def extra(bild, f, leer):
    dx = 72 * weich(f, SCHWENK, DA)
    b = Blick(bild, dx)
    fx = fahrer_x(f)
    getrennt = f >= HAENGT
    mx = 0 if not getrennt else 100 + min(18, 0.9 * (f - HAENGT))
    vorn = fx if f < VORBEI else 200
    ende2 = fx if DA <= f < HAENGT else mx if getrennt else 0
    # die Spuren im Schnee
    b.rechteck(-10, OBEN, max(0, round(min(vorn, 100)) + 10), 1, SPUR)
    b.rechteck(-10, UNTEN, max(0, round(min(vorn, 100)) + 10), 1, SPUR)
    if f >= DA:
        for y in (OBEN, UNTEN):
            b.rechteck(70, y, max(0, round(ende2) - 70), 1, SPUR)
    # hinter den Tannen
    if f < VORBEI:
        mantel(b, fx, f)
        ski(b, fx, 14)
        ski(b, fx + 1, 12)
        fahrtwind(b, f, fx - 7, 4)
    elif DA <= f < HAENGT:
        mantel(b, fx, f)
        ski(b, fx, 14)
        ski(b, fx + 1, 12)
        fahrtwind(b, f, fx - 7, 4)
    if getrennt:                                        # die hintere Maus
        hops = huepft(f, 2, 8) if f > LACHT else 0
        maus(b, mx, OBEN - 1 - hops, f)
        ski(b, mx, OBEN - (1 if hops else 0))
    tanne(b, B1)
    tanne(b, B2)
    if getrennt:
        mantel(b, B2, f, haengt=True)
        hops = huepft(f + 4, 2, 8) if f > LACHT else 0
        maus(b, mx - 8 if f > HAENGT + 16 else mx - 8 * (f - HAENGT) / 16, UNTEN - 1 - hops, f, versatz=8)
        ski(b, mx - 8 if f > HAENGT + 16 else mx - 8 * (f - HAENGT) / 16, UNTEN)
        if HAENGT <= f < HAENGT + 16:
            ausruf(b, 84, 1)
    # der Bär wundert sich
    if BAER_ <= f:
        if f < SCHWENK + 10:
            bx = 70 - 24 * weich(f, BAER_, WUNDERT)
        else:
            bx = 46 + 33 * weich(f, SCHWENK + 10, HAENGT + 26)
        z = list(BAER)
        if zu(f, 48, 10) or f > LACHT and (f // 9) % 2:
            z[2] = "bbnbbbbnbb"
        if f > LACHT:
            z[5] = ".bbbkkbbb."
        if BAER_ < f < WUNDERT and (f // 4) % 2:
            z[-1] = "..bbbbbb.."
        mal(b, bx, 14, z, BAERF)
        if WUNDERT <= f < SCHWENK:
            s = (f // 5) % 2
            b.rechteck(round(bx) + 4, 3 + s, 2, 2, BAERF["b"])
            b.rechteck(round(bx) + 5, 5, 1, 4, BAERF["b"])
            frage(b, 38, 1, (255, 120, 30))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

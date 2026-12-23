"""Der Schneemann saust auf Skiern heran und springt über die Schanze, und hoch oben in der Luft fliegen seine drei Kugeln auseinander. Sie landen genau aufeinander, nur falsch herum, der Kopf ist unten und der dicke Bauch ganz oben, und die Pinguine geben ihm trotzdem die volle Punktzahl."""
import math

from szene import szene
from _beiwerk import herz
from _buehne import draussen, weich
from _figurinen import stern
from _gestalten import huepft
from _raffen import gerafft
from _schelme import fahrtwind
from _spielkiste import kleinpinguin
from _wunderkiste import spritzer

NAME = "falsch_gelandet"
TITEL = "Der Schneemann landet falsch herum"
MODELL = "Opus 5.6"

HIMMEL = (54, 118, 216)
WEISS, SCHATTEN, KOHLE, ROT, MOEHRE = (252, 253, 255), (200, 216, 248), (40, 34, 80), (240, 50, 70), (255, 130, 30)
AB, ENDEFLUG, ZIEL = 38, 112, 42                        # Absprung, letzte Landung, Platz
LANDET = {"kopf": 82, "brust": 92, "bauch": 102, "ski": 74}
WERTUNG, ENDE = 142, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        for k in range(8):                              # die Schanze
            b.rechteck(16 + k, 14 - round(0.45 * k + 0.4), 1, 4, (226, 234, 252))
            b.setze(16 + k, 14 - round(0.45 * k + 0.4), WEISS)
        b.rechteck(24, 11, 1, 3, (150, 170, 220))


def kugel(b, art, x, y, f, zu_=False, staunt=False):
    """Eine der drei Kugeln; y = unterste Zeile."""
    x, y = round(x), round(y)
    if art == "bauch":                                  # 9 breit, 5 hoch
        b.rechteck(x - 2, y - 4, 5, 5, WEISS)
        b.rechteck(x - 3, y - 3, 7, 3, WEISS)
        b.rechteck(x - 4, y - 2, 9, 1, WEISS)
        b.rechteck(x - 2, y, 5, 1, SCHATTEN)
        b.setze(x, y - 3, KOHLE)
        b.setze(x, y - 1, KOHLE)
    elif art == "brust":                                # 5 breit, 4 hoch, mit Schal
        b.rechteck(x - 2, y - 2, 5, 2, WEISS)
        b.rechteck(x - 1, y - 3, 3, 4, WEISS)
        b.rechteck(x - 1, y, 3, 1, SCHATTEN)
        b.rechteck(x - 2, y - 2, 5, 1, ROT)
        b.rechteck(x - 2, y - 1, 1, 2, ROT)
    else:                                               # 5 breit, 5 hoch, mit Hütchen
        b.rechteck(x - 2, y - 2, 5, 2, WEISS)
        b.rechteck(x - 1, y, 3, 1, SCHATTEN)
        b.rechteck(x - 1, y - 3, 3, 1, WEISS)
        b.rechteck(x - 2, y - 3, 5, 1, KOHLE)           # Krempe
        b.rechteck(x - 1, y - 4, 3, 1, KOHLE)
        if not zu_:
            b.setze(x - 1, y - 2, KOHLE)
            b.setze(x + 1, y - 2, KOHLE)
        b.rechteck(x, y - 1, 3, 1, MOEHRE)


def anfahrt(f):
    """Ort auf dem Boden und auf der Schanze."""
    x = -6 + 29 * (f / AB) ** 1.25
    y = 13 - max(0, min(3, 0.45 * (x - 16) + 0.4)) if x > 16 else 13
    return x, y


def flug(f, art):
    """Bahn eines Teils nach dem Absprung; der Kopf fliegt am weitesten hinauf und kommt doch zuerst herunter."""
    x0, y0 = anfahrt(AB)
    start = {"ski": 0, "bauch": 1, "brust": 6, "kopf": 10}[art]
    ende = {"ski": 13, "kopf": 12, "brust": 7, "bauch": 4}[art]
    p = min(1, (f - AB) / (LANDET[art] - AB))
    hoch = {"ski": 3, "kopf": 0.6, "brust": 2.2, "bauch": 3.6}[art]
    x = x0 + (ZIEL - x0) * p
    y = (y0 - start) + (ende - (y0 - start)) * p - 4 * hoch * p * (1 - p)
    versatz = {"ski": 0, "kopf": 5, "brust": 0, "bauch": -6}[art] * math.sin(math.pi * p)
    return x + versatz, max({"kopf": 4, "brust": 3, "bauch": 4, "ski": 1}[art], y)


def ski(b, x, y):
    b.rechteck(round(x) - 4, round(y), 9, 1, (255, 200, 50))
    b.setze(round(x) + 5, round(y) - 1, (255, 200, 50))


def extra(bild, f, leer):
    # Jury
    zeigt = f >= WERTUNG
    for k, x in enumerate((52, 60)):
        kleinpinguin(bild, x, 13 - (huepft(f + 5 * k, 1, 10) if zeigt else 0), f, links=True, versatz=9 * k, froh=zeigt)
        if f >= WERTUNG + 6 * k:
            q = weich(f, WERTUNG + 6 * k, WERTUNG + 6 * k + 6)
            y = round(8 - 7 * q)
            bild.rechteck(x - 3, y - 1, 7, 7, (120, 60, 180))
            stern(bild, x, y + 2)
    if f < AB:                                          # er kommt angesaust
        x, y = anfahrt(f)
        ski(bild, x, y)
        kugel(bild, "bauch", x, y - 1, f)
        kugel(bild, "brust", x, y - 5, f)
        kugel(bild, "kopf", x, max(4, y - 8), f)
        fahrtwind(bild, f, round(x) - 6, 7, 3, 6)
        return
    wackelt = 0
    if ENDEFLUG <= f < ENDEFLUG + 26:
        wackelt = round(1.6 * math.sin((f - ENDEFLUG) * 0.7) * (1 - (f - ENDEFLUG) / 26))
    ski(bild, *flug(f, "ski"))
    for art in ("bauch", "brust", "kopf"):
        x, y = flug(f, art)
        if art != "kopf" and f >= ENDEFLUG:
            x += wackelt * (2 if art == "bauch" else 1)
        zu_ = art == "kopf" and (LANDET["brust"] <= f < ENDEFLUG + 10 or f % 50 in (12, 13, 14) or f >= WERTUNG + 10 and (f // 10) % 2)
        kugel(bild, art, x, y, f, zu_=zu_)
    for t in LANDET.values():
        spritzer(bild, ZIEL, 12, f - t, WEISS, 5, 1.8, 10)
    if f >= WERTUNG + 16:
        herz(bild, 33, 3 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)

"""Die Maus hält das kleine Gespenst für ein Betttuch und steckt es in die Waschmaschine, und eine rote Socke rutscht mit hinein, es dreht sich und dreht sich, und heraus kommt ein rosa Gespenst. Erst erschrickt es, dann gefällt es sich so gut, dass die anderen auch hineinwollen, und zuletzt schweben lauter bunte Gespenster durch die Silvesternacht."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import NACHT, draussen, huepft, scheibe, weich
from _figurinen import bogen
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import bluete
from _wunderkiste import geist

NAME = "geisterwaesche"
TITEL = "Die Geisterwäsche"
MODELL = "Opus 5.6"

ROSA, BLAU, GRUEN = (255, 120, 180), (100, 180, 255), (130, 240, 120)
TUCH = ["wwwwwww", "wwwwwww", "wwwwwww", "wwwwwww", "wwwwwww", "wwwwwww", "w.www.w"]
SOCKE = ["ww..", "rr..", "rr..", "rrrr", ".rrr"]
ZIEHT, HINEIN, SOCKE_REIN, DREHT, HERAUS, GEFAELLT, ANDERE, DREHT2, FERTIG, ENDE = 30, 42, 56, 68, 108, 134, 150, 178, 200, 254
MX, MY = 51, 8                                          # Mitte des Bullauges


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for b in (bild, leer):                              # die Wäscheleine
        b.rechteck(2, 3, 1, 11, (170, 120, 90))
        b.rechteck(24, 3, 1, 11, (170, 120, 90))
        b.rechteck(3, 3, 21, 1, (150, 160, 210))
    for t, x, y, c in ((70, 13, 8, (255, 220, 70)), (80, 34, 5, (255, 100, 90)), (182, 34, 5, (120, 230, 255))):
        bluete(bild, f, t, x, y, c, NACHT, 4)


def maschine(b, f, farbe, laeuft, offen):
    dx = (f // 2) % 2 if laeuft else 0
    x0 = MX - 7 + dx
    b.rechteck(x0, 1, 15, 13, (224, 230, 250))
    b.rechteck(x0, 13, 15, 1, (150, 160, 210))
    b.rechteck(x0 + 1, 2, 4, 1, (90, 200, 255))
    b.setze(x0 + 11, 2, (255, 70, 90) if laeuft else (110, 230, 120))
    b.setze(x0 + 13, 2, (255, 210, 60))
    scheibe(b, MX + dx, MY, 4.4, (120, 132, 190))
    scheibe(b, MX + dx, MY, 3.4, (40, 90, 190) if not offen else (30, 34, 90))
    if laeuft:                                          # es dreht sich
        w = f * 0.42
        for k, c in enumerate(farbe):
            a = w + 2 * math.pi * k / len(farbe)
            scheibe(b, MX + dx + 1.7 * math.cos(a), MY + 1.7 * math.sin(a), 1.2, c)


def extra(bild, f, leer):
    laeuft = DREHT <= f < HERAUS - 6 or DREHT2 <= f < FERTIG - 4
    offen = f < DREHT or HERAUS - 6 <= f < DREHT2 or f >= FERTIG - 4
    farbe = ((255, 255, 255), (240, 40, 60)) if f < DREHT + 16 else (ROSA, ROSA) if f < HERAUS else (BLAU, GRUEN)
    maschine(bild, f, farbe, laeuft, offen)
    # das Gespenst auf der Leine sieht aus wie ein Betttuch
    if f < ZIEHT:
        mal(bild, 13.5, 10, TUCH, {"w": (255, 255, 255)})
        bild.setze(10, 3, (255, 90, 90))
        bild.setze(16, 3, (255, 90, 90))
        if 18 < f:                                      # da blinzelt es
            bild.rechteck(11, 6, 1, 2, (40, 30, 90))
            bild.rechteck(15, 6, 1, 2, (40, 30, 90))
    elif f < HINEIN + 12:
        p = weich(f, ZIEHT, HINEIN + 10)
        x, y = bogen(p, 13, 11, MX, 12, 1.5)
        if p < 0.9:
            geist(bild, x, y, f, schreck=True)
        else:
            scheibe(bild, MX, MY, 2.4, (255, 255, 255))
    # die Socke
    if f < SOCKE_REIN:
        mal(bild, 35, 13, SOCKE, {"r": (240, 40, 60), "w": (255, 255, 255)})
    elif f < DREHT:
        x, y = bogen((f - SOCKE_REIN) / 10, 35, 13, MX, 10, 3)
        if f < SOCKE_REIN + 10:
            mal(bild, x, y, SOCKE, {"r": (240, 40, 60), "w": (255, 255, 255)})
    # heraus kommt ein rosa Gespenst
    if f >= HERAUS:
        q = weich(f, HERAUS, HERAUS + 18)
        x = MX - 38 * q
        if f >= ANDERE:
            x = 13 - 4 * weich(f, FERTIG - 20, FERTIG)
        y = 12 - 5 * math.sin(math.pi * q) + round(math.sin(f * 0.16) * 0.9)
        schwebt = 1.5 * math.sin(f * 0.1) if f > GEFAELLT else 0
        if q > 0.08:
            geist(bild, x + schwebt, y, f, ROSA, schreck=HERAUS + 16 <= f < GEFAELLT, froh=f >= GEFAELLT)
        if HERAUS + 18 <= f < GEFAELLT:
            ausruf(bild, 20, 5, (255, 235, 120))
    # die anderen wollen auch
    for k, (von, c, ziel) in enumerate((((30, -4), BLAU, 19), ((36, -4), GRUEN, 29))):
        if ANDERE + 8 * k <= f < DREHT2:
            p = weich(f, ANDERE + 8 * k, ANDERE + 8 * k + 18)
            x, y = von[0] + (MX - von[0]) * p, -1 + 13 * p
            if p < 0.9:
                geist(bild, x, y, f, froh=True, versatz=5 * k)
            else:
                scheibe(bild, MX, MY, 2.4, (255, 255, 255))
        elif f >= FERTIG:
            p = weich(f, FERTIG + 7 * k, FERTIG + 7 * k + 16)
            if p > 0.08:
                x = MX + (ziel - MX) * p
                y = 12 - 5 * math.sin(math.pi * p) + round(math.sin(f * 0.16 + 2 * k + 2) * 0.9)
                geist(bild, x + 1.2 * math.sin(f * 0.1 + k) * p, y, f, c, froh=True, versatz=5 * k)
    # die Maus
    if f < DREHT:
        mx = 6 + 22 * weich(f, ZIEHT + 4, HINEIN + 10)
    else:
        mx = 28 + 9 * weich(f, DREHT + 6, DREHT + 24)
    maus(bild, mx, 13 - (huepft(f, 1, 8) if f > FERTIG + 24 else 0), f, links=HERAUS + 12 < f < ANDERE or f > FERTIG + 18)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

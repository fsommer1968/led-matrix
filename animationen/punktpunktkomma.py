"""Die erste Rakete platzt und lässt einen Punkt am Himmel stehen, die zweite noch einen Punkt, dann kommt ein Komma und dann ein Strich. Die Maus schaut verdutzt, da saust die letzte Rakete im Kreis herum, und fertig ist das Mondgesicht, und es lacht und zwinkert ihr zu."""
import math

from szene import szene
from _beiwerk import frage
from _buehne import scheibe
from _gestalten import huepft, maus
from _raffen import gerafft
from _sammelsurium import baerchen
from _setzkasten import feuerblume, nacht

NAME = "punktpunktkomma"
TITEL = "Fertig ist das Mondgesicht"
MODELL = "Opus 5.6"

GELB, HELL, DUNKEL, BACKE = (255, 224, 90), (255, 250, 210), (90, 50, 90), (255, 160, 120)
MX, MY, R = 32, 6, 5.3
PUNKT1, PUNKT2, KOMMA, STRICH, RATLOS, KREIS, RUND, VOLL, ENDE = 26, 50, 74, 98, 108, 128, 162, 170, 254


def hinten(bild, f, leer):
    nacht(bild, leer, ((3, 3), (15, 1), (21, 7), (45, 3), (54, 1), (61, 6)))


def zeichen(b, f, farbe):
    """Punkt, Punkt, Komma, Strich: so viel davon, wie schon geplatzt ist."""
    zwinkert = f >= VOLL + 20 and (f - VOLL) % 40 < 9
    if f >= PUNKT1:
        if zwinkert:
            b.rechteck(28, 4, 3, 1, farbe)
        else:
            b.rechteck(29, 3, 2, 2, farbe)
    if f >= PUNKT2:
        b.rechteck(34, 3, 2, 2, farbe)
    if f >= KOMMA:
        b.rechteck(32, 5, 1, 2, farbe)
        b.setze(31, 7, farbe)
    if f >= STRICH:
        if f < VOLL + 6:
            b.rechteck(30, 9, 5, 1, farbe)
        else:                                           # aus dem Strich wird ein Lachen
            b.rechteck(30, 9, 5, 1, farbe)
            b.setze(29, 8, farbe)
            b.setze(35, 8, farbe)


def rakete(b, punkte, dick=True):
    """Rakete mit Feuerschweif; punkte = ihre Orte, der vorderste zuerst."""
    farben = ((255, 255, 255), (255, 255, 255), (255, 214, 60), (255, 130, 40), (220, 70, 40))
    for (x, y), c in reversed(list(zip(punkte, farben))):
        b.setze(x, y, c)
        if dick and c[2] > 50:
            b.setze(x, y + 1, c)


def extra(bild, f, leer):
    # der Mond: erst nur die Linie, dann ausgemalt
    p = min(1, max(0, (f - KREIS) / (RUND - KREIS)))
    if f >= VOLL:
        scheibe(bild, MX, MY, R, GELB if f >= VOLL + 4 else HELL)
        bild.setze(28, 7, BACKE)
        bild.setze(36, 7, BACKE)
    elif p > 0:
        for y in range(MY - 6, MY + 7):
            for x in range(MX - 6, MX + 7):
                d = math.hypot(x - MX, y - MY)
                if 4.5 < d <= R + 0.2 and (math.atan2(x - MX, MY - y) % (2 * math.pi)) <= 2 * math.pi * p:
                    bild.setze(x, y, GELB)
    zeichen(bild, f, DUNKEL if f >= VOLL else GELB)
    # vier Raketen steigen auf, zwei von der Maus, zwei vom Bären, und platzen an ihrem Platz
    for t, x0, x, y, c in ((PUNKT1, 14, 29.5, 3.5, (255, 110, 130)), (PUNKT2, 50, 34.5, 3.5, (110, 210, 255)), (KOMMA, 14, 32, 6, (130, 240, 140)), (STRICH, 50, 32, 9, (255, 150, 220))):
        u = f - t + 16
        if 0 <= u < 16:
            q = u / 16
            rakete(bild, [(x0 + (x - x0) * w, 11 + (y - 11) * (1 - (1 - w) ** 2)) for w in (max(0, q - 0.055 * k) for k in range(5))])
        elif 16 <= u < 24:                              # kurzer Kranz aus Funken
            for k in range(8):
                w = k * math.pi / 4
                r = 2.4 + (u - 16) * 0.2
                bild.setze(x + r * math.cos(w), y + r * math.sin(w), c)
    # die letzte Rakete saust im Kreis
    if KREIS - 14 <= f < KREIS:
        q = (f - KREIS + 14) / 14
        rakete(bild, [(14 + 18 * w, max(0, 11 - 10 * w - 2 * math.sin(w * math.pi))) for w in (max(0, q - 0.06 * k) for k in range(5))])
    elif KREIS <= f < RUND:
        rakete(bild, [(MX + (R + 0.6) * math.cos(w), MY + (R + 0.3) * math.sin(w)) for w in (-math.pi / 2 + 2 * math.pi * p - 0.17 * k for k in range(5))], False)
    froh = f >= VOLL + 6
    maus(bild, 9, 13 - (huepft(f, 2, 10) if froh else 0), f, zu_=froh and (f // 10) % 2 == 0)
    baerchen(bild, 55, 13 - (huepft(f, 1, 9) if froh else 0), f, froh=froh, staunt=KREIS <= f < VOLL)
    if RATLOS <= f < KREIS - 14:
        frage(bild, 9, 2)
        frage(bild, 54, 0)
    for n, (x, c) in enumerate(((19, (255, 110, 130)), (45, (110, 210, 255)), (19, (130, 240, 140)))):
        feuerblume(bild, f - VOLL - 14 - 22 * n, x, 4, c, 3, 28)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 185)

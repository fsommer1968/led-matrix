"""Alle Raketen fliegen am Mond vorbei, und eine macht einen Bogen um ihn herum, da sieht man, wer hinterm Mond wohnt, dort sitzt ein kleiner Bär im Sessel unter seiner Lampe und liest und weiß von nichts. Die Rakete tippt ihn an, er setzt sich ein Hütchen auf, klettert über den Rand nach vorn und staunt mit offenem Mund über das Feuerwerk."""
from szene import szene
from _beiwerk import ausruf
from _buehne import scheibe, weich
from _pfad import pfad
from _raffen import gerafft
from _sammelsurium import baerchen, hut
from _schwenk import Blick, flaeche
from _strahlen import strahlen

NAME = "hinterm_mond"
TITEL = "Der Bär hinterm Mond"
MODELL = "Opus 5.6"

NACHT = (12, 14, 66)
MOND, MOND_D, MOND_H = (255, 236, 170), (222, 190, 120), (255, 252, 226)
SESSEL, SESSEL_D, LAMPE, BUCH = (220, 60, 110), (160, 30, 90), (255, 220, 100), (110, 220, 255)
FLIEGT, SCHWENK, DORT, TIPPT, HUT, STEHT, KLETTERT, OBEN, ENDE = 48, 58, 92, 118, 136, 146, 156, 196, 254
MX, MY, MR = 40, 9, 7.5                                 # der Mond
BX = 67                                                 # der Bär in seinem Sessel, hinterm Mond


def mondrund(b):
    scheibe(b, MX, MY, MR, MOND)
    for dx, dy, r in ((-3, -2, 1.4), (2, 2, 1.8), (-2, 4, 0.9), (3, -4, 0.7)):
        scheibe(b, MX + dx, MY + dy, r, MOND_D)
    b.rechteck(MX - 4, MY - 6, 3, 1, MOND_H)


def stube(b, f):
    """Der Wohnplatz auf der Rückseite: eine kleine Terrasse am Mond mit Lampe und Regal."""
    b.rechteck(MX + 6, 14, 42, 1, MOND)
    b.rechteck(MX + 8, 15, 40, 1, MOND_D)
    b.rechteck(BX + 7, 3, 1, 11, (190, 130, 90))        # die Stehlampe
    b.rechteck(BX + 5, 2, 5, 2, LAMPE)
    b.rechteck(BX + 4, 3, 7, 1, LAMPE)
    b.rechteck(BX + 13, 4, 8, 10, (170, 100, 80))       # das Bücherregal
    for r in range(3):
        for k in range(6):
            b.rechteck(BX + 14 + k, 5 + 3 * r, 1, 2, ((255, 90, 90), (110, 210, 255), (255, 220, 90), (130, 230, 120))[(k + r) % 4])


def sessel(b, f, sitzt):
    b.rechteck(BX - 5, 5, 11, 9, SESSEL_D)
    b.rechteck(BX - 5, 9, 2, 5, SESSEL)
    b.rechteck(BX + 4, 9, 2, 5, SESSEL)
    if not sitzt:
        b.rechteck(BX - 3, 11, 7, 3, SESSEL)


def feuer(b, f):
    """Das Feuerwerk vor dem Mond, links auf der Bühne."""
    farben = (((255, 90, 120), (255, 220, 120)), ((120, 230, 255), (255, 255, 255)), ((140, 255, 140), (255, 240, 130)), ((255, 140, 220), (255, 220, 250)))
    orte = ((10, 5), (24, 6), (6, 9), (18, 4))
    if f < DORT:
        zeiten = ((0, 12), (1, 30), (2, 46))
    else:
        zeiten = tuple((k % 4, KLETTERT + 26 + 11 * k) for k in range(8))
        orte = ((10, -4), (24, -2), (7, 1), (18, -5))
    for k, t in zeiten:
        x, y = orte[k]
        u = f - t + 10
        if 0 <= u < 10:
            unten = 15 if f < DORT else 6
            b.setze(x, unten - (unten - y) * u / 10, (255, 230, 160))
            b.setze(x, unten + 1 - (unten - y) * u / 10, (255, 140, 60))
        strahlen(b, f, t, x, y, farben[(k + (t % 3)) % 4], 5)


def hinten(bild, f, leer):
    flaeche(leer, NACHT)
    dx = 32 * weich(f, SCHWENK, DORT) - 32 * weich(f, KLETTERT + 4, OBEN - 6)
    dy = -9 * weich(f, KLETTERT + 4, OBEN - 6)          # am Ende rückt der Mond nach unten, damit der Bär daraufpasst
    b = Blick(bild, dx, dy)
    b.rechteck(-10, -10, 120, 40, NACHT)
    for x, y in ((3, 2), (14, 12), (30, 1), (52, 3), (57, 6), (62, 1), (90, 2), (33, 13), (21, -3), (58, -3), (44, -4)):
        b.setze(x, y, (150, 160, 230))
    feuer(b, f)
    stube(b, f)
    sitzt = f < STEHT
    sessel(b, f, sitzt)
    mondrund(b)
    # der kleine Bär
    if f < STEHT:
        wach = f >= TIPPT
        baerchen(b, BX, 11, f, staunt=TIPPT <= f < HUT)
        if f < TIPPT + 4:                               # er liest
            b.rechteck(BX - 3, 9, 7, 4, BUCH)
            b.rechteck(BX, 9, 1, 4, (255, 255, 255))
        if f >= HUT:
            hut(b, BX, 4, "party")
        if wach and f < HUT:
            ausruf(b, BX - 7, 0)
    else:
        weg = ((STEHT, BX, 11), (STEHT + 6, BX - 7, 13), (KLETTERT + 6, 54, 13), (KLETTERT + 14, 48, 8), (KLETTERT + 24, 45, 3), (KLETTERT + 32, MX, 1))
        x, y = pfad(f, weg)
        oben = f >= KLETTERT + 32
        baerchen(b, x, y - (0 if oben else (f // 4) % 2), f, geht=not oben, staunt=oben and (f // 26) % 2 == 0, froh=oben and (f // 26) % 2 == 1)
        hut(b, x, y - 7 - (0 if oben else (f // 4) % 2), "party")
    # die neugierige Rakete fliegt um den Mond herum
    if FLIEGT <= f < TIPPT + 12:
        weg = ((FLIEGT, 14, 17), (FLIEGT + 12, 22, 4), (FLIEGT + 22, 34, 0), (FLIEGT + 32, 50, 1), (DORT + 8, 56, 5), (TIPPT - 8, 59, 6), (TIPPT - 2, 62, 7), (TIPPT, 62, 7), (TIPPT + 12, 56, -6))
        for k in range(6):
            x, y = pfad(f - k * 1.6, weg)
            c = ((255, 80, 90), (255, 255, 255), (255, 255, 255), (255, 200, 60), (255, 130, 40), (130, 60, 80))[k]
            if k < 3:
                b.rechteck(round(x) - (k > 0), round(y), 1 + (k > 0), 2, c)
            else:
                b.setze(x, y + 1, c)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten), 208)

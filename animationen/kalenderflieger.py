"""Am letzten Abend des Jahres hängt nur noch ein einziges Blatt am Kalender, die Maus reißt es ab, faltet einen Papierflieger daraus und steigt auf. Sie segelt durch das Fenster hinaus und mitten durch das Feuerwerk, und als sie wieder hereinkommt und landet, hängt ein dicker neuer Kalender an der Wand."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import NACHT, SCHNEE, weich
from _figurinen import bogen
from _form import mal
from _gestalten import MAUS, MF, huepft, maus
from _kabinett import wisch
from _raffen import gerafft
from _stell import zimmer
from _strahlen import strahlen
from basis import Bild

NAME = "kalenderflieger"
TITEL = "Der Kalenderflieger"
MODELL = "Opus 5.6"

WAND = (74, 46, 104)
FX, FY, FB, FH = 30, 1, 28, 10                          # das große offene Fenster
REISST, AB, FALTET, FLIEGER, AUF, RAUS, ZURUECK, LANDET, ENDE = 18, 26, 36, 58, 70, 96, 176, 210, 254
FLIEGERF = {"w": (255, 255, 255), "d": (176, 192, 236), "r": (255, 80, 100)}
PAPIER = ["w.........", "wwww......", "wwwwwwww..", ".rddwwwwww", "...dd....."]


def stube(b):
    zimmer(b, b, WAND, (150, 92, 70), (92, 52, 60))
    b.rechteck(FX - 1, FY - 1, FB + 2, FH + 2, (214, 150, 100))
    b.rechteck(FX, FY, FB, FH, NACHT)
    b.rechteck(FX - 2, FY + FH, FB + 4, 1, (240, 190, 140))


def draussen(b, f):
    b.rechteck(0, 0, 64, 16, NACHT)
    s = (f - RAUS) * 0.5
    for k in range(6):                                  # verschneite Dächer ziehen vorbei
        x = round(68 + 19 * k - s) % 114 - 24
        b.rechteck(x + 2, 13, 9, 1, SCHNEE)
        b.rechteck(x, 14, 13, 1, SCHNEE)
        b.rechteck(x + 1, 15, 11, 1, ((150, 70, 110), (80, 90, 180), (170, 90, 80))[k % 3])
        b.rechteck(x + 5, 15, 2, 1, (255, 220, 110))


def hinten(bild, f, leer):
    stube(bild)
    stube(leer)
    if f >= RAUS:
        neu = Bild()
        draussen(neu, f)
        wisch(bild, neu, weich(f, RAUS, RAUS + 8))
    if f >= ZURUECK:
        neu = Bild()
        stube(neu)
        wisch(bild, neu, weich(f, ZURUECK, ZURUECK + 8))


def kalender(b, neu):
    """Der alte Kalender hat nur noch sein letztes Blatt, der neue ist dick und bunt."""
    b.setze(9, 0, (230, 236, 255))
    b.rechteck(5, 1, 9, 2, (235, 45, 70))
    if neu:
        b.rechteck(5, 3, 9, 6, (255, 255, 255))
        b.rechteck(14, 2, 2, 8, (190, 204, 240))        # so dick ist er
        b.rechteck(6, 9, 10, 1, (150, 168, 220))
        for k, c in enumerate(((255, 190, 40), (90, 170, 255), (90, 210, 110))):
            b.rechteck(6 + 3 * k, 5, 1, 2, c)


def blatt(b, x, y):
    b.rechteck(round(x) - 4, round(y) - 5, 9, 6, (255, 255, 255))
    b.rechteck(round(x) - 1, round(y) - 3, 3, 2, (255, 80, 100))


def flieger(b, x, y, f, links=False, mitmaus=True):
    if mitmaus:
        z = list(MAUS[:4])
        if (f // 11) % 4 == 0:
            z[2] = z[2].replace("k", "b")
        mal(b, x - (1 if not links else -1), y - 3, z, MF, links)
    mal(b, x, y, PAPIER, FLIEGERF, links)


def extra(bild, f, leer):
    innen = f < RAUS + 5 or f >= ZURUECK + 4
    if innen:
        kalender(bild, f >= RAUS + 5)
    if f < AB:                                          # das letzte Blatt hängt noch
        zupft = 1 if REISST <= f and (f // 2) % 2 else 0
        blatt(bild, 9, 8 + zupft)
    if f < FLIEGER:
        # die Maus hüpft hoch, reißt es ab und faltet es
        hoch = 3 * weich(f, 10, REISST) - 3 * weich(f, AB, AB + 6)
        maus(bild, 18, 13 - round(hoch), f, links=True)
        if AB <= f < FALTET:
            p = weich(f, AB, FALTET - 1)
            blatt(bild, 9, 8 + 5 * p)
        elif FALTET <= f:
            u = (f - FALTET) / (FLIEGER - FALTET)
            if u < 0.35:                                # erst halb, dann schräg, dann ein Flieger
                bild.rechteck(5, 11, 9, 3, (255, 255, 255))
                bild.rechteck(5, 13, 9, 1, (176, 192, 236))
            elif u < 0.7:
                for k in range(4):
                    bild.rechteck(5 + k, 10 + k, 8 - 2 * k + 1, 1, (255, 255, 255) if k % 2 == 0 else (176, 192, 236))
            else:
                mal(bild, 9, 13, PAPIER, FLIEGERF)
    elif f < AUF:                                       # sie steigt auf
        p = weich(f, FLIEGER, AUF - 2)
        mal(bild, 9, 13, PAPIER, FLIEGERF)
        x, y = bogen(p, 18, 13, 8, 10, 1)
        maus(bild, x, y, f, links=p < 0.7)
    elif f < RAUS + 5:
        p = weich(f, AUF, RAUS + 8)
        flieger(bild, 9 + 42 * p, 13 - 4.4 * p + 1.2 * math.sin(f * 0.3), f)
    elif f < ZURUECK + 4:                               # mitten durch das Feuerwerk
        q = (f - RAUS - 5) / (ZURUECK - RAUS)
        x = 30 + 10 * math.sin(q * 6.3 - 1.2)
        y = 10 + 1.6 * math.sin(f * 0.13)
        for t, bx, c in ((11, 54, ((255, 235, 240), (255, 70, 110))), (25, 9, ((255, 250, 210), (255, 180, 40))), (39, 55, ((225, 245, 255), (90, 170, 255))), (52, 9, ((230, 255, 225), (100, 230, 110)))):
            strahlen(bild, f, RAUS + t, bx, 5, c, r=5, grund=NACHT, dauer=24)
        flieger(bild, x, y, f)
        for k in range(3):
            bild.rechteck(round(x) - 8 - 3 * k, round(y) - 1 + k % 2, 2, 1, (150, 170, 230))
    elif f < LANDET:                                    # herein und hinunter auf den Boden
        p = weich(f, ZURUECK - 4, LANDET)
        flieger(bild, 58 - 28 * p, 9 + 4 * p - 1 * math.sin(math.pi * p), f, links=True)
    else:
        mal(bild, 30, 13, PAPIER, FLIEGERF, True)
        p = weich(f, LANDET, LANDET + 8)
        x, y = bogen(p, 31, 10, 21, 13, 1)
        freut = f >= LANDET + 12
        maus(bild, x, y - (huepft(f, 2, 8) if freut else 0), f, links=True, zu_=freut and (f // 8) % 2)
        if LANDET + 4 <= f < LANDET + 24:
            ausruf(bild, 22, 1)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)

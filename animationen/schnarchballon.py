"""Der Bär verschläft Silvester, und bei jedem Schnarcher bläst er den roten Luftballon an seiner Nase ein Stück größer auf, die Maus hält sich daran fest und schwebt hinauf bis zum Feuerwerk. Da platzt der Ballon, und sie landet weich auf dem dicken Bauch, und der Bär schläft einfach weiter."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _form import oval
from _gestalten import maus
from _raffen import gerafft
from _schwenk import Blick, flaeche
from _stell import platzer
from _strahlen import strahlen

NAME = "schnarchballon"
TITEL = "Der geschnarchte Ballon"
MODELL = "Opus 5.6"

NACHT, SCHNEE, SCHATTEN = (20, 28, 104), (228, 236, 252), (126, 142, 200)
FELL, FELL_H, NASE = (190, 114, 54), (244, 198, 136), (24, 14, 34)
ROT, ROT_H = (240, 40, 60), (255, 190, 190)
NX = 18                                                 # hier ist die Nase
PUSTER = (18, 44, 70, 94)                               # hier pustet er
GREIFT, STEIGT, OBEN, PLATZT, BAUCH, ENDE = 108, 122, 172, 190, 208, 254
FEUER = ((138, 12, -8), (146, 50, -12), (156, 22, -17), (164, 52, -20), (174, 9, -22), (182, 46, -24), (192, 20, -18))
FARBEN = ((255, 220, 80), (110, 210, 255), (255, 130, 220), (150, 240, 130), (255, 150, 60), (120, 200, 255), (255, 90, 130))


def kamera(f):
    """Oberste Zeile des Blicks: 0 am Boden, -24 oben am Himmel."""
    return -24 * (weich(f, STEIGT + 4, OBEN) - weich(f, PLATZT + 2, BAUCH))


def hinten(bild, f, leer):
    flaeche(leer, NACHT)
    bild.rechteck(0, 0, 64, 16, NACHT)
    b = Blick(bild, 0, kamera(f))
    b.rechteck(0, 14, 64, 1, SCHNEE)
    b.rechteck(0, 15, 64, 3, SCHATTEN)
    for k in range(9):                                  # Sterne weiter oben
        b.setze((k * 23 + 5) % 64, -4 - (k * 7) % 22, (170, 180, 230))
    for (t, x, y), c in zip(FEUER, FARBEN):
        strahlen(b, f, t, x, y, ((255, 250, 210), c), 5, NACHT, 30)


def baer(b, f, atem, delle=0):
    """Der Bär liegt auf dem Rücken, Kopf links, der runde Bauch hebt sich."""
    oval(b, 37, 10.5 - 0.4 * atem + delle * 0.5, 11, 3.6 + 0.6 * atem - delle * 0.5, FELL)
    oval(b, 37, 9 - 0.8 * atem + delle, 6, 2 + 0.6 * atem - delle * 0.5, FELL_H)
    for x in (47, 51):                                  # die Füße ragen auf
        b.rechteck(x, 7, 3, 6, FELL)
        b.rechteck(x, 7, 3, 1, FELL_H)
    oval(b, 22, 10, 5, 3.6, FELL)
    b.rechteck(25, 6, 3, 2, FELL)                       # Ohr
    b.setze(26, 7, FELL_H)
    b.rechteck(16, 8, 4, 3, FELL_H)                     # Schnauze nach oben
    b.rechteck(NX - 1, 7, 2, 1, NASE)
    b.rechteck(22, 9, 3, 1, NASE)                       # geschlossenes Auge
    b.rechteck(17, 12, 3, 1, NASE if atem > 0.5 else FELL_H)


def ballon(b, x, y, r, schnur=0):
    """Ballon, unterster Punkt bei (x, y)."""
    if r < 0.6:
        b.setze(x, y, ROT)
        return
    oval(b, x, y - r, r * 0.92, r, ROT)
    b.setze(x - r * 0.45, y - 1.4 * r, ROT_H)
    if r > 2:
        b.setze(x - r * 0.45, y - 1.4 * r + 1, ROT_H)
    for k in range(1, schnur + 1):
        b.setze(x, y + k, (230, 230, 250))


def extra(bild, f, leer):
    b = Blick(bild, 0, kamera(f))
    atem = 0.5 + 0.5 * math.sin(f * 0.24)
    delle = 0
    if BAUCH <= f < BAUCH + 6:
        delle = 2
    baer(b, f, atem, delle)
    b.rechteck(0, 14, 64, 1, SCHNEE)
    b.rechteck(0, 15, 64, 3, SCHATTEN)
    # der Ballon wächst mit jedem Schnarcher
    r = 0.8 + sum(0.65 * weich(f, t, t + 12) for t in PUSTER)
    if f < STEIGT:
        zappelt = math.sin(f * 0.24) * 0.15
        ballon(b, NX, 6, r + zappelt)
        if any(t <= f < t + 12 for t in PUSTER):        # man sieht den Atem
            for k in range(2):
                b.setze(NX - 3 - k * 2, 6 - k - (f // 3) % 2, (200, 214, 250))
    else:
        x = NX + 14 * weich(f, STEIGT, PLATZT) + math.sin(f * 0.12)
        y = 6 - 24 * weich(f, STEIGT, OBEN)
        if f < PLATZT:
            ballon(b, x, y, r, 3)
            maus(b, x, y + 8, f, versatz=3)
            b.rechteck(round(x), round(y) + 3, 1, 1, (255, 120, 160))
    if f >= PLATZT:
        platzer(b, f, PLATZT, NX + 14, -22, ROT, 8, 14)
        if f < BAUCH:                                   # sie fällt
            p = (f - PLATZT) / (BAUCH - PLATZT)
            maus(b, NX + 14 + 5 * p, -10 + 16 * p * p, f)
        else:
            u = f - BAUCH
            hops = 0 if u < 6 else round(4 * abs(math.sin((u - 6) * math.pi / 12)) * max(0, 1 - (u - 6) / 26))
            y = max(4, 6 - round(0.8 * atem) + delle - hops)
            maus(b, 37, y, f, zu_=u > 34)
        if f >= BAUCH + 10:                             # und schon wieder ein neuer kleiner Ballon
            ballon(b, NX, 6, 0.8 + 0.9 * weich(f, BAUCH + 12, BAUCH + 26))
    # davor schaut die Maus zu und greift dann zu
    if f < STEIGT:
        if f < GREIFT:
            x = -4 + 11 * weich(f, 6, 30)
            maus(b, x, 13, f)
            if 74 <= f < GREIFT:
                ausruf(b, 9, 2)
        else:
            p = (f - GREIFT) / (STEIGT - GREIFT)
            maus(b, 7 + 11 * p, 13 + p - 8 * p * (1 - p), f)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

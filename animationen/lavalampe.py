"""In der hohen Lampe steigen bunte Blasen langsam auf und ab, und der Kater schaut ihnen nach, hinauf und hinunter, bis ihm fast die Augen zufallen. Da hüpft die Maus auf den Knopf, der Deckel springt auf, und die Blasen schweben heraus in den Nachthimmel und gehen dort als weiches Feuerwerk auf."""
import math

from szene import szene
from _buehne import NACHT, SCHATTEN, SCHNEE, weich
from _figurinen import bogen
from _gestalten import huepft, maus
from _raffen import gerafft
from _schwenk import Blick
from _strahlen import strahlen
from _truhe import katersitzt

NAME = "lavalampe"
TITEL = "Die Blasen in der Lampe"
MODELL = "Opus 5.6"

KX, LX, KNOPF = 12, 32, 48                              # Kater, Lampe, Knopf
FARBEN = ((255, 90, 60), (255, 200, 50), (255, 90, 190), (110, 230, 130), (120, 170, 255))
OEL, METALL, METALL_H = (96, 60, 196), (226, 170, 60), (255, 226, 130)
SPRINGT, DRAUF, AUF, HOCH, OBEN, RUNTER, UNTEN, ENDE = 112, 126, 130, 142, 162, 214, 232, 254
# draußen: (Bild des Ausstiegs, Zielspalte, Zielzeile, Bild des Aufgehens)
BLASEN = ((92, 0, -1, 0), (92, 46, 2, 1))               # (Takt, Versatz, Spalte neben der Mitte, Farbe)
DRAUSSEN = ((134, 20, -10, 178), (143, 46, -9, 188), (152, 33, -13, 200), (161, 9, -5, 206), (170, 57, -5, 196))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, NACHT)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)


def breite(y):
    """Halbe Innenbreite des Glases in Zeile y (oben schmal, unten weit)."""
    return 3 + (y > 3) + (y > 7)


def blase(b, x, y, farbe):
    """Runde Blase, 5 breit und 4 hoch, mit Glanzpunkt."""
    x, y = round(x), round(y)
    for dy, halb in ((-1, 1), (0, 2), (1, 2), (2, 1)):
        b.rechteck(x - halb, y + dy, 2 * halb + 1, 1, farbe)
    b.setze(x - 1, y - 1, (255, 255, 255))


def extra(bild, f, leer):
    cam = round(15 * weich(f, HOCH, OBEN) * (1 - weich(f, RUNTER, UNTEN)))
    b = Blick(bild, 0, -cam)
    if cam:
        bild.rechteck(0, 0, 64, 16, NACHT)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
    for x, y in ((3, 1), (60, 2), (26, -4), (52, -14), (4, -13), (40, -3)):
        b.setze(x, y, (130, 140, 190))
    offen = f >= AUF
    # das Glas mit den Blasen
    for y in range(2, 11):
        w = breite(y)
        b.rechteck(LX - w, y, 2 * w + 1, 1, OEL)
    hoehe = []
    for takt, versatz, dx, c in BLASEN:
        q = 0.5 - 0.5 * math.cos(2 * math.pi * (f + versatz) / takt)
        y = 8 - 5 * q
        hoehe.append(y)
        if not offen:
            blase(b, LX + dx, y, FARBEN[c])
    if offen:                                           # die beiden steigen hinaus, von unten drängen neue nach
        for k in (0, 1):
            t = DRAUSSEN[k][0]
            if f < t:
                p = weich(f, AUF, t)
                _, versatz, dx, c = BLASEN[k]
                y0 = 8 - 5 * (0.5 - 0.5 * math.cos(2 * math.pi * (AUF + versatz) / BLASEN[k][0]))
                blase(b, LX + dx * (1 - p), y0 * (1 - p), FARBEN[c])
        for t, zx, zy, auf in DRAUSSEN[2:]:
            if t - 16 <= f < t:
                p = (f - t + 16) / 16
                blase(b, LX, 9 - 9 * p, FARBEN[DRAUSSEN.index((t, zx, zy, auf))])
    for y in range(2, 11):                              # Glanz auf dem Glas
        b.setze(LX - breite(y), y, (170, 150, 250))
    b.rechteck(LX - 5, 11, 11, 1, METALL_H)
    b.rechteck(LX - 6, 12, 13, 2, METALL)
    # der Deckel springt auf
    if not offen:
        b.rechteck(LX - 2, 0, 5, 1, METALL)
        b.rechteck(LX - 3, 1, 7, 1, METALL_H)
    else:
        x, y = bogen((f - AUF) / 18, LX, 0, LX + 10, 13, 5.0)
        b.rechteck(round(x) - 2, round(y) - 1, 5, 1, METALL)
        b.rechteck(round(x) - 3, round(y), 7, 1, METALL_H)
    # draußen schweben sie hinauf und gehen auf
    for k, (t, zx, zy, auf) in enumerate(DRAUSSEN):
        if t <= f < auf:
            p = weich(f, t, auf - 6)
            x = LX + (zx - LX) * p + 1.2 * math.sin(f * 0.15 + k)
            y = 0 + zy * p
            blase(b, x, y, FARBEN[k])
        strahlen(b, f, auf, zx, zy, ((255, 250, 230), FARBEN[k]), r=5, grund=NACHT, dauer=40)
    for t, x, y, k in ((UNTEN - 8, 21, 4, 1), (UNTEN - 2, 56, 4, 2)):         # und unten geht es weiter
        strahlen(b, f, t, x, y, ((255, 250, 230), FARBEN[k]), r=3.6, grund=NACHT, dauer=40)
    # der Kater schaut den Blasen nach
    y = hoehe[0]
    muede = weich(f, 50, 100)
    blinzelt = not offen and (f % 40) > 40 - 22 * muede
    staunt = f >= AUF
    katersitzt(b, KX, 13, f, augen="weit" if staunt else "zu" if blinzelt else "auf", nickt=0 if staunt else 1 if y > 6.4 else 0)
    # die Maus hüpft auf den Knopf
    if f < SPRINGT:
        mx, my = 60 - 4 * weich(f, 84, 98), 13
    elif f < DRAUF:
        mx, my = bogen((f - SPRINGT) / (DRAUF - SPRINGT), 56, 13, KNOPF, 12, 1.6)
    else:
        mx, my = KNOPF, 12 + (1 if f < DRAUF + 8 else 0) - (huepft(f, 2, 8) if f >= UNTEN else 0)
    b.rechteck(LX + 7, 13, KNOPF - LX - 9, 1, (120, 130, 180))      # das Kabel
    b.rechteck(KNOPF - 3, 13, 7, 1, (190, 200, 240))
    if f < DRAUF:
        b.rechteck(KNOPF - 2, 12, 5, 1, (255, 50, 70))
    maus(b, mx, my, f, links=True, zu_=f >= UNTEN and (f // 9) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)

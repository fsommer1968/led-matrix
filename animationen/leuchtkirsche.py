"""Auf der langen Festtorte nascht die Maus eine Kirsche nach der anderen. Nur die letzte leuchtet und lässt sich nicht abziehen, sie zieht und zieht, da kommt ein ganzes Rentier zum Vorschein, denn es ist seine rote Nase."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import weich
from _gestalten import huepft, maus
from _raffen import gerafft
from _stell import zimmer
from _tiere import rentier

NAME = "leuchtkirsche"
TITEL = "Die letzte Kirsche"
MODELL = "Opus 5.6"

WAND = (40, 60, 150)
KIRSCHEN = (16, 27, 38, 49)
ROT, STIEL = (240, 30, 60), (90, 220, 110)
AN, TAKT, GREIFT, ZIEHT, KOMMT, DA, ENDE = 14, 25, 116, 126, 160, 190, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (206, 128, 76), (134, 80, 60))


def torte(b, f):
    """Die lange Torte steht vor dem Rentier."""
    b.rechteck(4, 9, 60, 1, (255, 250, 250))
    b.rechteck(4, 10, 60, 1, (255, 170, 200))
    for x in range(4, 64):
        if x % 6 in (1, 2):
            b.setze(x, 10, (255, 250, 250))
    b.rechteck(4, 11, 60, 1, (240, 190, 110))
    b.rechteck(4, 12, 60, 1, (255, 170, 200))
    b.rechteck(4, 13, 60, 1, (240, 190, 110))
    b.rechteck(2, 14, 62, 1, (220, 230, 250))


def rund(b, x, farbe, bisse=0):
    """Runde Kirsche, 4 breit und 4 hoch, liegt auf der Torte; bisse = so viele Spalten fehlen links."""
    for dy, z in enumerate((".cc.", "cccc", "cccc", ".cc.")):
        for dx, c in enumerate(z):
            if c == "c" and dx >= bisse:
                b.setze(x - 2 + dx, 5 + dy, farbe)
    if bisse < 2:
        b.setze(x - 1, 6, (255, 190, 200))


def kirsche(b, x, bisse=0):
    rund(b, x, ROT, bisse)
    b.setze(x, 4, STIEL)
    b.setze(x + 1, 3, STIEL)
    b.setze(x + 2, 3, STIEL)


def extra(bild, f, leer):
    # Weg der Maus von Kirsche zu Kirsche
    halte = [AN + TAKT * k for k in range(4)]
    x = -4 + (KIRSCHEN[0] - 6 + 4) * min(1, f / AN)
    for k, t in enumerate(halte):
        ziel = (KIRSCHEN[k + 1] - 6) if k < 3 else 56
        x += (ziel - KIRSCHEN[k] + 6) * weich(f, t + 14, t + TAKT)
    geht = f < AN or any(t + 14 < f < t + TAKT for t in halte)
    kaut = any(t <= f < t + 14 for t in halte)
    # sie zieht an der letzten, die Nase gibt nach und schnellt zurück, dann kommt das ganze Rentier
    zug = 0
    if ZIEHT <= f < KOMMT:
        zug = 1.2 + 1.2 * math.sin((f - ZIEHT) * 0.55)
    kommt = 15 * weich(f, KOMMT, DA)
    if f >= DA + 14 and (f // 7) % 4 == 0:              # es stupst sie freundlich an
        kommt += 1
    nase = 62 - zug - kommt                             # ihre Mitte; erst schaut nur die Nase ins Bild
    if f >= GREIFT:
        x -= zug + min(15, kommt) * 1.1 + 2 * weich(f, DA, DA + 10)
    if kommt > 0.5:
        rentier(bild, nase + 5, 12, f)
    torte(bild, f)
    n = round(nase)
    if f >= 6:
        hell = (f // 7) % 2
        rund(bild, n, (255, 70, 80) if hell else (255, 20, 50))
    for k, kx in enumerate(KIRSCHEN):
        t = halte[k]
        if f < t + 12:
            kirsche(bild, kx, 0 if f < t + 3 else 1 if f < t + 6 else 2 if f < t + 9 else 3)
    froh = f >= DA + 8
    y = 8 - (huepft(f, 1, 10) if froh else 0)
    maus(bild, x + (1 if kaut and (f // 3) % 2 else 0), y, f, zu_=ZIEHT <= f < KOMMT and (f // 6) % 2 == 0 or froh and (f // 9) % 2 == 0)
    if KOMMT + 6 <= f < DA + 8:
        ausruf(bild, round(x) - 5, 1)
    if froh and f >= DA + 14:
        herz(bild, round(x) - 8, 3 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)

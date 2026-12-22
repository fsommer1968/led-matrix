"""Der Keksteller ist leer, und der kleine Holzjunge schüttelt den Kopf, da wächst seine Nase ein Stück, er schüttelt ihn wieder, und sie wächst noch weiter, bis grüne Zweige daraus sprießen. Die Maus hängt vergnügt Kugeln und einen Stern daran, und er wird rot und holt den Keks hinter dem Rücken hervor."""
from szene import szene
from _beiwerk import frage, herz
from _buehne import huepft, weich
from _figurinen import bogen, kugel, stern
from _form import glanz, mal
from _gestalten import maus
from _raffen import gerafft
from _stell import zimmer, zu

NAME = "luegennase"
TITEL = "Die Nase wird zum Christbaum"
MODELL = "Opus 5.6"

WAND = (20, 74, 92)
HOLZ, NASE, NASE_D = (242, 192, 124), (236, 170, 96), (190, 120, 60)
JUNGE = ["....rr..", "..yyyr..", ".yyyyyy.", "yyyyyyyy", ".jhhhhh.", ".jhkhhk.", ".hhhhhh.", ".chhmmh.", "..bbbb..", ".brggrb.", "h.rggr.h", "..rrrr..", "..h..h..", "..bb.bb."]
JF = {"r": (235, 45, 60), "y": (255, 210, 60), "h": HOLZ, "j": (120, 60, 30), "k": (24, 14, 40), "m": (190, 60, 60), "b": (60, 130, 245), "g": (255, 255, 255), "c": HOLZ}
JX, NY = 7, 6                                           # Junge, Nasenzeile
TELLER = 28
NIMMT, MAUS, NEIN1, NEIN2, NEIN3, GRUEN, HAENGT, ROT, GIBT, FRISST, ENDE = 14, 34, 60, 82, 104, 126, 140, 196, 206, 222, 254
LAENGE = ((NEIN1 + 6, 6), (NEIN2 + 6, 10), (NEIN3 + 6, 20))
KUGELN = ((15, (240, 50, 70)), (21, (255, 205, 60)), (35, (80, 150, 255)), (41, (240, 90, 210)))
SCHMUCK = tuple(HAENGT + 10 * k for k in range(4))      # wann welche Kugel hängt
STERN = HAENGT + 42


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)


def keks(bild, x, y):
    x, y = round(x), round(y)
    bild.rechteck(x - 1, y - 2, 3, 3, (240, 170, 80))
    bild.setze(x, y - 1, (130, 60, 40))


def extra(bild, f, leer):
    nase = 1 + sum(g * weich(f, t, t + 10) for t, g in LAENGE)
    nein = any(t <= f < t + 18 for t in (NEIN1, NEIN2, NEIN3))
    rot = f >= ROT
    # der Teller auf dem Hocker
    bild.rechteck(TELLER - 4, 12, 9, 1, (235, 240, 255))
    bild.rechteck(TELLER - 2, 13, 5, 1, (170, 185, 225))
    if f < NIMMT:
        keks(bild, TELLER, 11)
    elif f >= NIMMT + 6:
        bild.setze(TELLER - 2, 11, (240, 170, 80))
        bild.setze(TELLER + 1, 11, (240, 170, 80))
    # der Junge nimmt den Keks und versteckt ihn
    z = list(JUNGE)
    if nein and (f // 4) % 2:                           # nein, nein
        z[5] = ".jkhhkh."
    elif zu(f, 46, 24) or nein:
        z[5] = ".jhhhhh." if not nein else z[5]
    if f >= GIBT:
        z[7] = ".cmmmmh."
        z[10] = "..rggrhh"
    farben = dict(JF)
    if rot:
        farben["h"], farben["c"] = (255, 140, 110), (255, 70, 80)
    x = JX + (13 * weich(f, 2, NIMMT) - 13 * weich(f, NIMMT + 6, NIMMT + 18) if f < MAUS else 0)
    if NIMMT + 6 <= f < GIBT:                           # der Keks schaut hinter dem Rücken hervor
        keks(bild, x - 5, 11)
    mal(bild, x, 13, z, farben)
    if NIMMT <= f < NIMMT + 6:
        keks(bild, TELLER - 3, 10)
    nx = round(x) + 3
    # die Nase
    for k in range(round(nase) + 1):
        bild.setze(nx + k, NY, NASE if k % 5 else NASE_D)
        if k < nase - 1 and nase > 4 and k < 16:
            bild.setze(nx + k, NY + 1, NASE_D)
    gruen = weich(f, GRUEN, GRUEN + 14)
    if gruen:                                           # lauter Zweige
        for k in range(4, round(36 * gruen) + 1):
            xx = nx + k
            bild.rechteck(xx, NY, 1, 2, (0, 140, 60))
            if k % 3 == 1:
                hoch = 3 if k < 20 else 2 if k < 32 else 1
                for q in range(1, hoch + 1):
                    bild.setze(xx - q + 1, NY - q, (40, 190, 90))
                    bild.setze(xx - q + 1, NY + 1 + q, (0, 150, 65))
                    bild.setze(xx - q + 2, NY - q, (0, 140, 60))
    # Kugeln und Stern
    for (kx, farbe), t in zip(KUGELN, SCHMUCK):
        if f >= t:
            kugel(bild, kx, 10 if f > t + 2 else 11, farbe, kappe=False)
            if f >= STERN + 8 and (f // 8 + kx) % 3 == 0:
                bild.setze(kx - 1, 9, (255, 255, 255))
    if f >= STERN:
        stern(bild, 48, NY)
        glanz(bild, f, 46, 3)
    # die Maus
    if f >= MAUS:
        y, links = 13, True
        if f < NEIN1 - 8:
            mx = 68 - 28 * weich(f, MAUS, NEIN1 - 10)
        elif f < HAENGT - 8:
            mx = 40 + 4 * weich(f, NEIN3 + 6, NEIN3 + 18)
        elif f < STERN + 6:
            orte = [(HAENGT - 8, 44), (SCHMUCK[0], 17)] + [(t, kx + 2) for t, (kx, _c) in list(zip(SCHMUCK, KUGELN))[1:]] + [(STERN, 49), (STERN + 6, 54)]
            for (t0, a), (t1, b) in zip(orte, orte[1:]):
                if t0 <= f < t1:
                    p = (f - t0) / (t1 - t0)
                    mx, links = a + (b - a) * p, b < a
                    break
            if any(-1 <= f - t < 3 for t in SCHMUCK + (STERN,)):
                y = 12
        else:
            mx = 54
            if f >= FRISST:
                y = 13 - huepft(f, 2, 8)
        maus(bild, mx, y, f, links=links, zu_=f >= FRISST and (f // 6) % 2 == 1)
        if NEIN1 - 10 <= f < NEIN1 + 2:
            frage(bild, 40, 2)
    if GIBT <= f < GIBT + 16:                           # der Keks fliegt über den Zweig
        kx, ky = bogen((f - GIBT) / 16, 12, 10, 54, 9, 5)
        keks(bild, kx, max(3, ky))
    elif GIBT + 16 <= f < FRISST + 14:
        keks(bild, 50, 13)
    if f >= FRISST + 6:
        herz(bild, 57, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 214)

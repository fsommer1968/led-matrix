"""Kein Schnee liegt auf der grünen Wiese, und der Schlitten rührt sich nicht vom Fleck, da bringt die Maus Rollschuhe für alle, doch dem Rentier rutschen die Beine auseinander. Zuletzt sitzt es gemütlich im Schlitten, und der Weihnachtsmann rollt vorneweg und zieht."""
import math

from szene import szene
from _beiwerk import ausruf, frage, herz, tropfen
from _buehne import weich
from _figurinen import bogen
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _requisiten import SANTA, santa
from _tiere import RENTIER, RENTIERF, rentier

NAME = "rollschuhe"
TITEL = "Weihnachten auf Rollschuhen"
MODELL = "Opus 5.6"

HIMMEL, WIESE, WIESE_D = (70, 140, 226), (60, 176, 74), (34, 128, 60)
SCHLITTEN = ["rr..............", "rrr............r", "rrrrrrrrrrrrrrrr", ".rrrrrrrrrrrrrr.", "..g....g....g..."]
RF = {"r": (228, 40, 56), "g": (255, 205, 70)}
RAD, SCHUH = (255, 225, 60), (236, 70, 160)
GRAETSCHE = RENTIER[:10] + [".bbb...bbbb.", "dd........dd"]
SX, RX = 8, 38                                          # Schlitten links, Rentier Mitte
ZERRT, AUFGABE, BRINGT, DA, ROLLT, PLUMPS, RAUS, TAUSCH, FAHRT, ENDE = 14, 40, 46, 66, 94, 116, 136, 160, 178, 254


def fahrt(f):
    return 0 if f < FAHRT else 1.1 * (f - FAHRT) * weich(f, FAHRT, FAHRT + 20)


def hinten(bild, f, leer):
    for b, w in ((bild, fahrt(f)), (leer, 0)):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, WIESE)
        b.rechteck(0, 15, 64, 1, WIESE_D)
        for k in range(4):                              # Blumen ziehen vorbei
            x = round(9 + 21 * k - w) % 84 - 6
            b.setze(x, 13, WIESE)
            b.setze(x, 12, ((255, 230, 90), (255, 130, 170), (255, 255, 255))[k % 3])


def raeder(bild, x, y, dreht, f):
    """Ein Rollschuh: Schuh mit zwei kleinen Rädern, unterste Zeile y."""
    x, y = round(x), round(y)
    bild.rechteck(x, y - 1, 3, 1, SCHUH)
    bild.setze(x, y, RAD)
    bild.setze(x + 2, y, RAD if not dreht or (f // 2) % 2 else (255, 255, 255))


def extra(bild, f, leer):
    schuhe = f >= DA + 8                                # erst bekommt das Rentier Rollen …
    kufen = f >= DA + 22                                # … und dann der Schlitten
    los = f >= FAHRT
    hopp = 1 if los and (f // 6) % 2 else 0
    ruck = (f // 3) % 2 if ZERRT <= f < AUFGABE else 0
    hebt = 1 if kufen else 0                            # auf Rollen steht alles eine Zeile höher
    auf = 1 if schuhe else 0
    # Schlitten mit wem darin?
    sx = SX + ruck + (4 * weich(f, FAHRT, FAHRT + 24) if los else 0)
    if f < RAUS:
        santa(bild, sx + 9, 9 - hebt, f, froh=PLUMPS + 4 <= f, zeilen=SANTA[:9])
    if f >= TAUSCH:                                     # das Rentier im Schlitten
        z = list(RENTIER[:9])
        if (f // 11) % 2 and los:
            z[4] = "...bbbbb...."
        mal(bild, sx + 7, 10 - hebt - hopp, z, RENTIERF, links=True)
    mal(bild, sx + 8, 13 - hebt, SCHLITTEN, RF)
    if kufen:
        for dx in (1, 11):
            raeder(bild, sx + dx, 13, los, f)
    else:
        bild.rechteck(round(sx), 13, 15, 1, RF["g"])
    # das Rentier davor
    if f < TAUSCH:
        if f < ROLLT:
            geht = ZERRT <= f < AUFGABE
            y = 13 - auf - (1 if geht and (f // 3) % 2 else 0)
            rentier(bild, RX, y, f, links=AUFGABE + 4 <= f < DA - 6, geht=geht, zu_=geht and (f // 6) % 2)
            if schuhe:
                for dx in (-3, 2):
                    raeder(bild, RX + dx, 13, False, f)
        elif f < RAUS:                                  # die Beine laufen in alle Richtungen davon
            q = f - ROLLT
            if f < PLUMPS:
                x = RX + round(2.4 * math.sin(q * 0.55))
                z = RENTIER if (q // 3) % 2 else GRAETSCHE
                mal(bild, x, 12, z, RENTIERF, links=True)
                raeder(bild, x - 5, 13, True, f)
                raeder(bild, x + 3, 13, True, f)
            else:
                mal(bild, RX, 13, RENTIER[:10] + ["bbbb.bbb.bbb"], RENTIERF, links=True)
                for dx in (-8, 5):
                    raeder(bild, RX + dx, 13, False, f)
        else:                                           # in den Schlitten gehüpft
            p = (f - RAUS) / (TAUSCH - RAUS)
            x, y = bogen(p, RX, 13, sx + 7, 9, 2)
            mal(bild, x, max(11, y), RENTIER[:10], RENTIERF, links=True)
    # der Weihnachtsmann steigt aus und zieht
    if f >= RAUS:
        if f < TAUSCH:
            p = (f - RAUS) / (TAUSCH - RAUS)
            x, y = bogen(p, sx + 9, 9, 48, 11, 1)
            y = max(11, y)
        else:
            x, y = 48 + 3 * weich(f, FAHRT, FAHRT + 24), 11
        s = (f // 8) % 2 if los else 0
        z = SANTA[:11]
        santa(bild, x + (1 if los else 0), y, f, froh=f >= FAHRT + 20, zeilen=z)
        for k, dx in enumerate((-4, 1)):                # er gleitet: mal das eine, mal das andere Bein hinten
            weit = (2 if s == k else 0) if los else 0
            bild.rechteck(round(x) + dx - weit + 1, 12, 2, 1, (60, 46, 90))
            raeder(bild, x + dx - weit, 13, los, f)
        if f >= TAUSCH:
            bild.linie(round(sx) + 16, 9, round(x) - 4, 9, (255, 235, 150))
    else:
        bild.linie(round(sx) + 16, 9, RX - 6 + (1 if schuhe else 0), 10, (255, 235, 150))
    # die Maus
    if f >= BRINGT:
        if f < DA:
            mx = 68 - 20 * weich(f, BRINGT, DA)
            for k in range(3):
                raeder(bild, mx - 8 - 4 * k, 12 - (f // 3) % 2, False, f)
            maus(bild, mx, 13 - (f // 3) % 2, f, links=True)
        elif f < ROLLT:                                 # sie saust an beiden entlang und zieht sie ihnen an
            mx = 48 - 44 * weich(f, DA, ROLLT - 4)
            for k in range(3 if not schuhe else 1 if not kufen else 0):
                raeder(bild, mx - 8 - 4 * k, 12 - (f // 3) % 2, False, f)
            maus(bild, mx, 13 - (f // 3) % 2, f, links=f < ROLLT - 4)
        elif f < FAHRT:
            maus(bild, 4, 13, f)
        else:
            p = min(1, (f - FAHRT) / 10)
            x, y = bogen(p, 4, 13, sx + 0.5, 7, 3)
            maus(bild, x, y - (hopp if p == 1 else 0), f, zu_=p == 1 and (f // 10) % 2 == 1)
    if ZERRT + 6 <= f < AUFGABE:
        tropfen(bild, f, RX + 7, 3)
    if AUFGABE + 2 <= f < BRINGT + 12:
        frage(bild, 49, 1)
    if PLUMPS <= f < PLUMPS + 14:
        ausruf(bild, RX + 9, 1)
    if f >= FAHRT + 24:
        herz(bild, 30, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 214)

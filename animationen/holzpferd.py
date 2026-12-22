"""Der Kater bewacht den großen Käse, da rollt ein riesiges Holzpferd mit roter Schleife herein, er freut sich über das Geschenk und schläft selig davor ein. Da geht im Bauch des Pferdes eine Klappe auf, drei Mäuse klettern heraus und laden den Käse ein, und leise rollt das Pferd wieder davon."""
from szene import szene
from _beiwerk import ausruf, frage
from _buehne import weich
from _form import mal
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _requisiten import KAESEF
from _stell import zimmer
from _truhe import katersitzt
from _zutaten import schlafkater, zett

NAME = "holzpferd"
TITEL = "Ein Geschenk mit drei Mäusen"
MODELL = "Opus 5.6"

WAND = (36, 52, 128)
HOLZ, HOLZ_H, HOLZ_D, MAEHNE, SCHLEIFE = (222, 150, 84), (250, 190, 120), (150, 92, 60), (255, 225, 140), (240, 40, 70)
PFERD = ["...............hh.....", "..............hhhhh...", ".............mhhkhhhh.", "............mmhhhhhhh.", "............mhhhh.....", "mhhhhhhhhhhhhhhhh.....", "mhhhhhhhhhhhhhhh......", "mhhhhhhhhhhhhhhh......", "mhhhhhhhhhhhhhhh......", ".hhhhhhhhhhhhhhh......", ".hh..........hhh......", ".hh..........hh......."]
KAESE_ = [".....yyy", "...yyyyy", ".yyyoyyy", "yyyyyyoy", "yoyyyyyy"]
PX, KX, CX = 15, 38, 54                                 # Pferd, Käse, Kater
DA, FREUT, LIEGT, KLAPPE, RAUS, HEBT, REIN, ZU, ROLLT, WACH, ENDE = 44, 48, 76, 94, 104, 136, 160, 176, 182, 222, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (170, 104, 80), (104, 62, 62), 14)


def pferd_x(f):
    if f < DA:
        return -14 + (PX + 14) * weich(f, 0, DA)
    return PX - 34 * weich(f, ROLLT, WACH + 4)


def pferd(b, x, f):
    x = round(x)
    mal(b, x, 11, PFERD, {"h": HOLZ, "m": MAEHNE, "k": (30, 18, 40)})
    b.rechteck(x - 10, 6, 14, 1, HOLZ_H)
    b.rechteck(x + 1, 4, 3, 4, SCHLEIFE)                # die rote Schleife um den Hals
    b.rechteck(x - 1, 7, 2, 3, SCHLEIFE)
    b.rechteck(x - 11, 12, 18, 1, HOLZ_D)               # das Rollbrett
    s = (x % 4) // 2
    for rx in (x - 10, x + 3):
        b.rechteck(rx, 12, 3, 2, (90, 60, 90))
        b.setze(rx + s, 12, (240, 230, 250))


def klappe(b, x, f):
    """Die Klappe im Bauch: innen ist es hell."""
    x = round(x)
    if KLAPPE <= f < ZU:
        b.rechteck(x - 9, 6, 8, 4, (255, 236, 150))
        b.rechteck(x - 9, 10, 8, 1, HOLZ_D)
    elif f < ROLLT + 40:
        b.rechteck(x - 9, 6, 1, 4, HOLZ_D)
        b.rechteck(x - 2, 6, 1, 4, HOLZ_D)
        b.rechteck(x - 9, 9, 8, 1, HOLZ_D)


def extra(bild, f, leer):
    x = pferd_x(f)
    # der Kater
    if f < LIEGT:
        katersitzt(bild, CX, 13, f, augen="weit" if DA - 16 <= f < FREUT + 6 else "zu" if FREUT + 6 <= f and (f // 9) % 2 else "links")
        if DA - 14 <= f < FREUT:
            ausruf(bild, CX, 0)
        if f > FREUT:
            herzen(bild, f, FREUT, ((CX - 8, 5),))
    elif f < WACH:
        schlafkater(bild, CX + 1, 13, f)
        zett(bild, f, CX - 1, 5)
    else:
        katersitzt(bild, CX, 13, f, augen="weit" if f < WACH + 14 else "links")
        frage(bild, CX - 9, 2)
        bild.rechteck(KX, 13, 2, 1, KAESEF["y"])        # nur ein Krümel ist übrig
        bild.setze(KX - 3, 13, KAESEF["y"])
    pferd(bild, x, f)
    klappe(bild, x, f)
    # der Käse
    if f < HEBT:
        mal(bild, KX, 13, KAESE_, KAESEF)
    elif f < REIN:
        p = weich(f, HEBT, REIN)
        kx, ky = KX + (x - 5 - KX) * p, 11 - (2 * weich(f, REIN - 10, REIN))
        mal(bild, kx, ky - (f // 4) % 2, KAESE_, KAESEF)
    elif f < ZU:                                        # drin liegt er schon
        for dy, w in enumerate((2, 4, 6)):
            bild.rechteck(round(x) - 3 - w, 7 + dy, w, 1, KAESEF["y"])
        bild.setze(x - 5, 9, KAESEF["o"])
    # die drei Mäuse
    if KLAPPE + 4 <= f < RAUS:                          # sie schauen heraus
        for k in range(2):
            maus(bild, x - 7 + 4 * k, 9, f, versatz=5 * k)
    elif RAUS <= f < ZU:
        for k in range(3):
            t0 = RAUS + 8 * k
            if f < t0:
                if k < 2:
                    maus(bild, x - 6, 9, f)
                continue
            ziel = KX + 5 - 5 * k
            if f < HEBT:
                p = weich(f, t0, t0 + 14)
                mx, my = x - 4 + (ziel - x + 4) * p, 9 + 4 * min(1, p * 2.5)
                maus(bild, mx, my - ((f // 4 + k) % 2 if p < 1 else 0), f, versatz=6 * k)
            elif f < REIN:
                p = weich(f, HEBT, REIN)
                maus(bild, max(x - 5, ziel + (x - 5 - KX) * p), 13 - (f // 4 + k) % 2, f, links=True)
            else:
                p = weich(f, REIN + 4 * k, REIN + 4 * k + 7)
                if p < 1:
                    maus(bild, max(x - 5, KX + 5 - 5 * k + (x - 5 - KX)), 13 - 4 * p, f, links=True)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

"""Vor dem Bären steht ein riesiger Turm Pfannkuchen und vor der Maus ein einziger Krümel, sie schauen einander an und tauschen die Teller. Da verdrückt die Maus den ganzen Turm, einen Pfannkuchen nach dem anderen, bis sie so rund ist wie ein Ball, und der Bär ist nach seinem Krümel satt und zufrieden."""
from szene import szene
from _beiwerk import baer, herz
from _buehne import weich
from _form import mal, oval
from _fundgrube import pfannkuchen
from _gestalten import MF, maus
from _raffen import gerafft
from _stell import zimmer, zu

NAME = "baerenhunger"
TITEL = "Der Bärenhunger der Maus"
MODELL = "Opus 5.6"

WAND = (40, 88, 120)
N = 7                                                   # so viele Pfannkuchen
TAUSCHT, DA, ISST, SCHRITT, KRUEMEL, ENDE = 40, 66, 78, 15, 84, 254
SATT = ISST + N * SCHRITT
LX, RX, MX = 22, 41, 54
MAUSKOPF = [".aa...", ".bbbb.", ".bbkba", ".bbbb."]


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (230, 164, 116), (150, 94, 86))


def extra(bild, f, leer):
    # der Bär links, er kaut nach dem Tausch an seinem Krümel
    kaut = KRUEMEL + 8 <= f < KRUEMEL + 26
    selig = f >= KRUEMEL + 30
    baer(bild, 8, 13, f, zu_=kaut and (f // 5) % 2 == 0 or selig and (f // 16) % 3 != 0)
    # die Maus wird mit jedem Pfannkuchen runder
    voll = min(N, max(0, (f - ISST - 10) / SCHRITT))
    if voll > 0.4:
        plopp = 0.4 if (f - ISST - 10) % SCHRITT < 4 and voll < N else 0
        rx, ry = 1.6 + 0.55 * voll + plopp, 1 + 0.32 * voll
        oval(bild, MX, 13 - ry, rx, ry, MF["b"])
        if voll > 3:
            oval(bild, MX - 1, 13.4 - ry, rx - 2, ry - 1, (222, 226, 244))
        bild.setze(MX + round(rx) + 1, 13, MF["a"])
        z = list(MAUSKOPF)
        kaut_m = f < SATT + 6 and (f // 4) % 2
        if zu(f, 44, 8) or kaut_m or f > SATT + 14 and (f // 12) % 2:
            z[2] = ".bbbba"
        mal(bild, MX, round(13 - 2 * ry) + 1, z, MF, links=True)
    else:
        maus(bild, MX, 13, f, links=True)
    # der Tisch
    bild.rechteck(15, 11, 33, 1, (255, 196, 140))
    for x in (17, 45):
        bild.rechteck(x, 12, 1, 2, (190, 110, 80))
    # zwei Teller, sie tauschen den Platz
    q = weich(f, TAUSCHT, DA)
    tx, kx = LX + (RX - LX) * q, RX + 2 - (RX + 2 - LX + 2) * q
    if f < KRUEMEL + 8:                                 # der Krümel hinten herum
        kxx, kyy = kx, 10
        if f >= KRUEMEL:
            u = weich(f, KRUEMEL, KRUEMEL + 8)
            kxx, kyy = kx + (13 - kx) * u, 10 - 2 * u
        bild.rechteck(round(kx) - 2, 10, 5, 1, (236, 244, 255))
        bild.setze(kxx, round(kyy) - 1, (255, 200, 100))
    else:
        bild.rechteck(round(kx) - 2, 10, 5, 1, (236, 244, 255))
    rest = N - max(0, min(N, (f - ISST) // SCHRITT + (1 if f >= ISST else 0)))
    bild.rechteck(round(tx) - 5, 10, 11, 1, (236, 244, 255))
    pfannkuchen(bild, tx, 9, rest)
    if ISST <= f < SATT:                                # der oberste fliegt ihr ins Maul
        u = (f - ISST) % SCHRITT / 9
        if u < 1:
            y0 = 9 - rest
            ziel = 12 - 2 * (1 + 0.32 * voll) + 1
            breit = max(2, round(9 * (1 - u)))
            x = tx + (MX - 5 - tx) * u
            y = y0 + (ziel - y0) * u
            bild.rechteck(round(x) - breit // 2, round(y), breit, 1, (255, 200, 100))
    if selig and f < KRUEMEL + 80 or f > SATT + 10:
        herz(bild, 20, 2 + (f // 12) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 255)

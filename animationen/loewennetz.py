"""Der große Löwe fängt die winzige Maus, doch sie zittert so sehr, dass er sie laufen lässt, dann saust er auf Skiern den Hang hinunter und genau ins orange Fangnetz. Er zappelt und verheddert sich immer mehr, da kommt die Maus und nagt einen Faden nach dem anderen durch, und nun darf sie hinten auf seinen Skiern mitfahren."""
import math

from szene import szene
from _beiwerk import ausruf, tropfen
from _buehne import draussen, huepft, weich
from _form import mal
from _gestalten import maus
from _manege import LOEWE, LOEWEF, funkeln, herzen
from _raffen import gerafft
from _schelme import fahrtwind
from _stell import zu

NAME = "loewennetz"
TITEL = "Der Löwe im Fangnetz"
MODELL = "Opus 5.6"

HIMMEL = (110, 176, 246)
NETZ, PFOSTEN, SKI = (255, 110, 20), (90, 70, 150), (240, 40, 90)
FAENGT, LAESST, FORT, SAUST, IMNETZ, KOMMT, NAGT, FREI, FAEHRT, ENDE = 16, 44, 60, 74, 96, 126, 140, 188, 200, 254
NX = 44                                                 # Mitte des verhedderten Löwen


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def loewe(b, x, y, f, traurig=False, zu_=False, froh=False, bruellt=False, ski=False):
    z = list(LOEWE)
    if zu_ or zu(f, 52, 16) or froh and (f // 9) % 2:
        z[3] = z[3].replace("k", "f")
    if bruellt:
        z[5], z[6] = "mhfwrrrwfhm", ".mmfrrrfmm."
    mal(b, x, y, z, LOEWEF)
    if traurig:
        b.rechteck(round(x) - 1, round(y) - 5, 3, 1, LOEWEF["k"])
    if ski:
        b.rechteck(round(x) - 8, round(y) + 1, 16, 1, SKI)
        b.setze(round(x) + 8, round(y), SKI)


def netz(b, x0, x1, y0, y1, weg=0, dx=0):
    """Rautennetz; weg = Anteil, der schon durchgenagt ist (von unten links her)."""
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if (x + y) % 6 == 0 or (x - y) % 6 == 0:
                if (x - x0) + (y1 - y) * 1.2 >= weg * 34:
                    b.setze(x + dx, y, NETZ)


def extra(bild, f, leer):
    # das Fangnetz an der Piste
    if f >= FORT - 6 and f < FREI:
        p = weich(f, FORT - 6, FORT + 6)
        o = round(4 + 12 * (1 - p))
        if f < IMNETZ:
            bild.rechteck(47, o - 1, 1, 15 - o, PFOSTEN)
            bild.rechteck(60, o - 1, 1, 15 - o, PFOSTEN)
            netz(bild, 48, 59, o, 13)
        else:
            bild.rechteck(36, 3, 1, 11, PFOSTEN)
            bild.rechteck(59, 3, 1, 11, PFOSTEN)
    # der Löwe
    if f < FORT:
        streng = f < LAESST
        loewe(bild, 22, 13, f, bruellt=FAENGT <= f < FAENGT + 16, froh=not streng)
        if f >= LAESST:                                 # er winkt sie fort
            bild.rechteck(25, 10, 4, 2, LOEWEF["f"])
            bild.rechteck(28, 7 - (f // 5) % 2, 2, 4, LOEWEF["f"])
        elif f >= FAENGT:
            bild.rechteck(25, 11, 7, 2, LOEWEF["f"])    # die Tatze
    elif f < IMNETZ:
        x = 22 - 34 * weich(f, FORT, SAUST - 2) if f < SAUST - 2 else -12 + (NX + 12) * ((f - SAUST + 2) / (IMNETZ - SAUST + 2)) ** 1.2
        faehrt = f >= SAUST - 2
        loewe(bild, x, 12 if faehrt else 13, f, ski=faehrt, froh=faehrt)
        if faehrt and x > 6:
            fahrtwind(bild, f, round(x) - 9, 5, 3, 6, (255, 255, 255))
    elif f < FREI:
        zappelt = 1 if (f // 3) % 2 and (f < KOMMT or f % 24 < 8) else 0
        loewe(bild, NX + zappelt, 13, f, traurig=True, zu_=f < IMNETZ + 8)
        netz(bild, 37, 58, 2, 13, weich(f, NAGT, FREI), zappelt)
        bild.rechteck(31, 13, 5, 1, SKI) if f > IMNETZ + 6 else None
        if IMNETZ + 6 <= f < KOMMT:
            tropfen(bild, f, 50, 3, (40, 90, 230))
        if f < IMNETZ + 14:
            ausruf(bild, 30, 1, (240, 40, 60))
    else:
        u = weich(f, FREI, FAEHRT)
        x = NX - 6 * u + 3 * math.sin((f - FAEHRT) * 0.07) * (f > FAEHRT)
        hop = huepft(f, 2, 7) if f < FAEHRT else 0
        faehrt = f >= FAEHRT
        loewe(bild, x, (13 if not faehrt else 12) - hop, f, ski=faehrt, froh=True)
        if faehrt:                                      # die Maus steht hinten auf seinen Skiern
            fahrtwind(bild, f, round(x) - 15, 4, 3, 6, (255, 255, 255))
            bild.rechteck(round(x) - 13, 13, 6, 1, SKI)
            maus(bild, x - 10, 12, f)
            for k in range(4):                          # Hügelchen ziehen vorbei
                hx = round((60 + 20 * k - 1.2 * (f - FAEHRT)) % 80) - 8
                bild.rechteck(hx, 15, 6, 1, (225, 232, 250))
            herzen(bild, f, FAEHRT + 6, ((52, 3),), farbe=(240, 40, 100))
    # die Maus
    if f < FAENGT:
        maus(bild, 40 - 4 * weich(f, 4, FAENGT), 13, f, links=True)
    elif f < LAESST:                                    # sie zittert
        maus(bild, 35 + (f // 2) % 2, 13, f, links=True, zu_=(f // 8) % 2 == 0)
        tropfen(bild, f, 39, 8, (40, 90, 230))
    elif f < FORT + 6:
        maus(bild, 35 + 34 * weich(f, LAESST + 4, FORT + 4), 13 - huepft(f, 1, 5), f)
    elif KOMMT <= f < FREI:
        x = -5 + 35 * weich(f, KOMMT, NAGT) + 6 * weich(f, NAGT + 14, FREI)
        nagt = f >= NAGT
        maus(bild, x + (1 if nagt and (f // 3) % 2 else 0), 13, f)
        if nagt:                                        # Fädchen fliegen
            for k in range(3):
                q = (f + 5 * k) % 12
                bild.setze(x + 4 + k, 9 - q * 0.5 + 0.06 * q * q, NETZ)
    elif FREI <= f < FAEHRT:
        u = weich(f, FREI, FAEHRT)
        maus(bild, 36 - 8 * u, 13 - u - 3 * math.sin(math.pi * u), f)
        funkeln(bild, f, NX - 4, 6, (255, 255, 200), 8)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 204)

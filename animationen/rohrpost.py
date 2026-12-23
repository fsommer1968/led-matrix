"""Die Maus steckt ihren Brief ins Glasrohr, und er saust hinauf und hinunter und wieder hinauf bis zum Weihnachtsmann, der schickt ein dickes Paket zurück, doch es bleibt in der Kurve stecken. Er schaut hinein, um nachzusehen, da verschluckt ihn das Rohr, als dicke rote Beule saust er hindurch, schiebt das Paket vor sich her und purzelt genau vor die Maus."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _buehne import huepft, scheibe, weich
from _figurinen import bogen
from _form import strich
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _requisiten import SANTA, SANTAF, santa
from _stell import zimmer
from _truhe import gross

NAME = "rohrpost"
TITEL = "Die Rohrpost"
MODELL = "Opus 5.6"

WAND = (18, 84, 100)
GLAS, INNEN = (176, 206, 250), (52, 72, 150)
WEG = [(3, 8), (3, 2), (22, 2), (22, 11), (31, 11), (31, 3), (40, 3), (40, 11), (48, 11), (48, 6)]
LANG = [math.dist(a, b) for a, b in zip(WEG, WEG[1:])]
GANZ = sum(LANG)
STECKT, SAUST, OBEN, LIEST, PACKT, REIN, KLEMMT, GUCKT, SCHLUPP, FAEHRT, SCHIEBT, PLUMPS, RAUS, SITZT, ENDE = 8, 20, 62, 70, 82, 92, 114, 126, 144, 152, 170, 204, 212, 222, 254
STAU = 30                                               # so weit vom rechten Ende klemmt das Paket
SX = 57


def ort(d):
    """Punkt im Rohr, d = Strecke vom linken Ende an."""
    d = min(GANZ, max(0, d))
    for (a, b), l in zip(zip(WEG, WEG[1:]), LANG):
        if d <= l:
            return a[0] + (b[0] - a[0]) * d / l, a[1] + (b[1] - a[1]) * d / l
        d -= l
    return WEG[-1]


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (206, 130, 80), (140, 84, 60))
    for b in (bild, leer):
        strich(b, [(x - 1, y - 1) for x, y in WEG], GLAS, 3)
        strich(b, WEG, INNEN, 1)
        b.rechteck(1, 9, 5, 1, GLAS)                    # die beiden Trichter
        b.rechteck(46, 4, 5, 1, GLAS)
        b.setze(3, 9, INNEN)
        b.setze(48, 4, INNEN)


def brief(b, x, y):
    b.rechteck(round(x) - 1, round(y) - 1, 4, 3, (255, 255, 255))
    b.setze(x + 0.4, y, (240, 50, 70))


def paket(b, x, y):
    b.rechteck(round(x) - 2, round(y) - 2, 5, 5, (255, 200, 50))
    b.rechteck(round(x), round(y) - 2, 1, 5, (230, 40, 90))
    b.rechteck(round(x) - 2, round(y), 5, 1, (230, 40, 90))


def beule(b, x, y, r=3):
    scheibe(b, x, y, r, GLAS)


def extra(bild, f, leer):
    # der Brief saust durchs Rohr
    if STECKT <= f < SAUST:
        brief(bild, 13 - 9 * weich(f, STECKT, SAUST), 8 + 1.5 * weich(f, STECKT, SAUST))
    elif SAUST <= f < OBEN:
        x, y = ort(GANZ * (f - SAUST) / (OBEN - SAUST))
        beule(bild, round(x), round(y), 2)
        brief(bild, round(x) - 1, round(y))
    elif OBEN <= f < LIEST:
        brief(bild, *bogen((f - OBEN) / (LIEST - OBEN), 48, 4, 53, 8, 3))
    elif LIEST <= f < PACKT:
        brief(bild, 52, 8)
    # das Paket
    px = None
    if PACKT <= f < REIN:
        paket(bild, *bogen((f - PACKT) / (REIN - PACKT), 53, 8, 48, 3, 1))
    elif REIN <= f < PLUMPS:
        d = GANZ - STAU * min(1, (f - REIN) / (KLEMMT - REIN)) if f < SCHIEBT else (GANZ - STAU) * (1 - (f - SCHIEBT) / (PLUMPS - SCHIEBT))
        px = d
        x, y = ort(d)
        if KLEMMT <= f < SCHIEBT:                       # es zittert in der Kurve
            x += (f // 3) % 2
        beule(bild, round(x), round(y), 3.4)
        paket(bild, x, y)
    elif f >= PLUMPS:
        x, y = bogen((f - PLUMPS) / 12, 3, 10, 24, 11, 3)
        if f < SITZT:
            paket(bild, x, y)
    if KLEMMT <= f < GUCKT + 4:
        ausruf(bild, 35, 0) if (f // 5) % 2 else None
    # der Weihnachtsmann rechts, im Rohr und wieder draußen
    if f < SCHLUPP:
        guckt = GUCKT <= f
        x = SX - 3 * weich(f, GUCKT, GUCKT + 8)
        santa(bild, x, 13, f, links=True, froh=LIEST <= f < PACKT)
        if LIEST <= f < PACKT:
            brief(bild, 52, 8)
        if guckt and f < SCHLUPP - 2:
            frage(bild, 59, 0) if x > 55 else None
    elif f < FAEHRT:                                    # schlupp
        p = (f - SCHLUPP) / (FAEHRT - SCHLUPP)
        gross(bild, 54 - 6 * p, 13 - 7 * p, SANTA, SANTAF, 1 - 0.6 * p, True)
    elif f < RAUS:
        if f < SCHIEBT:
            d = GANZ - (STAU - 7) * (f - FAEHRT) / (SCHIEBT - FAEHRT)
        else:
            d = max(0, (GANZ - STAU + 7) * (1 - (f - SCHIEBT) / (RAUS - SCHIEBT)))
        x, y = ort(d)
        x, y = round(x), round(y)
        beule(bild, x, y, 4)
        scheibe(bild, x, y, 3, (235, 40, 55))
        bild.rechteck(x - 2, y - 1, 5, 1, (255, 255, 255))
        bild.rechteck(x - 2, y, 5, 1, (245, 200, 165))
        bild.setze(x - 1, y, (24, 16, 40))
        bild.setze(x + 1, y, (24, 16, 40))
        bild.rechteck(x - 2, y + 1, 5, 2, (255, 255, 255))
    else:
        p = min(1, (f - RAUS) / (SITZT - RAUS))
        x, y = bogen(p, 4, 12, 9, 13, 1.5)
        if p < 1:
            gross(bild, x, y, SANTA, SANTAF, 0.5 + 0.5 * p)
        else:                                           # er sitzt vor der Maus
            santa(bild, 9, 13, f, froh=True)
    # die Maus
    if f < SAUST:
        maus(bild, 17 - 6 * weich(f, STECKT - 4, SAUST - 2), 13, f, links=True)
    elif f < PLUMPS:
        x = 11 + 4 * weich(f, SAUST, SAUST + 14)
        maus(bild, x, 13, f, links=f < SAUST + 4 or f > SCHIEBT + 14)
    else:
        froh = f >= SITZT
        x = 15 + 1.5 * weich(f, RAUS - 4, SITZT)
        maus(bild, x, 13 - (huepft(f, 2, 9) if froh else 0), f, links=True)
    if f >= SITZT:                                      # das Paket hält sie über dem Kopf
        h = huepft(f, 2, 9)
        paket(bild, 17, 6 - h if h < 2 else 4)
        herzen(bild, f, SITZT + 2, ((26, 9),), farbe=(255, 120, 160))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

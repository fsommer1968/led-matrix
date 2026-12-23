"""Der Elefant und die Maus laufen Paarlauf auf dem Eis, er wirft sie mit dem Rüssel hoch in die Luft, sie dreht sich wie ein Kreisel, und er fängt sie wieder auf, die drei Pinguine am Rand nicken zufrieden. Da stemmt auf einmal die winzige Maus den großen Elefanten über den Kopf und gleitet mit ihm über das Eis, und die Pinguine fallen vor Staunen um."""
import math

from szene import szene
from _beiwerk import ausruf, tropfen
from _buehne import weich
from _figurinen import PINGU, PINGUF, pinguin, stern
from _form import mal
from _fundus import elefant
from _gestalten import MAUS, MF, maus
from _manege import funkeln, herzen
from _raffen import gerafft
from _werkbank import gedreht

NAME = "paarlauf"
TITEL = "Der Paarlauf"
MODELL = "Opus 5.6"

WAND, BANDE, EIS, EIS_D = (112, 76, 196), (240, 80, 130), (190, 235, 255), (110, 180, 235)
LAEUFT, WIRFT, FAENGT, NICKT, AB, DRUNTER, STEMMT, OBEN, STAUNT, FAELLT, ENDE = 4, 44, 80, 86, 104, 118, 128, 150, 154, 172, 254
JURY = (44, 52, 60)
UMGEFALLEN = [".o...o.o", "kkk.oooo", "kwkwwwwk", "kkkwwwwk", ".kkwwwwk", ".kkkkkk."]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, EIS)
        b.rechteck(0, 15, 64, 1, EIS_D)


def bahn(f):
    """Ort des Elefanten."""
    if f < WIRFT:
        return 8 + 14 * weich(f, LAEUFT, WIRFT - 6)
    if f < AB:
        return 22 - 4 * weich(f, FAENGT, AB)
    if f < OBEN:
        return 18
    return 18 + 9 * math.sin((f - OBEN) * 0.075)


def extra(bild, f, leer):
    x = bahn(f)
    vor = bahn(f + 1) - x
    if f < STEMMT:
        geht = LAEUFT < f < WIRFT - 6
        hebt = WIRFT - 8 <= f < WIRFT + 6
        # der Rüssel trägt die Maus auf der Spitze
        if f < WIRFT - 8 or FAENGT <= f < AB:
            r, mx, my = ((0, 0), (3, 1), (5, 0)), 13, -7
        elif hebt:
            h = weich(f, WIRFT - 8, WIRFT)
            r, mx, my = ((0, 0), (3, 1 - 2 * h), (5, -4 * h)), 13, -7 - 3 * h
        elif f < FAENGT:
            r, mx, my = ((0, 0), (3, 0), (5, -2)), 13, -7
        else:                                           # er setzt sie ab
            r, mx, my = ((0, 0), (3, 2), (4, 4)), 13, 0
        elefant(bild, x, 13, f, r, geht=geht, zu_=DRUNTER <= f, froh=AB > f >= FAENGT)
        if f < WIRFT or FAENGT <= f < AB:
            maus(bild, x + mx, 13 + my, f)
        elif f < FAENGT:                                # sie wirbelt durch die Luft
            p = (f - WIRFT) / (FAENGT - WIRFT)
            y = 5 - 4 * math.sin(math.pi * p) if p < 0.99 else 6
            y = max(3, 4 - 2 * math.sin(math.pi * p))
            gedreht(bild, x + 13, y, MAUS, MF, f * 0.55)
            funkeln(bild, f, round(x) + 13, 4, (255, 240, 150), 6)
        elif f < DRUNTER:                               # sie rutscht unter seinen Bauch
            maus(bild, x + 13 - 12 * weich(f, AB + 6, DRUNTER), 13, f, links=True)
        else:
            maus(bild, x + 1, 13, f, links=False)
        if FAENGT <= f < AB:
            herzen(bild, f, FAENGT, ((round(x) - 9, 5),))
        if geht:                                        # Spuren im Eis
            for k in range(3):
                bild.setze(x - 8 - 3 * k, 14, (255, 255, 255))
    else:                                               # sie stemmt ihn hoch
        p = weich(f, STEMMT, OBEN)
        zittert = (f // 2) % 2 if p < 1 else 0
        links = vor < 0 and f >= OBEN + 4
        y = 12 - 4 * p
        w = (f // 9) % 2
        elefant(bild, x + zittert, y, f, ((0, 0), (3, -1), (5, -2 - w)), links=links, beine=False, froh=f >= STAUNT)
        # die Beine streckt er waagerecht nach hinten
        s = -1 if links else 1
        bild.rechteck(round(x) - 11 if s > 0 else round(x) + 5, round(y) - 2, 6, 2, (150, 170, 222))
        bild.rechteck(round(x) - 12 if s > 0 else round(x) + 11, round(y) - 2, 1, 2, (104, 122, 184))
        maus(bild, x + zittert, 13, f, links=links)
        if p < 1:
            tropfen(bild, f, round(x) + 5, 9, (200, 235, 255))
        else:
            for k in range(3):                          # sie gleitet: Striche hinter ihr
                bild.setze(round(x) - s * (5 + 2 * k + f % 2), 13 - k % 2, (220, 245, 255))
    # die Preisrichter
    for n, jx in enumerate(JURY):
        t = FAELLT + 7 * n
        if f < t:
            nickt = NICKT <= f < AB and (f // 6 + n) % 2
            pinguin(bild, jx, 13 - (1 if nickt else 0), f, links=True, versatz=7 * n, froh=NICKT <= f < AB)
            if NICKT <= f < AB - 2:
                stern(bild, jx, 2 + n % 2, gross=False)
        else:                                           # plumps, auf den Rücken
            p = min(1, (f - t) / 8)
            if p < 0.7:
                gedreht(bild, jx, 9.5 + p, PINGU, PINGUF, math.pi / 2 * p, links=True)
            else:
                mal(bild, jx, 13 - (1 if f % 40 < 4 else 0), UMGEFALLEN, PINGUF)
    if STAUNT <= f < FAELLT + 4:
        ausruf(bild, 47, 0)
        ausruf(bild, 56, 0)
    if f >= FAELLT + 30:                                # Rosen für die Maus
        for k in range(3):
            u = (f + 13 * k) % 39
            if u < 26:
                rx, ry = 40 - u * (0.9 + 0.2 * k), 6 + 0.02 * u * u - 0.5 * u + 0.02 * u * u * 0.6 + k
                if ry > 0 and abs(rx - x) > 11:
                    bild.rechteck(round(rx), round(ry), 2, 2, (255, 70, 110))
                    bild.setze(rx, ry + 2, (90, 220, 110))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

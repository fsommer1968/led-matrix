"""Die Maus schmückt den Christbaum, doch die hungrige Blume im Topf daneben schnappt ihm eine Kugel nach der anderen weg und zuletzt sogar den Stern. Da rumpelt es in ihrem Topf, überall gehen bunte Blüten auf, und nun ist sie selbst der schönste Christbaum."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import scheibe, weich
from _figurinen import bogen, stern, zittern
from _form import strich, tannenbaum
from _gestalten import huepft, maus
from _raffen import gerafft
from _spielkiste import ball
from _stell import zimmer
from _truhe import Ausschnitt

NAME = "schnappblume"
TITEL = "Die Blume, die Christbaumkugeln frisst"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D = (52, 44, 112), (206, 128, 76), (134, 80, 60)
TOPF, TOPF_H = (226, 110, 70), (255, 160, 110)
STIEL, KOPF, INNEN = (70, 210, 90), (255, 220, 80), (190, 20, 60)
BLATT = ((255, 120, 190), (255, 170, 215))
TX, BX, MX = 13, 41, 56                                 # Topf, Baum, Maus
OBEN = 3
# (Wurf der Maus, Ziel am Baum, Farbe)
SCHMUCK = ((12, (45, 9), (255, 90, 90)), (56, (38, 9), (255, 205, 60)), (100, (43, 7), (100, 180, 255)))
STERN = 144
SCHNAPP = 24                                            # so lange nach dem Wurf schnappt sie zu
RUMPELT, WAECHST, FERTIG, ENDE = 184, 196, 218, 254



def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, BODEN, BODEN_D)


def ziele():
    return [(t, z, c) for t, z, c in SCHMUCK] + [(STERN, (BX, OBEN - 1), None)]


def kopfort(f):
    """Ort des Blumenkopfs, Maul offen?, und wie weit sie sich gerade streckt."""
    ruhe = (15 + 1.4 * math.sin(f / 9), 5 + 0.6 * math.sin(f / 7))
    for t, (zx, zy), _ in ziele():
        u = f - t - SCHNAPP
        if -8 <= u < 20:
            if u < 0:                                   # duckt sich zum Sprung
                return ruhe[0] - 1.2 * (u + 8) / 8, ruhe[1] + 1, True
            p = weich(u, 0, 6) - weich(u, 9, 19)
            return ruhe[0] + (zx - (4 if zy < 4 else 0) - ruhe[0]) * p, ruhe[1] + (max(5, min(8, zy)) - ruhe[1]) * p, u < 7
    return ruhe[0], ruhe[1], False


def blume(b, f):
    x, y, offen = kopfort(f)
    if f >= RUMPELT:                                    # sie duckt sich in den Topf
        x, y = 15 - 2 * weich(f, RUMPELT, WAECHST), 5 + 10 * weich(f, RUMPELT, WAECHST)
    weit = x > 20
    punkte = []
    for k in range(9):                                  # gebogener Stiel vom Topf zum Kopf
        q = k / 8
        sx, sy = TX + (x - TX) * q ** (1.0 if weit else 1.6), 9 + (y - 9) * q ** 0.6
        punkte.append((sx - (0 if weit else 2.0 * math.sin(math.pi * q)), sy))
    punkte[-1] = (x, y)
    strich(b, punkte, STIEL)
    strich(b, [(px, py + 1) for px, py in punkte[:-1]], (46, 160, 70))
    for t, _, c in ziele():                             # die Kugel rutscht als Beule den Stiel hinunter
        u = f - t - SCHNAPP - 19
        if 0 <= u < 12:
            px, py = punkte[max(0, 7 - round(u * 7 / 11))]
            b.rechteck(round(px) - 1, round(py) - 1, 3, 3, c or (255, 214, 60))
    x, y = round(x), round(y)
    for k in range(8):                                  # Blütenblätter rundherum
        w = k * math.pi / 4 + 0.4
        scheibe(b, x + round(3.3 * math.cos(w)), y + round(3.3 * math.sin(w)), 1, BLATT[k % 2])
    scheibe(b, x, y, 3.0, BLATT[0])
    scheibe(b, x, y, 2.3, KOPF)
    kaut = any(9 <= f - t - SCHNAPP < 24 for t, _, _ in ziele())
    b.setze(x - 1, y - 1, (40, 20, 50))
    b.setze(x + 1, y - 1, (40, 20, 50))
    if offen:
        b.rechteck(x - 1, y, 3, 3, INNEN)
        b.setze(x - 1, y, (255, 255, 255))
        b.setze(x + 1, y, (255, 255, 255))
    elif kaut and (f // 3) % 2:
        b.rechteck(x - 1, y + 1, 2, 1, INNEN)
    else:
        b.rechteck(x - 1, y + 1, 3, 1, INNEN)


def bluete(b, x, y, farbe, p):
    if p > 0.3:
        b.rechteck(x - 1, y, 3, 1, farbe)
        b.rechteck(x, y - 1, 1, 3, farbe)
        if p > 0.75:
            b.setze(x, y, (255, 250, 210))


def extra(bild, f, leer):
    # der echte Baum
    tannenbaum(bild, BX, OBEN, 12)
    for t, (zx, zy), c in SCHMUCK:
        if t + 9 <= f < t + SCHNAPP + 6:
            ball(bild, zx + 0.5, zy + 1, c)
    if STERN + 9 <= f < STERN + SCHNAPP + 6:
        stern(bild, BX, OBEN - 1, gross=False)
    # die Pflanze
    if f < WAECHST:
        blume(Ausschnitt(bild, 0, 0, 63, 9 if f >= RUMPELT else 13), f)
        for q in (-1, 1):                               # zwei Blätter am Topf
            bild.rechteck(TX - 4 if q < 0 else TX + 2, 9, 3, 1, STIEL)
            bild.setze(TX + 5 * q, 8, STIEL)
    else:
        p = weich(f, WAECHST, FERTIG)
        oben = round(9 - 7 * p)
        tannenbaum(bild, TX, oben, 9, farbe=STIEL, hell=(180, 255, 150), stamm=False)
        for k, (dx, y, c) in enumerate(((-3, 8, (255, 90, 90)), (3, 8, (100, 180, 255)), (0, 5, (255, 205, 60)))):
            bluete(bild, TX + dx, y, c, weich(f, FERTIG - 6 + 5 * k, FERTIG + 4 + 5 * k))
        if f >= FERTIG + 12:
            stern(bild, TX, 1, gross=False)
    # der Topf
    ruck = zittern(f) if RUMPELT <= f < WAECHST + 8 else 0
    bild.rechteck(TX - 5 + ruck, 10, 11, 1, TOPF_H)
    bild.rechteck(TX - 4 + ruck, 11, 9, 3, TOPF)
    if f >= FERTIG:                                     # der Topf lacht zufrieden
        for q in (-1, 1):
            bild.setze(TX + 3 * q, 11, (50, 20, 50))
            bild.setze(TX + 2 * q, 12, (255, 235, 220))
        bild.rechteck(TX - 1, 12, 3, 1, (255, 235, 220))
        bild.rechteck(TX - 1, 13, 3, 1, (255, 235, 220))
    # die Maus wirft Kugeln und Stern
    wirft = any(t <= f < t + 5 for t, _, _ in ziele())
    froh = f >= FERTIG + 14
    maus(bild, MX, 13 - (huepft(f, 2, 12) if froh else 1 if wirft else 0), f, links=True)
    for t, (zx, zy), c in ziele():
        u = f - t
        if -8 <= u < 9:
            x, y = (MX - 5, 10) if u < 0 else bogen(u / 9, MX - 5, 10, zx, zy, 2)
            if c:
                ball(bild, x + 0.5, max(4, y + 1), c)
            else:
                stern(bild, x, max(1, y), gross=False)
        if t + SCHNAPP + 7 <= f < t + SCHNAPP + 22 and f < RUMPELT:
            ausruf(bild, MX, 3)
    if froh:
        herz(bild, 24, 3 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 210)

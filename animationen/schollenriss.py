"""Zwei verliebte Pinguine stehen auf dem Eis, da reißt genau zwischen ihnen ein Spalt auf, und sie treiben weiter und weiter auseinander und winken sich traurig zu. Da taucht dazwischen der Wal auf und macht sich zur Brücke, sie laufen aufeinander zu, und auf seinem Rücken geben sie sich einen Kuss."""

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import huepft, weich
from _figurinen import PINGU, PINGUF
from _form import mal, oval
from _manege import herzen
from _raffen import gerafft
from _stell import zu

NAME = "schollenriss"
TITEL = "Die Brücke aus Wal"
MODELL = "Opus 5.6"

HIMMEL, MEER, MEER_H, EIS, EIS_D = (126, 186, 250), (24, 90, 204), (110, 190, 250), (244, 250, 255), (150, 186, 236)
WAL, WAL_H = (70, 86, 170), (120, 140, 220)
RISS, TREIBT, WEIT, WINKT, WAL_, OBEN, LAUFEN, KUSS, FONTAENE, ENDE = 40, 54, 104, 100, 128, 150, 158, 186, 200, 254


def weg(f):
    """Wie weit ist jede Scholle abgetrieben (Spalten)?"""
    return 14 * weich(f, TREIBT, WEIT)


def hinten(bild, f, leer):
    for b, w, g in ((bild, weg(f), f), (leer, 0, 0)):
        b.rechteck(0, 0, 64, 12, HIMMEL)
        b.rechteck(0, 12, 64, 4, MEER)
        for x in range(0, 64, 9):
            b.rechteck((x + g // 6) % 64, 14, 3, 1, MEER_H)


def scholle(b, x0, x1):
    b.rechteck(round(x0), 11, round(x1 - x0) + 1, 2, EIS)
    b.rechteck(round(x0) + 1, 13, round(x1 - x0) - 1, 1, EIS_D)


def pingu(b, x, y, f, links=False, geht=False, zu_=False, winkt=False, schal=(255, 80, 120), traurig=False):
    z = list(PINGU)
    if zu_ or zu(f, 52, 10 + (7 if links else 0)):
        z[2] = ".kwwwoo"
    if geht and (f // 4) % 2:
        z[-1] = "..oo.oo"
    mal(b, x, y, z, PINGUF, links)
    x = round(x)
    b.rechteck(x - 2, round(y) - 4, 5, 1, schal)
    if winkt:                                           # die Flosse geht auf und ab
        s = -1 if links else 1
        h = (f // 5) % 2
        b.linie(x + 3 * s, y - 3, x + 5 * s, y - 5 - h, PINGUF["k"])
    if traurig and (f // 8) % 3:
        s = -1 if links else 1
        b.setze(x + s, round(y) - 4 + (f // 8) % 3 - 1, (90, 180, 255))


def extra(bild, f, leer):
    w = weg(f)
    # der Wal zwischen den Schollen
    if f >= WAL_:
        p = weich(f, WAL_, OBEN)
        cy = 21 - 6 * p
        oval(bild, 32, cy, 15, 4.6, WAL)
        bild.rechteck(26, round(cy - 4), 13, 1, WAL_H)
        if p > 0.8:                                     # Auge und Lächeln
            if f > KUSS and (f // 12) % 2:
                bild.rechteck(20, 14, 3, 1, (16, 18, 50))
            else:
                bild.rechteck(20, 13, 2, 2, (255, 255, 255))
                bild.setze(21, 14, (16, 18, 50))
        bild.rechteck(0, 15, 64, 1, MEER)
        for x in range(0, 64, 9):
            bild.rechteck((x + f // 6) % 64, 15, 3, 1, MEER_H)
    # die beiden Schollen
    if f < RISS:
        scholle(bild, 8, 55)
    else:
        l, r = 31 - w, 33 + w
        scholle(bild, 8 - w, l)
        scholle(bild, r, 55 + w)
        if f < TREIBT:
            n = min(3, (f - RISS) // 3)                 # der Spalt läuft durchs Eis
            for q in range(n):
                bild.rechteck(31 + (q % 2), 11 + q, 2, 1, MEER)
    # die Pinguine
    if f < LAUFEN:
        x = 4.5 + w
        froh = f < RISS - 4
        winkt = WINKT <= f < OBEN
        traurig = TREIBT + 10 <= f < OBEN - 6
        hops = huepft(f, 1, 9) if froh else 0
        pingu(bild, 32 - x, 10 - hops, f, winkt=winkt, traurig=traurig)
        pingu(bild, 32 + x, 10 - hops, f, links=True, winkt=winkt, traurig=traurig, schal=(255, 210, 60))
        if froh:
            herz(bild, 32, (f // 10) % 2)
        if RISS <= f < TREIBT + 8:
            ausruf(bild, 32, 0, (255, 90, 40))
    else:                                               # über den Rücken aufeinander zu
        p = weich(f, LAUFEN, KUSS)
        x = 18.5 - 15 * p
        y = 10
        kuss = f >= KUSS
        pingu(bild, 32 - x, y, f, geht=not kuss, zu_=kuss)
        pingu(bild, 32 + x + (0 if kuss else 1), y, f, links=True, geht=not kuss, zu_=kuss, schal=(255, 210, 60))
        if kuss:
            herz(bild, 32, (f // 10) % 2)
    if f >= FONTAENE:                                   # der Wal pustet lauter Herzen
        herzen(bild, f, FONTAENE, ((16, 6), (47, 6)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

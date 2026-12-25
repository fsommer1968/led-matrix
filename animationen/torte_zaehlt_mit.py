"""Auf der Torte brennen drei Kerzen, und am Himmel steht eine 3. Der Bär pustet eine aus, da steht dort eine 2, und er pustet noch eine aus, da ist es eine 1. Doch die letzte geht nicht aus, sooft er auch pustet, da macht die Maus auf ihrem Päckchen ganz leise pff, und schon ist sie aus, und das Feuerwerk platzt."""
from szene import szene
from _beiwerk import tropfen
from _brotdose import himmelsfeuer
from _form import mal
from _fundstuecke import DREI, ZWEI
from _gestalten import huepft, maus
from _knopfdose import sitzbaer
from _kramkiste import winternacht
from _raffen import gerafft
from _stoeberkiste import EINS
from _zettelkasten import paeckchen

NAME = "torte_zaehlt_mit"
TITEL = "Drei Kerzen bis Mitternacht"
MODELL = "Opus 5.6"

NACHT = (14, 22, 84)
GOLD, WIND = (255, 214, 60), (190, 214, 255)
BODEN, GUSS, TELLER = (255, 130, 170), (255, 246, 236), (150, 170, 226)
TX = 27                                                 # Mitte der Torte
KERZEN = (TX - 6, TX, TX + 6)
P1, P2, P3, P4, PFF, AUS, FEUER, ENDE = 24, 58, 92, 118, 150, 178, 186, 296


def torte(b):
    b.rechteck(TX - 10, 13, 21, 1, TELLER)
    b.rechteck(TX - 9, 9, 19, 4, BODEN)
    b.rechteck(TX - 9, 9, 19, 1, GUSS)
    b.rechteck(TX - 9, 11, 19, 1, GUSS)
    for k in range(TX - 8, TX + 10, 4):                 # der Guss tropft
        b.rechteck(k, 10, 2, 1, GUSS)


def kerze(b, x, an, weht, f, k):
    """Schlanke Kerze mit Flamme; weht = um so viele Spalten biegt sich die Flamme."""
    farbe = ((90, 190, 255), (255, 214, 60), (120, 230, 130))[k]
    b.rechteck(x, 6, 2, 3, farbe)
    if an:
        d = round(weht)
        flach = abs(d) > 1
        b.rechteck(x, 4, 2, 2, (255, 150, 40))
        b.setze(x, 5, (255, 246, 190))
        b.setze(x + 1, 5, (255, 246, 190))
        if flach:
            b.rechteck(x + (1 if d > 0 else -1), 4, 2, 1, (255, 200, 70))
        else:
            b.rechteck(x + ((f // 5 + k) % 2 if not d else (d > 0)), 3, 1, 1, (255, 200, 70))
    else:
        b.setze(x, 5, (120, 110, 150))


def extra(bild, f, leer):
    winternacht(bild, leer, ((46, 1),))
    # wann welche Kerze ausgeht
    aus = (P1 + 16, P2 + 16, AUS)
    pustet = [t for t in (P1, P2, P3, P4) if t <= f < t + (18 if t in (P1, P2) else 22)]
    holt = [t for t in (P1, P2, P3, P4) if t - 10 <= f < t]
    ziel = 0 if f < P1 + 20 else 1 if f < P2 + 20 else 2
    fertig = f >= AUS
    # die Zahl am Himmel zählt die Kerzen
    n = sum(f < t for t in aus)
    if n and f < FEUER:
        mal(bild, 54.5, 11, {3: DREI, 2: ZWEI, 1: EINS}[n], {"y": GOLD})
    # der Bär
    froh = f >= FEUER
    hop = huepft(f, 1, 9) if froh else 0
    sitzbaer(bild, 7 - (1 if holt else 0), 13 - hop, f, blick=0 if froh else 1, augen="zu" if pustet else "froh" if froh else "auf", mund="pustet" if pustet or holt or froh else "zu", backen=bool(holt or pustet))
    if P3 + 24 <= f < PFF:
        tropfen(bild, f, 13, 2)
    torte(bild)
    for k, x in enumerate(KERZEN):
        an = f < aus[k]
        weht = 0
        if pustet and k == ziel:
            weht = 2 if (f // 3) % 2 else 1
        if PFF + 10 <= f < AUS and k == 2:
            weht = -1 if (f // 4) % 2 else -2
        kerze(bild, x, an, weht, f, k)
        u = f - aus[k]
        if 0 <= u < 20:                                 # ein Rauchfaden
            for q in range(3):
                y = 4 - u // 5 - q
                if y >= 0:
                    bild.setze(x + (q + u // 4) % 2, y, (150, 156, 200))
    if pustet:                                          # seine Puste
        for k in range(3):
            u = (f * 2 + 6 * k) % 17
            x0 = 13 + u
            for q in range(3):
                if x0 + q < KERZEN[ziel] - 1 and not any(kx <= x0 + q <= kx + 1 for kx in KERZEN):
                    bild.setze(x0 + q, 4 + k % 2 + (k == 2) * 3, WIND)
    # die Maus sitzt auf ihrem Päckchen und macht nur ein ganz kleines pff
    mhop = huepft(f, 2, 9) if froh else 0
    lehnt = 1 if PFF - 6 <= f < AUS + 4 else 0
    paeckchen(bild, 41, 13, 7, 4, (170, 110, 240), GOLD, schleife=False)
    maus(bild, 44 - lehnt, 9 - mhop, f, links=True, schal=(255, 90, 120))
    if PFF <= f < AUS + 2:                              # zwei kleine Wölkchen schweben zur Flamme
        for k in range(3):
            p = (f - PFF - 7 * k) / 14
            if 0 <= p < 1:
                x, y = 39 - 4 * p, 6 - 1.2 * p
                bild.rechteck(round(x), round(y), 2, 2 if k == 1 else 1, (250, 252, 255))
    himmelsfeuer(bild, f, ((FEUER, 54, 6, 5, (255, 90, 120)), (FEUER + 22, 57, 5, 5, GOLD), (FEUER + 42, 54, 6, 5, (90, 220, 255)),
                           (FEUER + 64, 57, 5, 5, (130, 240, 130))), NACHT)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 208)

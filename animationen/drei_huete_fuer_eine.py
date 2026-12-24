"""Pinguin, Bär und Maus tragen jeder ein Hütchen, ein rotes, ein gelbes und ein blaues. Beim ersten Knall hüpfen die Hütchen vor Schreck in die Höhe und landen eines weiter auf dem falschen Kopf, und beim zweiten Knall noch einmal. Beim dritten landen alle drei übereinander auf der kleinen Maus, und die anderen lachen."""
from szene import szene
from _form import mal
from _gestalten import huepft, maus, wurf
from _kramkiste import winternacht
from _raffen import gerafft
from _setzkasten import herzchen, pingu
from _strahlen import strahlen
from _wunderkammer import schaubaer

NAME = "drei_huete_fuer_eine"
TITEL = "Drei Hütchen für die Maus"
MODELL = "Opus 5.6"

HIMMEL = (14, 22, 84)
FARBEN = ((250, 60, 80), (255, 214, 60), (80, 160, 255))
ORTE = (15, 32, 49)
KOPF = (5, 7, 8)                                        # unterste Hutzeile auf jedem Kopf
KNALL = (44, 88, 132)
FLUG, FROH, ENDE = 22, 166, 236


def hinten(bild, f, leer):
    winternacht(bild, leer, ())


def huetchen(b, x, y, farbe):
    """Spitzes Hütchen, 5 breit und 3 hoch, unterste Zeile y."""
    mal(b, x + 0.5, y, ["..w..", ".ccc.", "ccccc"], {"w": (255, 255, 255), "c": farbe})


def extra(bild, f, leer):
    froh = f >= FROH
    # die Raketen platzen links und rechts am Himmel
    for t, x, c in ((KNALL[0], 5, (255, 130, 220)), (KNALL[1], 59, (120, 230, 130)), (KNALL[2], 5, (255, 160, 60)), (KNALL[2] + 6, 59, (90, 200, 255)), (FROH + 10, 5, (120, 230, 130)), (FROH + 24, 59, (255, 130, 220)), (FROH + 40, 5, (255, 214, 60))):
        strahlen(bild, f, t, x, 4, ((255, 250, 210), c), 4, HIMMEL, 28)
    # jeder zuckt beim Knall zusammen und hüpft
    schreck = any(t <= f < t + 12 for t in KNALL)
    t0 = max([t for t in KNALL if f >= t] or [0])
    hop = huepft(f - t0, 2, 12) if schreck else 0
    lacht = [huepft(f + 4 * k, 2, 9) if froh and k < 2 else 0 for k in range(3)]
    pingu(bild, ORTE[0], 13 - hop - lacht[0], f, froh=froh, staunt=schreck or not froh and f > KNALL[0], schal=(255, 150, 60))
    schaubaer(bild, ORTE[1], 13 - hop - lacht[1], f, blick=1 if froh or f >= KNALL[2] + FLUG else 0, staunt=schreck, froh=froh)
    wackelt = ((f // 6) % 2 if f >= KNALL[2] + FLUG else 0)
    maus(bild, ORTE[2], 13 - hop, f, links=f < KNALL[0] or f >= KNALL[2] + FLUG, schal=(120, 230, 120))
    # die Hütchen
    for k in range(3):
        # auf welchem Kopf sitzt es nach wie vielen Knallen?
        n = sum(1 for t in KNALL if f >= t)
        platz = lambda m: ((k + m) % 3) if m < 3 else 2
        hoch = lambda m: KOPF[platz(m)] if m < 3 else 8 - 3 * k
        if n and f < KNALL[n - 1] + FLUG:
            p = (f - KNALL[n - 1]) / FLUG
            x, y = wurf(p, ORTE[platz(n - 1)], hoch(n - 1), ORTE[platz(n)], hoch(n), 1.2)
            y = max(2, y)
        else:
            x, y = ORTE[platz(n)], hoch(n)
            if n == 3:
                x += wackelt * k * (0.5 if (f // 12) % 2 else -0.5)
            elif schreck:
                y -= hop
        huetchen(bild, round(x), round(y), FARBEN[k])
    if froh:
        herzchen(bild, 24, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 196)

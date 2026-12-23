"""Die Maus im Frack dirigiert das Feuerwerk, hebt sie die linke Pfote, platzt es links, hebt sie die rechte, platzt es rechts, da summt ihr eine Biene um die Nase. Sie schlägt mit dem Taktstock wild danach, und am Himmel geht alles auf einmal los, es wird das schönste Feuerwerk, und die Biene verbeugt sich mit."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _form import mal
from _raffen import gerafft
from _stell import zu
from _strahlen import strahlen

NAME = "taktstock"
TITEL = "Das Feuerwerkskonzert"
MODELL = "Opus 5.6"

NACHT, PULT, PULT_H, BODEN, BODEN_H = (18, 22, 86), (150, 50, 70), (240, 190, 80), (90, 90, 140), (220, 228, 250)
# Maus von vorn im Frack, 9 breit und 8 hoch
MAUS = [".aa...aa.", "aAAbbbAAa", ".abbbbba.", "..kbbbk..", "..bbabb..", "..swrws..", ".sswwwss.", "..ss.ss.."]
MF = {"a": (255, 120, 160), "A": (255, 180, 200), "b": (190, 194, 220), "k": (20, 12, 40), "s": (70, 60, 150), "w": (255, 255, 255), "r": (255, 60, 90)}
FARBEN = ((255, 215, 70), (255, 90, 150), (110, 200, 255), (130, 240, 140), (255, 150, 60))
MX, MY = 32, 11
LINKS, RECHTS = (18, 58), (38, 78)                      # Einsätze
BIENE_, LANDET, WILD, SCHLUSS, VERBEUGT, ENDE = 88, 108, 122, 190, 206, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, NACHT)
        b.rechteck(0, 14, 64, 1, BODEN_H)
        b.rechteck(0, 15, 64, 1, BODEN)
        b.rechteck(MX - 6, 12, 13, 1, PULT_H)
        b.rechteck(MX - 5, 13, 11, 1, PULT)
    for n, t in enumerate(LINKS):
        strahlen(bild, f, t + 4, 13, 6, ((255, 250, 210), FARBEN[n]), 6, NACHT, 28)
    for n, t in enumerate(RECHTS):
        strahlen(bild, f, t + 4, 51, 6, ((255, 250, 210), FARBEN[n + 2]), 6, NACHT, 28)
    if f >= WILD:                                       # alles auf einmal
        orte = ((8, 5), (55, 4), (19, 8), (45, 7), (13, 3), (50, 9), (6, 9), (58, 8), (18, 4), (46, 3))
        for n in range(10):
            strahlen(bild, f, WILD + 2 + 7 * n, *orte[n], ((255, 250, 210), FARBEN[n % 5]), 5, NACHT, 26)


def maus(b, f, y, links=0.0, rechts=0.0, wild=False, schielt=False, verbeugt=False):
    """links und rechts = wie hoch die Pfoten sind (0 bis 1); in der rechten steckt der Taktstock."""
    z = list(MAUS)
    if zu(f, 52, 14) or verbeugt:
        z[3] = "..bbbbb.."
    if schielt:
        z[3] = "..bkbkb.."
    if verbeugt:
        z = z[:4] + z[5:7] + z[7:]
        y = y
    mal(b, MX + 0.5, y, z, MF)
    fuss = y
    for s, h in ((-1, links), (1, rechts)):
        x0, y0 = MX + 3 * s, fuss - 2
        if wild:
            w = f * 0.9 + (0 if s > 0 else 2)
            x1, y1 = MX + s * (6 + round(math.cos(w))), fuss - 4 + round(3 * math.sin(w))
        else:
            x1, y1 = MX + 6 * s, round(fuss - 1 - 6 * h)
        b.linie(x0, y0, x1, y1, MF["s"])
        b.setze(x1, y1, MF["b"])
        if s > 0 and not verbeugt:
            if wild:
                b.linie(x1, y1, x1 + round(3 * math.cos(f * 0.9)), y1 - 2 + round(2 * math.sin(f * 0.9)), (255, 250, 230))
            else:
                b.linie(x1, y1, x1 + 2, y1 - 3, (255, 250, 230))


def biene(b, x, y, f):
    """Gestreifte Biene mit schwirrenden Flügeln, 5 breit und 4 hoch, Mitte (x, y)."""
    z = ["..ww.", ".www.", "ykyky", "ykyky"] if (f // 2) % 2 else [".....", "wwww.", "ykyky", "ykyky"]
    mal(b, round(x) + 0.5, round(y) + 1, z, {"y": (255, 214, 40), "w": (225, 240, 255), "k": (60, 34, 20)})


def extra(bild, f, leer):
    links = sum(weich(f, t - 4, t + 3) * (1 - weich(f, t + 10, t + 18)) for t in LINKS)
    rechts = sum(weich(f, t - 4, t + 3) * (1 - weich(f, t + 10, t + 18)) for t in RECHTS)
    wild = WILD <= f < SCHLUSS
    if SCHLUSS <= f < VERBEUGT:
        links = rechts = 1.0
    verbeugt = f >= VERBEUGT and (f - VERBEUGT) % 26 < 15
    y = MY - (1 if wild and (f // 3) % 2 else 0)
    maus(bild, f, y, links, rechts, wild, schielt=LANDET <= f < WILD, verbeugt=verbeugt)
    # die Biene
    if BIENE_ <= f < LANDET:
        p = weich(f, BIENE_, LANDET)
        biene(bild, 62 - 30 * p, 2 + 5 * p + 2 * math.sin(f * 0.5) * (1 - p), f)
    elif LANDET <= f < WILD:                            # sitzt auf der Nase
        biene(bild, MX, 7, 2 * (f // 6))
        if (f // 4) % 2:
            ausruf(bild, MX + 8, 1)
    elif wild:                                          # sie schwirrt um den Kopf
        w = f * 0.33
        biene(bild, MX + 10 * math.cos(w), 4 + 3.0 * math.sin(w * 1.3), f)
    elif f >= SCHLUSS:                                  # und verbeugt sich mit
        p = weich(f, SCHLUSS, VERBEUGT)
        biene(bild, 43 + p, (3 + 5 * p) + (2 if verbeugt else 0), f)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

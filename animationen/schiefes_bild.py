"""Das Bild an der Wand hängt schief, und den Bären stört das furchtbar, er rückt es gerade, da kippt auf einmal das ganze Zimmer schief, und Christbaum, Maus und Bär rutschen in die eine Ecke. Er rückt noch einmal, und sie rutschen in die andere, da hängt er das Bild wieder schief, und alles ist, wie es sein soll."""
from szene import szene
from _beiwerk import ausruf, frage
from _buehne import huepft, weich
from _gestalten import maus
from _kabinett import baerseit, geneigt, stufen
from _manege import herzen
from _raffen import gerafft
from _truhe import baumlicht
from basis import Bild

NAME = "schiefes_bild"
TITEL = "Das schiefe Bild"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D = (44, 92, 132), (200, 124, 74), (130, 76, 52)
GOLD, GOLD_D = (255, 205, 60), (200, 130, 30)
STOERT, RUECKT, KIPPT, DREHT, KIPPT2, ZURUECK, GERADE, FROH, ENDE = 20, 44, 52, 104, 112, 164, 172, 190, 254


def bildneigung(f):
    """Wie schief das Bild hängt: 0.28 am Anfang und am Ende."""
    return 0.28 - 0.28 * weich(f, RUECKT, KIPPT) + 0.56 * weich(f, DREHT, KIPPT2) - 0.28 * weich(f, ZURUECK, GERADE)


def zimmerneigung(f):
    return 0.13 * (weich(f, KIPPT - 2, KIPPT + 10) - 2 * weich(f, KIPPT2 - 2, KIPPT2 + 12) + weich(f, GERADE - 2, GERADE + 10))


def rutscht(f, x0, x1, x2, spaet=0):
    """Ort: erst x0, nach dem ersten Kippen x1, nach dem zweiten x2."""
    a = min(1, max(0, (f - KIPPT - 4 - spaet) / 18)) ** 2
    c = min(1, max(0, (f - KIPPT2 - 4 - spaet) / 20)) ** 2
    return x0 + (x1 - x0) * a + (x2 - x1) * c


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, WAND)
        b.rechteck(0, 13, 64, 1, BODEN)
        b.rechteck(0, 14, 64, 2, BODEN_D)


def gemaelde(b, f):
    """Goldener Rahmen mit Winterbild, neigt sich um seine Mitte."""
    n = bildneigung(f)
    for x in range(26, 41):
        d = round((x - 33) * n)
        for y in range(0, 7):
            yy = y + d
            rand = x in (26, 40) or y in (0, 6)
            if rand:
                c = GOLD if y == 0 or x == 26 else GOLD_D
            elif y >= 5 - (2 if 32 <= x <= 36 else 1 if 30 <= x <= 38 else 0):
                c = (255, 255, 255)
            elif x == 29 and y == 2:
                c = (255, 230, 100)
            else:
                c = (120, 60, 150)
            b.setze(x, yy + 1, c)


def extra(bild, f, leer):
    raum = Bild(WAND)
    raum.rechteck(0, 13, 64, 1, BODEN)
    raum.rechteck(0, 14, 64, 2, BODEN_D)
    n = stufen(zimmerneigung(f) / 0.13, 6) * 0.13
    geneigt(bild, raum, n)
    gemaelde(bild, f)                                   # das Bild hängt hinter den Figuren
    raum = Bild(None)
    # Christbaum, Maus und Kugel rutschen mit
    bx = rutscht(f, 6, 21, 6, 3)
    x = round(bx)
    baumlicht(raum, x, 5, 11, f)
    raum.rechteck(x - 1, 12, 3, 1, (120, 70, 35))
    raum.setze(x, 4, GOLD)
    mx = rutscht(f, 58, 60, 52)
    maus(raum, mx, 12 - (huepft(f, 2, 9) if f > FROH else 0), f, links=True, zu_=False)
    kugel = rutscht(f, 50, 53, 45, -3)
    raum.rechteck(round(kugel) - 1, 10, 3, 3, (240, 50, 80))
    raum.setze(round(kugel) - 1, 10, (255, 200, 210))
    # der Bär
    x = rutscht(f, 18, 46, 18, 2)
    links = KIPPT + 24 < f < KIPPT2 + 20
    fliegt = KIPPT + 4 < f < KIPPT + 24 or KIPPT2 + 4 < f < KIPPT2 + 26
    baerseit(raum, x, 12, f, links=links, geht=fliegt, froh=f > FROH)
    figuren = Bild(None)
    geneigt(figuren, raum, n)
    for z, q in zip(bild.px, figuren.px):
        z[:] = [a if c is None else c for a, c in zip(z, q)]
    # der Arm am Rahmen
    if RUECKT - 6 <= f < KIPPT + 2 or ZURUECK - 6 <= f < GERADE + 2:
        bild.rechteck(22, 6, 4, 2, (190, 114, 54))
    if DREHT - 6 <= f < KIPPT2 + 2:
        bild.rechteck(41, 7, 3, 2, (190, 114, 54))
    if STOERT <= f < RUECKT - 6:
        frage(bild, 12, 0)
    if KIPPT + 6 <= f < KIPPT + 26:
        ausruf(bild, 55, 1)
    if KIPPT2 + 10 <= f < KIPPT2 + 30:
        ausruf(bild, 9, 0)
    if f > FROH:
        herzen(bild, f, FROH, ((48, 3),))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

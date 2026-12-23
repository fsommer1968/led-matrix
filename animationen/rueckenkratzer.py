"""Dem Bären juckt der Rücken, und er schubbert sich genüsslich am geschmückten Christbaum, hinauf und hinunter. Zufrieden geht er davon, und alle Kugeln hängen nun an ihm, der Baum ist kahl, da kommt die Maus mit der letzten Kugel, schaut sich um und hängt sie einfach ihm an die Nase."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _buehne import weich
from _figurinen import bogen
from _form import tannenbaum
from _gestalten import huepft, maus
from _kabinett import baerseit
from _raffen import gerafft
from _stell import zimmer

NAME = "rueckenkratzer"
TITEL = "Der Bär kratzt sich am Christbaum"
MODELL = "Opus 5.6"

WAND = (62, 40, 100)
TX, OBEN = 46, 2                                        # Christbaum
JUCKT, SIEHT, GEHT, LEHNT, REIBT, FERTIG, FORT, DA, MAUS, RATLOS, WEITER, WIRFT, HAENGT, ENDE = 22, 48, 60, 78, 84, 142, 146, 172, 160, 178, 194, 212, 224, 254
R, G, B, P = (255, 60, 70), (255, 210, 60), (90, 170, 255), (255, 110, 210)
# Ort am Baum, Ort am Rücken des Bären (von der Mitte nach hinten und von den Füßen nach oben), Farbe
KUGELN = (((43, 7), (3, 8), R), ((41, 10), (4, 4), G), ((46, 5), (0, 9), B), ((45, 10), (1, 5), P), ((49, 8), (4, 6), G),
          ((39, 12), (3, 2), B), ((50, 11), (2, 7), R), ((44, 12), (0, 2), G), ((53, 12), (1, 3), P))


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)


def kugel(b, x, y, c):
    b.rechteck(round(x), round(y), 2, 2, c)
    b.setze(round(x), round(y), tuple(min(255, v + 110) for v in c))


def ruck(b, bx, by):
    """Kleine rote Zacken: hier juckt es."""
    for dx, dy in ((0, 0), (-1, 1), (0, 2), (-1, 3)):
        b.setze(bx + dx, by + dy, (255, 90, 80))


def extra(bild, f, leer):
    reibt = REIBT <= f < FERTIG
    wo = math.sin((f - REIBT) * 0.42) if reibt else 0
    # der Baum wackelt mit
    tx = TX + (round(wo) if reibt else 0)
    tannenbaum(bild, tx, OBEN, 12)
    # der Bär
    links = False
    if f < GEHT:
        bx, geht = -7 + 25 * weich(f, 0, JUCKT), f < JUCKT
    elif f < LEHNT:
        bx, geht = 18 + 19 * weich(f, GEHT, LEHNT), True
    elif f < FORT:
        bx, geht, links = 37, False, True
    else:
        bx, geht = 37 - 23 * weich(f, FORT, DA), f < DA
        links = f < MAUS + 24
    juckt = JUCKT <= f < GEHT
    by = 13 - (1 if reibt and wo > 0.3 else 0) - (1 if juckt and (f // 3) % 2 and f < SIEHT else 0)
    froh = reibt or DA <= f < RATLOS or f >= HAENGT + 4
    s = 1 if links else -1                              # hinten ist rechts, wenn er nach links schaut
    baerseit(bild, bx, by, f, links=links, geht=geht, zu_=reibt or juckt and f < SIEHT and (f // 6) % 2 == 0, froh=froh)
    if juckt and f < SIEHT and (f // 4) % 2:
        ruck(bild, 10, 4)
    if SIEHT <= f < GEHT:
        ausruf(bild, 26, 1)
    if reibt:                                           # es ratscht
        for k in range(2):
            if (f // 3 + k) % 2:
                bild.rechteck(33 - 2 * k, 1 + k, 2, 1, (255, 236, 150))
                bild.rechteck(43 + 2 * k, 1 + k - (k > 0), 2, 1, (255, 236, 150))
    # die Kugeln wandern vom Baum auf seinen Rücken
    for k, ((ax, ay), (dx, dy), c) in enumerate(KUGELN):
        t = REIBT + 8 + 5 * k
        zx, zy = round(bx) + (dx if s > 0 else -dx - 1), by - dy
        p = min(1, max(0, (f - t) / 6))
        x, y = (ax + (tx - TX), ay) if p == 0 else (ax + (zx - ax) * p, ay + (zy - ay) * p)
        kugel(bild, x, y, c)
    # der Stern
    t = REIBT + 48
    p = min(1, max(0, (f - t) / 7))
    zx, zy = round(bx) + (1 if s > 0 else -1), by - 11
    x, y = tx + (zx - tx) * p, 1 + (zy - 1) * p
    for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, -1)):
        bild.setze(round(x) + dx, round(y) + dy, (255, 225, 70))
    # die Maus mit der letzten Kugel
    if f >= MAUS:
        if f < WEITER:
            mx, mgeht = 70 - 9 * weich(f, MAUS, RATLOS - 4), f < RATLOS - 4
        else:
            mx, mgeht = 61 - 32 * weich(f, WEITER, WIRFT), f < WIRFT
        maus(bild, mx, 13 - ((f // 3) % 2 if mgeht else huepft(f, 2, 8) if f >= HAENGT + 4 else 0), f, links=True, zu_=f > HAENGT + 4 and (f // 9) % 2)
        if f < WIRFT:
            kugel(bild, round(mx) - 5, 10, R)
        else:
            x, y = bogen((f - WIRFT) / (HAENGT - WIRFT), 24, 10, 20, 7, 2)
            kugel(bild, x if f < HAENGT else round(bx) + 5, y if f < HAENGT else by - 6, R)
        if RATLOS <= f < WEITER:
            frage(bild, 58, 1)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)

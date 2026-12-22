"""Dem großen Nussknacker ist die Backe dick geschwollen, und er jammert, da steigt die Maus mit der Laterne in seinen Mund. Es rumpelt, und heraus zieht sie eine Nuss, die größer ist als sie selbst, und er strahlt wieder mit allen Zähnen."""
import math

from szene import eff, szene
from _buehne import scheibe, weich
from _form import glanz
from _gestalten import maus, wurf
from _stell import platzer, zimmer, zu

NAME = "zahnwehnuss"
TITEL = "Zahnweh beim Nussknacker"
MODELL = "Opus 5.6"

WAND = (30, 44, 104)
ROT, GOLD, HAUT, HAAR, SCHWARZ, RACHEN = (225, 30, 45), (255, 205, 50), (240, 195, 155), (240, 242, 255), (15, 12, 25), (110, 12, 40)
BACKE = (255, 90, 85)
NUSS = ["..nnnnn..", ".nhhdnnn.", "nhnndnnnn", "nhndnnndn", "nnndnndnn", ".nnndnnn.", "..nnnnn.."]
NC = {"n": (215, 145, 65), "h": (255, 205, 125), "d": (130, 75, 30)}
NX = 43                                                 # Mitte des Nussknackers
KOMMT, OFFEN, HINEIN, DRIN, ZIEHT, PLOPP, LANDET, STRAHLT, ENDE = 14, 46, 58, 70, 104, 134, 150, 160, 232


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (150, 85, 40), (95, 50, 25))


def klappe(f):
    """Wie viele Zeilen der Mund offen ist (0 bis 6)."""
    return round(5 * weich(f, OFFEN, OFFEN + 8) * (1 - weich(f, LANDET - 6, LANDET + 4)))


def kopf(bild, f):
    weh = f < PLOPP
    rumpelt = DRIN + 8 <= f < PLOPP
    x = NX + ((f // 2) % 2 if rumpelt and f % 14 < 9 else 0) + (round(math.sin(f * 0.5)) if f < OFFEN and f % 30 > 16 else 0)
    offen = klappe(f)
    bild.rechteck(x - 11, 4, 22, 9, HAAR)               # Haar und Bart
    bild.rechteck(x - 9, 13, 18, 1, HAAR)
    bild.rechteck(x - 9, 0, 18, 3, ROT)                 # die hohe Mütze
    bild.rechteck(x - 1, 0, 2, 2, GOLD)
    bild.rechteck(x - 10, 3, 20, 1, GOLD)
    bild.rechteck(x - 8, 4, 16, 9, HAUT)
    for s in (-1, 1):                                   # Augen, Brauen
        ax = x - 6 if s < 0 else x + 3
        if weh and f % 30 > 16 and f < OFFEN or not weh and zu(f, 40) or rumpelt and f % 14 < 9:
            bild.rechteck(ax, 5, 3, 1, SCHWARZ)
        else:
            bild.rechteck(ax, 4, 3, 2, (255, 255, 255))
            bild.rechteck(ax + (0 if f < HINEIN or not weh else 1), 4 if not weh else 5, 1 if weh else 2, 1 if weh else 2, SCHWARZ)
    bild.rechteck(x - 1, 5, 2, 2, (255, 130, 110))      # Nase
    bild.rechteck(x - 6, 7, 12, 1, SCHWARZ)             # Schnurrbart
    bild.rechteck(x - 7, 6, 1, 1, SCHWARZ)
    bild.rechteck(x + 6, 6, 1, 1, SCHWARZ)
    if offen:                                           # der Mund: oben Zähne, dahinter dunkel
        bild.rechteck(x - 6, 8, 12, offen, RACHEN)
        for k in range(6):
            bild.rechteck(x - 6 + 2 * k, 8, 1, 1, (255, 255, 255))
        if offen > 4:
            bild.rechteck(x - 6, 13, 12, 1, HAUT)
    elif f >= LANDET:                                   # das breite Lachen
        bild.rechteck(x - 7, 8, 14, 1, (255, 255, 255))
        bild.rechteck(x - 6, 9, 12, 2, (255, 255, 255))
        for k in range(5):
            bild.rechteck(x - 4 + 2 * k, 9, 1, 1, (170, 175, 205))
        bild.rechteck(x - 5, 11, 10, 1, (200, 40, 60))
    else:                                               # verkniffen
        for k in range(6):
            bild.setze(x - 5 + 2 * k, 9 + k % 2, SCHWARZ)
            bild.setze(x - 4 + 2 * k, 9 + k % 2, SCHWARZ)
    if weh:                                             # die dicke Backe pocht
        r = 3.6 if (f // 8) % 2 else 3.0
        scheibe(bild, x + 9, 9, r, BACKE)
        bild.rechteck(x + 8, 7, 3, 1, (255, 165, 150))
        if (f // 8) % 2:
            for dx, dy in ((14, 5), (15, 9), (14, 13)):
                bild.rechteck(x + dx, dy, 3, 1, GOLD)
        if f < HINEIN:                                  # Tränen
            u = f % 16
            bild.rechteck(x - 7, 6 + u // 2, 1, 2, (60, 160, 255))
    else:
        scheibe(bild, x - 7, 8, 0.8, (255, 150, 130))
        scheibe(bild, x + 7, 8, 0.8, (255, 150, 130))
    return x


def laterne(bild, x, y, f):
    x, y = round(x), round(y)
    bild.setze(x, y - 2, (200, 205, 225))
    bild.rechteck(x - 1, y - 1, 3, 2, (255, 235, 110) if (f // 5) % 3 else (255, 200, 60))


def nuss(bild, x, y):
    bild.figur(round(x) - 4, round(y) - 3, NUSS, NC)


def extra(bild, f, leer):
    x = kopf(bild, f)
    if f < KOMMT:
        return
    if f < HINEIN:
        p = weich(f, KOMMT, OFFEN - 6)
        mx = -6 + 26 * p
        maus(bild, mx, 13 - (1 if 0 < p < 1 and (f // 4) % 2 else 0), f)
        laterne(bild, mx + 5, 10, f)
    elif f < DRIN:                                      # hopp, hinein
        mx, my = wurf((f - HINEIN) / (DRIN - HINEIN), 20, 13, 41, 12, 3)
        maus(bild, mx, my, f)
        laterne(bild, mx + 4, my - 3, f)
    elif f < ZIEHT:                                     # drinnen tanzt nur noch das Licht
        lx = x + round(3 * math.sin((f - DRIN) * 0.3))
        bild.rechteck(lx - 1, 9, 3, 3, (255, 190, 60))
        bild.rechteck(lx, 10, 1, 1, (255, 250, 190))
    elif f < PLOPP:                                     # hau ruck, rückwärts wieder heraus
        ruck = 2 * weich(f % 10, 0, 5) if f < PLOPP - 4 else 2
        nuss(bild, x + 1 - ruck * 0.6, 10)
        bild.rechteck(x - 6, 13, 12, 1, HAUT)
        maus(bild, x - 7 - ruck, 12, f)
    else:
        p = min(1, (f - PLOPP) / (LANDET - PLOPP))
        nx, ny = wurf(p, NX - 2, 10, 13, 10, 4)
        mx, my = wurf(p, NX - 9, 12, 22, 13, 4)
        nuss(bild, nx, ny)
        if f < STRAHLT + 8:
            maus(bild, mx, my, f, links=p >= 1)
        else:                                           # und stolz oben hinauf
            q = min(1, (f - STRAHLT - 8) / 12)
            mx, my = wurf(q, 22, 13, 13, 6, 3)
            maus(bild, mx, my - ((f // 8) % 2 if q >= 1 else 0), f)
    if f >= STRAHLT:
        glanz(bild, f, NX - 5, 9)
        glanz(bild, f, NX + 4, 9)
    platzer(bild, f, PLOPP, NX - 9, 9, GOLD, 7, 10)


bilder = szene("kammer", [], [eff("frage", OFFEN - 6, 14, 26, 5), eff("ausruf", LANDET + 2, 12, 22, 3), eff("herz", STRAHLT + 22, 40, 24, 5)], ende=ENDE, hinten=hinten, extra=extra)

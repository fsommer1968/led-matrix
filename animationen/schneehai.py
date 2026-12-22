"""Eine graue Haifischflosse gleitet durch den tiefen Schnee, alle Kinder rennen davon, und sie zieht Kreise um den letzten zitternden Hasen. Da taucht der kleine Hund auf, der sich die Flosse auf den Rücken gebunden hat, und zuletzt schwimmen Flosse und Hasenohren zusammen durch den Schnee."""
import math

from szene import eff, gestalt, szene
from _buehne import weich
from _stell import stell

NAME = "schneehai"
TITEL = "Der Schneehai"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN = (30, 70, 170), (238, 243, 255), (170, 186, 230)
FLOSSE, FLOSSE_H = (100, 112, 140), (160, 174, 200)
RAND = 10                                               # Oberkante des Schnees
HX = 32                                                 # hier steht der Hase
KOMMT, FLUCHT, KREIS, HALT, TAUCHT, OBEN, FREUT, AB, ENDE = 14, 34, 62, 130, 138, 150, 156, 188, 236


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, RAND, HIMMEL)


def schnee(bild):
    bild.rechteck(0, RAND, 64, 1, SCHNEE)
    bild.rechteck(0, RAND + 1, 64, 5, SCHNEE)


def flosse(bild, x, links=False, unten=RAND, gurt=False):
    """Dreieckige Rückenflosse, hinten eingebuchtet."""
    x = round(x)
    for k, (a, b) in enumerate(((2, 1), (1, 3), (0, 4), (-2, 6), (-3, 8))):
        xa = x + 1 - a - b if links else x + a - 3
        bild.rechteck(xa, unten - 5 + k, b, 1, FLOSSE)
        bild.setze(xa + (0 if links else b - 1), unten - 5 + k, FLOSSE_H)


def bugwelle(bild, x, f, links):
    r = -1 if links else 1
    for k in range(3):
        bild.setze(x + r * (6 + k), RAND - 1 - ((f // 3 + k) % 2), SCHNEE)
    for k in range(1, 5):                               # die Furche dahinter
        bild.rechteck(round(x - r * (4 + 3 * k)), RAND, 2, 1, SCHATTEN)


def flossenort(f):
    """(x, nach links?, vorn?)"""
    if f < KREIS:
        x = -10 + 30 * (f - KOMMT) / (KREIS - KOMMT)
        return x, False, True
    w = (f - KREIS) / (HALT - KREIS) * 4 * math.pi      # zwei Runden um den Hasen
    x = HX - 12 * math.cos(w)
    return x, math.sin(w) < 0, math.sin(w) >= 0


def kinder(bild, f):
    for n, (name, x) in enumerate((("kind_rot", 44), ("kind_gelb", 53), ("maeuschen", 20))):
        los = FLUCHT + (0, 4, -4)[n]
        if f < los:
            h = "steht"
            y = RAND - 1
            if f >= KOMMT + 8:                          # da ist doch etwas
                h = "jubelt" if n < 2 else "schreck"
                y -= (f // 3) % 2
            stell(bild, name, x, y, h, 0, f < KOMMT + 8 and n == 1 or f >= KOMMT + 6 and n < 2)
        else:
            x += 1.9 * (f - los)
            if x < 70:
                hopp = 3 if n == 2 and 26 < x < 40 else 0
                stell(bild, name, x, RAND - 1 - hopp, "geht", f // 3)


def hase(bild, f):
    if f < AB + 10:
        zittert = (f // 2) % 2 if KOMMT + 12 <= f < TAUCHT + 6 else 0
        y = RAND - 1
        if f >= FREUT:
            y -= round(2 * abs(math.sin((f - FREUT) * 0.35)))
        h = "maennchen" if f < FREUT - 4 and f >= KOMMT + 10 else "steht"
        x = HX + zittert
        links = f < KREIS or flossenort(min(f, HALT))[0] < HX if f < HALT else True
        if f >= AB:                                     # und taucht kopfüber unter
            z, c = gestalt("hase", "steht")
            tief = min(f - AB, len(z) - 1)
            bild.figur(HX - 4, RAND - len(z) + tief, z[:len(z) - tief], c)
            return
        stell(bild, "hase", x, y, h, 0, links)


def hund(bild, f):
    if not TAUCHT <= f < AB + 10:
        return
    hoch = 6 * weich(f, TAUCHT, OBEN)
    if f >= AB:
        hoch = 6 - (f - AB)
    if hoch <= 0:
        return
    z, c = gestalt("hund", "steht")
    n = max(1, min(6, round(hoch)))
    x = 7
    hopp = 1 if f >= FREUT and f < AB and (f // 5) % 2 else 0
    bild.figur(x, RAND - n - hopp, z[:n], c)
    if n >= 4:
        bild.rechteck(x + 5, RAND - n + 2 - hopp, 2, n - 2, (230, 40, 60))   # der Gurt
    flosse(bild, x + 5, False, RAND - n + 2 - hopp)
    if f >= FREUT and (f // 4) % 2:                     # er hechelt
        bild.setze(x + 11, RAND - n + 3 - hopp, (255, 110, 140))


def extra(bild, f, leer):
    schnee(bild)
    schnee(leer)
    kinder(bild, f)
    if KOMMT <= f < HALT:
        x, links, vorn = flossenort(f)
        if vorn:
            hase(bild, f)
        flosse(bild, x, links)
        bugwelle(bild, x, f, links)
        if not vorn:
            hase(bild, f)
    else:
        if HALT <= f < TAUCHT:                          # die Flosse hält an und gleitet nach links
            flosse(bild, 20 - 8 * weich(f, HALT, TAUCHT), False)
        hase(bild, f)
        hund(bild, f)
    if f >= AB + 8:                                     # Seite an Seite davon
        p = f - AB - 8
        x = 12 + 1.35 * p
        if x < 72:
            flosse(bild, x, False)
            bugwelle(bild, x, f, False)
        ox = HX + 1.35 * p
        if ox < 70:
            for k in (0, 3):
                bild.rechteck(round(ox) + k, RAND - 4, 2, 4, (255, 255, 255))
                bild.setze(round(ox) + k, RAND - 4, (255, 140, 160))
            bugwelle(bild, ox, f, False)


bilder = szene("kammer", [], [eff("ausruf", KOMMT + 10, 14, 48, -1), eff("ausruf", TAUCHT + 2, 14, 41, 1), eff("herz", FREUT + 4, 26, 24, 2)], ende=ENDE, hinten=hinten, extra=extra)

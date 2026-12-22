"""Am Himmel ist kein Feuerwerk, da stellt die Maus Farbeimer auf eine Wippe, der Bär springt aufs andere Ende, und die Farbe klatscht als bunte Blume an den Nachthimmel, rot, blau und gelb. Beim letzten Sprung fliegt die Maus selbst mit und kommt kunterbunt zurück."""
import math

from szene import eff, szene
from _buehne import draussen, huepft, scheibe, weich
from _figurinen import bogen
from _form import mal, strich
from _gestalten import MAUS, baer, maus
from _raffen import gerafft

NAME = "farbwippe"
TITEL = "Die Farbwippe"
MODELL = "Opus 5.6"

NACHT, HOLZ, HOLZ_D, EIMER = (12, 16, 70), (206, 134, 66), (130, 76, 40), (170, 180, 210)
FARBEN = ((255, 60, 90), (70, 170, 255), (255, 215, 50))
BLUMEN = ((41, 4), (50, 5), (59, 4))                    # hier klatscht die Farbe an den Himmel
BX, DREH, ENDE_X = 11, 22, 32                            # Bär, Drehpunkt der Wippe, Platz des Eimers
SPRUNG, TAKT = 30, 50
FLUG, LANDET, ENDE = SPRUNG + 3 * TAKT, 212, 254        # 180: jetzt fliegt die Maus


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=NACHT)
    for b in (bild, leer):
        for x, y in ((21, 1), (28, 3)):
            b.setze(x, y, (130, 140, 205))
    for n, (x, y) in enumerate(BLUMEN):                 # die Farbkleckse bleiben als Blumen am Himmel
        t = SPRUNG + n * TAKT + 12
        if f < t:
            continue
        u = f - t
        c = FARBEN[n]
        scheibe(bild, x, y, 1.6 if u < 3 else 2.2, c)
        for k in range(8):                              # Spritzer rundherum
            dx, dy = round(math.cos(k * math.pi / 4)), round(math.sin(k * math.pi / 4))
            weit = min(4 if k % 2 == 0 else 3, 2 + u // 2)
            for q in range(2, weit + 1):
                bild.setze(x + q * dx, y + q * dy, c)
        if u > 6:                                       # zwei Tropfen laufen herunter
            bild.rechteck(x - 1, y + 2, 1, min(3, (u - 4) // 5), c)
            bild.rechteck(x + 2, y + 2, 1, min(2, (u - 4) // 9), c)


def runde(f):
    """(Nummer des Sprungs, Zeit seit dem Aufprall) – vor dem ersten Sprung (-1, …)."""
    n = (f - SPRUNG) // TAKT
    return min(3, n), f - SPRUNG - min(3, n) * TAKT


def eimer(bild, x, y, n, leer_=False):
    x, y = round(x), round(y)
    bild.rechteck(x - 2, y - 3, 5, 1, FARBEN[n] if not leer_ else (70, 76, 110))
    bild.rechteck(x - 2, y - 2, 5, 2, EIMER)
    bild.rechteck(x - 1, y, 3, 1, EIMER)
    bild.setze(x - 2, y - 2, FARBEN[n])


def extra(bild, f, leer):
    n, u = runde(f)
    unten = 1 if f >= SPRUNG and u < 22 else -1         # 1: der Bär hat sein Ende hinuntergedrückt
    # die Wippe
    yl, yr = (13, 9) if unten > 0 else (10, 13)
    bild.rechteck(DREH - 1, 12, 3, 2, HOLZ_D)
    strich(bild, [(BX - 3, yl), (ENDE_X + 3, yr)], HOLZ)
    # der Bär: holt Schwung, springt, steht unten, steigt wieder ab
    vor = SPRUNG + (n + 1) * TAKT - f                   # Bilder bis zum nächsten Aufprall
    if f < SPRUNG:
        vor = SPRUNG - f
    q = min(1, max(0, 1 - vor / 9)) if n < 3 and vor < 9 else 0
    if unten > 0:                                       # steht auf dem Ende der Wippe
        bx, by = BX, 12
    elif q:                                             # springt hinauf
        bx, by = 6 + (BX - 6) * q, 13 - 1.4 * math.sin(math.pi * q) - q
    else:
        bx, by = 6 + (BX - 6) * max(0, 1 - (u - 22) / 6) if f >= SPRUNG else 6, 13
    froh = 12 < u < 30 and f >= SPRUNG or f >= LANDET
    baer(bild, bx, by, f, froh=froh, schreck=n == 3 and 4 < u < LANDET - FLUG)
    # Eimer und Maus
    if n < 3 or f < SPRUNG:
        m = n + 1 if f >= SPRUNG else 0
        t0 = SPRUNG + n * TAKT if f >= SPRUNG else SPRUNG - TAKT
        v = f - t0                                      # Zeit seit dem letzten Aufprall
        if f >= SPRUNG and v < 13:                      # der Klecks fliegt an den Himmel
            q = v / 12
            zx, zy = BLUMEN[n]
            x, y = ENDE_X + (zx - ENDE_X) * q, 9 + (zy - 9) * q
            scheibe(bild, x, y, 1.6, FARBEN[n])
            for k in range(1, 4):
                bild.setze(x - (zx - ENDE_X) * 0.07 * k, y + 1.3 * k, FARBEN[n])
            eimer(bild, ENDE_X, 9 - round(2 * math.sin(math.pi * q)), n, True)
        mx = 42
        if m < 3:                                       # bringt den nächsten Eimer
            if 20 <= v < 40:
                p = weich(v, 20, 34)
                mx = 42 + (12 * p / 0.5 if p < 0.5 else 12 * (1 - p) / 0.5)
                traegt = p >= 0.5
                if traegt:
                    eimer(bild, mx - 5, 13, m)
                maus(bild, mx, 13 - (f // 3) % 2, f, traegt)
            else:
                if v >= 40:
                    eimer(bild, ENDE_X + 1, 12, m)
                elif v >= 13 and f >= SPRUNG:
                    eimer(bild, ENDE_X, 9 if v < 22 else 12, n, True)
                maus(bild, mx, 13 - (huepft(f, 2, 7) if 12 < v < 20 else 0), f, v >= 40 or v < 12)
        else:                                           # keine Farbe mehr: sie klettert selbst hinauf
            if v < 22:
                eimer(bild, ENDE_X, 9, n, True)
            elif v < 32:                                # schubst den leeren Eimer weg
                x, y = bogen((v - 22) / 10, ENDE_X, 12, ENDE_X + 25, 13, 2)
                eimer(bild, x + 8 * (v - 22) / 10, y, n, True)
            p = weich(v, 26, 38)
            maus(bild, 42 - 9 * p, 13 - 1 * p - ((f // 3) % 2 if 0 < p < 1 else 0), f, p < 1)
    else:                                               # der letzte Sprung: die Maus fliegt durch alle drei Blumen
        dauer = LANDET - FLUG
        p = min(1, (f - FLUG) / dauer)
        orte = ((0, 32, 9), (0.3, 41, 6), (0.52, 50, 7), (0.75, 58, 6), (1, 48, 13))
        for (a, x0, y0), (b, x1, y1) in zip(orte, orte[1:]):
            if a <= p <= b:
                q = (p - a) / (b - a)
                x, y = x0 + (x1 - x0) * q, y0 + (y1 - y0) * q - (1.5 * math.sin(math.pi * q) if a else 0)
        if p >= 1:
            x, y = 48, 13 - huepft(f, 2, 7)
        bunt_ = sum(p > g for g in (0.3, 0.52, 0.75))  # durch so viele Blumen ist sie schon geflogen
        z = list(MAUS)
        farben = {"a": (255, 120, 160), "b": (185, 188, 210), "k": (10, 10, 20), "1": FARBEN[0], "2": FARBEN[1], "3": FARBEN[2]}
        if bunt_ >= 1:
            z[1] = ".1111."
            z[0] = ".11..."
        if bunt_ >= 2:
            z[2] = ".22k2a"
        if bunt_ >= 3:
            z[3] = ".3333."
            z[4] = "a333.."
        mal(bild, x, max(4, y), z, farben)


bilder = gerafft(szene("kammer", [], [eff("frage", 8, 14, 47, 2), eff("ausruf", FLUG, 12, 22, 1), eff("herz", LANDET + 8, 24, 28, 4)], ende=ENDE, hinten=hinten, extra=extra), 218)

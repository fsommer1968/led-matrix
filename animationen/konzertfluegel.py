"""Die Maus gibt ein Neujahrskonzert und hüpft auf den Tasten des großen weißen Flügels hin und her, immer schneller, da fängt der Deckel an zu schlagen, denn ein Flügel kann fliegen. Er hebt mit ihr ab, und sie spielt hoch oben zwischen den bunten Raketen weiter, bis er sie sanft wieder absetzt."""
import math

from szene import szene
from _buehne import weich
from _gestalten import maus
from _manege import note
from _raffen import gerafft
from _stell import bluete

NAME = "konzertfluegel"
TITEL = "Der Flügel kann fliegen"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN = (22, 26, 92), (226, 234, 252), (120, 136, 200)
WEISS, WEISS_D, GOLD = (250, 246, 255), (186, 178, 232), (255, 205, 70)
BUNT = ((255, 90, 110), (255, 220, 80), (110, 230, 255), (255, 130, 220), (130, 240, 140))
SCHLAEGT, AB, OBEN, SINKT, LANDET, ENDE = 58, 84, 104, 206, 226, 262
X0 = 25                                                 # linke Kante des Korpus


def fahrt(f):
    """Wie viele Spalten die Häuser schon vorbeigezogen sind."""
    a, b = AB + 6, LANDET - 2
    p = min(1, max(0, (f - a) / (b - a)))
    return 192 * (p - math.sin(2 * math.pi * p) / (2 * math.pi))


HAEUSER = ((4, (240, 90, 100)), (52, (90, 170, 240)), (72, (250, 190, 80)), (94, (120, 210, 130)), (112, (230, 110, 190)), (134, (240, 90, 100)), (160, (90, 170, 240)), (176, (250, 190, 80)), (196, (240, 90, 100)), (244, (90, 170, 240)))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
    s = round(fahrt(f))
    for ort, c in HAEUSER:                              # kleine Häuser unten im Tal
        x = ort - s
        if -8 < x < 66:
            bild.rechteck(x, 12, 6, 2, c)
            bild.rechteck(x, 11, 6, 1, (255, 255, 255))
            bild.rechteck(x + 1, 10, 4, 1, (255, 255, 255))
            bild.rechteck(x + 2, 12, 2, 1, (255, 235, 130))
    for b in (bild, leer):
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
    if OBEN - 4 <= f:
        for k, (x, y) in enumerate(((7, 4), (57, 5), (9, 5), (56, 4), (6, 4), (58, 5))):
            bluete(bild, f, OBEN - 2 + 17 * k, x, y, BUNT[k % 5], HIMMEL, 4)


def deckel(b, x, y, winkel, federn):
    """Der Deckel, links am Korpus angeschlagen; federn = 0 (Holz) bis 1 (Flügel mit Schwungfedern)."""
    c, s = math.cos(winkel), math.sin(winkel)
    for q in range(36):
        px, py = x + 0.5 * q * c, y - 0.5 * q * s
        b.rechteck(round(px), round(py) - 1, 1, 2, WEISS)
        if q > 5 and federn:                            # Schwungfedern hängen an der Unterkante
            lang = round(federn * (1.4 + (q // 2 % 3) * 0.8))
            b.rechteck(round(px), round(py) + 1, 1, lang, WEISS_D if q // 2 % 3 == 0 else (222, 216, 255))


def extra(bild, f, leer):
    hoch = 2 * weich(f, AB, OBEN) - 2 * weich(f, SINKT, LANDET)
    fliegt = AB <= f < LANDET
    schwebt = 1 if OBEN < f < SINKT and math.sin(f * 0.2) > 0 else 0
    dy = -round(hoch) - schwebt
    # der Deckel ist der Flügel
    auf = 0.34
    federn = weich(f, SCHLAEGT, AB) - weich(f, LANDET, LANDET + 14)
    if federn > 0:
        auf = 0.2 + 0.14 * (1 - federn) + 0.2 * federn * math.sin((f - SCHLAEGT) * 0.62)
    if federn < 0.5:                                    # die Stütze
        bild.rechteck(X0 + 15, 3 + dy, 1, 5, GOLD)
    deckel(bild, X0 + 2, 7 + dy, auf, federn)
    # Korpus, Tasten und Beine
    bild.rechteck(X0, 8 + dy, 22, 1, WEISS)
    bild.rechteck(X0, 9 + dy, 21, 1, GOLD)
    bild.rechteck(X0, 10 + dy, 19, 1, WEISS_D)
    bild.rechteck(X0 - 10, 10 + dy, 10, 1, WEISS_D)
    takt = 9 if f < 30 else 7 if f < SCHLAEGT else 5
    taste = (f // takt) % 4
    for k in range(5):
        c = BUNT[k] if (k == taste or k == taste + 1) and 8 < f < LANDET + 10 else WEISS
        bild.rechteck(X0 - 10 + 2 * k, 9 + dy, 2, 1, c)
        if k:
            bild.setze(X0 - 10 + 2 * k, 9 + dy, (60, 50, 110))
    for x in (X0 - 8, X0 + 3, X0 + 16):                 # im Flug zieht er die Beine ein
        bild.rechteck(x, 11 + dy, 1, 3 if dy == 0 else 1, GOLD)
    if fliegt and f < OBEN:                             # Schnee stiebt beim Abheben
        for k in range(6):
            u = (f + 2 * k) % 8
            bild.setze(X0 + 4 + 3 * k + (u if k > 2 else -u), 13 - u // 3, (255, 255, 255))
    # die Maus hüpft auf den Tasten
    spielt = 8 < f < LANDET + 10
    mx = X0 - 8 + 2 * (0, 1, 2, 1)[taste] if spielt else X0 - 6
    my = 8 + dy - (round((0.9 if fliegt else 1.6) * math.sin(math.pi * ((f % takt) + 0.5) / takt)) if spielt else 0)
    maus(bild, mx, my, f, links=(f // (4 * takt)) % 2 == 1 and spielt, zu_=OBEN < f < SINKT and (f // 14) % 3 == 0)
    if spielt and not OBEN - 6 < f < SINKT + 12:        # Noten steigen nach links auf
        for k in range(2):
            u = (f + 13 * k) % 26
            if f > 8 + u:
                note(bild, 11 - u // 4, 7 - u // 5, BUNT[(f + 13 * k) // 26 % 5])


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

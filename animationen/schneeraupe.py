"""Das Kind will einen Schneemann bauen, doch die Kugeln sind zum Heben zu schwer, da rollt es alle nebeneinander und steckt der ersten eine Nase an. Die Reihe krabbelt als Schneeraupe los, und das Kind reitet auf ihr davon."""
import math

from szene import eff, szene
from _buehne import huepft, scheibe, weich
from _figurinen import KIND, KINDF, bogen, kind
from _form import mal

NAME = "schneeraupe"
TITEL = "Die Schneeraupe"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN = (72, 132, 224), (206, 220, 252), (140, 162, 222)
WEISS_, GRAU, SCHWARZ, MOEHRE = (255, 255, 255), (186, 204, 244), (28, 22, 52), (255, 130, 30)
PLATZ = (47, 40, 33, 26)                                # der Kopf liegt rechts
GROSS = (3.4, 3, 3, 3)
ROLLT = ((4, 24), (66, 82), (92, 106), (114, 126))       # wann jede Kugel angerollt kommt
HEBT, NASE, WACH, AUFSTEIGT, FAEHRT, ENDE = 28, 134, 150, 164, 182, 250


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
        scheibe(b, 4, 2, 2.6, (255, 230, 100))
        for x, h in ((57, 5), (61, 7)):                 # zwei verschneite Tannen am Rand
            for k in range(h):
                b.rechteck(x - k // 2, 14 - h + k, 2 * (k // 2) + 1, 1, (30, 130, 80) if k % 3 else WEISS_)


def kugel(bild, x, y, r, dreh=0):
    scheibe(bild, x, y, r, WEISS_)
    if r > 2:
        for k in (-1, 0, 1):
            bild.setze(x + k, y + round(r), GRAU)
        bild.setze(x + (r - 1.2) * math.cos(dreh), y + (r - 1.2) * math.sin(dreh), GRAU)


def raupe_x(f):
    if f < FAEHRT:
        return 0
    u = f - FAEHRT
    return 0.36 * u + 0.0052 * u * u


def welle(n, f):
    """Hebung der n-ten Kugel, wenn die Raupe wach ist."""
    if f < WACH:
        return 0
    stark = weich(f, WACH, WACH + 12) * (1.0 if f < FAEHRT else 1.5)
    return max(0, stark * math.sin(f * 0.34 + n * 1.5))


def extra(bild, f, leer):
    weg = raupe_x(f)
    # die Kugeln von hinten nach vorn
    for n in (3, 2, 1, 0):
        t0, t1 = ROLLT[n]
        if f < t0:
            continue
        p = min(1, (f - t0) / (t1 - t0))
        r = 1.6 + (GROSS[n] - 1.6) * p
        x = -4 + (PLATZ[n] + 4) * p
        y = 13.3 - r
        if p >= 1:
            y -= welle(n, f)
            x += weg
        kugel(bild, x, y, r, x / 2.2 if p < 1 else 1.2 + n)
    # am Anfang will es die zweite Kugel auf die erste heben
    kx, ky, links, geht = None, 13, False, False
    if f < ROLLT[0][1]:
        t0, t1 = ROLLT[0]
        kx, geht = -4 + (PLATZ[0] + 4) * min(1, max(0, (f - t0) / (t1 - t0))) - 7, True
    elif f < ROLLT[1][0] - 13:                          # versucht zu heben: sie rührt sich kaum
        kx = PLATZ[0] - 7 + (f // 3) % 2 * (1 if HEBT <= f < HEBT + 16 else 0)
        if f >= HEBT + 16:
            kx = PLATZ[0] - 7 - 3 * weich(f, HEBT + 16, HEBT + 22)
    elif f < NASE - 4:
        for n in (1, 2, 3):
            t0, t1 = ROLLT[n]
            los = ROLLT[n - 1][1] if n > 1 else t0 - 13
            if los <= f < t0:                           # rennt zurück und holt die nächste
                a = PLATZ[n - 1] - 6 - (4 if n == 1 else 0)
                kx, geht, links = a + (-10 - a) * (f - los) / (t0 - los), True, True
            elif f >= t0:
                p = min(1, (f - t0) / (t1 - t0))
                kx, geht, links = -4 + (PLATZ[n] + 4) * p - 6, p < 1, False
    elif f < NASE + 10:                                 # im Bogen nach vorn zum Kopf
        p = min(1, (f - NASE + 4) / 13)
        kx, ky = bogen(p, PLATZ[3] - 6, 13, PLATZ[0] + 9, 13, 5)
    elif f < AUFSTEIGT:
        kx, links = PLATZ[0] + 9, True
        ky -= huepft(f, 1, 6) if f >= WACH else 0
    elif f < AUFSTEIGT + 12:                            # springt auf den Rücken
        p = (f - AUFSTEIGT) / 12
        kx, ky = bogen(p, PLATZ[0] + 9, 13, PLATZ[2], 8, 2)
    if kx is not None:
        kind(bild, kx, ky, f, links, geht)
    if f >= NASE + 10:                                  # der Kopf
        x = PLATZ[0] + weg
        y = round(13.3 - GROSS[0] - welle(0, f))
        zu = f < WACH or f % 46 < 3
        for e in (0, 2):
            bild.setze(x + e, y - 1, SCHWARZ if not zu else GRAU)
            if not zu:
                bild.setze(x + e, y - 2, SCHWARZ)
        bild.rechteck(round(x) + 3, y, 3, 1, MOEHRE)
        if not zu:
            bild.rechteck(round(x) + 1, y + 2, 2, 1, (220, 60, 80))
        for e in (-1, 2):                               # Zweige als Fühler
            bild.rechteck(round(x) + e, y - 5 - (f // 8 + e) % 2 * (0 if zu else 1) + 1, 1, 2, (150, 90, 50))
    if f >= AUFSTEIGT + 12:                             # das Kind reitet
        x, y = PLATZ[2] + weg, round(8.6 - welle(2, f))
        zz = KIND[:-1]
        if (f // 10) % 2:
            zz = zz[:3] + [zz[3].replace("k", "h")] + zz[4:]
        mal(bild, x, y - 1, zz, KINDF)
        if f >= FAEHRT and (f // 6) % 2:
            bild.setze(x + 3, y - 4, KINDF["h"])
            bild.setze(x + 4, y - 5, KINDF["h"])


bilder = szene("kammer", [], [eff("ausruf", HEBT + 2, 12, 40, 1), eff("frage", HEBT + 17, 12, 36, 1), eff("ausruf", WACH + 2, 12, 54, 1), eff("herz", AUFSTEIGT + 12, 20, 26, 1)], ende=ENDE, hinten=hinten, extra=extra)

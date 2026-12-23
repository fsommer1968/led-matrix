"""Die Maus mit der schwarzen Augenmaske schleicht zum großen Tresor, legt das Ohr daran und dreht vorsichtig am Rad, einmal rechts herum, einmal links herum, es macht klick, und die schwere Tür schwingt auf. Doch drinnen liegt kein Schatz, sondern dort sitzen alle ihre Freunde mit bunten Hütchen um eine große Torte, und es regnet Konfetti."""
import math

from szene import szene
from _beiwerk import BAER, BAERF, ausruf
from _buehne import huepft, weich
from _figurinen import HASE, HASEF
from _form import mal
from _gestalten import maus
from _kabinett import wenig_farben
from _manege import herzen
from _raffen import gerafft
from _requisiten import KATER, KATERF
from _stell import zimmer
from _truhe import LAMPEN

NAME = "tresormaus"
TITEL = "Die Überraschung im Tresor"
MODELL = "Opus 5.6"

WAND = (52, 40, 120)
STAHL, STAHL_H, STAHL_D, RAD = (110, 134, 186), (170, 192, 236), (70, 88, 140), (255, 205, 70)
INNEN = (40, 170, 190)
T0, T1 = 24, 61                                         # Tresor von Spalte bis Spalte
SCHLEICHT, HORCHT, RECHTS, LINKS, NOCHMAL, KLICK, AUF, OFFEN, FREUT, ENDE = 6, 38, 48, 70, 94, 108, 116, 140, 160, 254
MASKE = (20, 16, 40)


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (150, 110, 190), (96, 70, 140))
    for b in (bild, leer):
        b.rechteck(T0, 0, T1 - T0 + 1, 14, STAHL_D)
        b.rechteck(T0 + 1, 1, T1 - T0 - 1, 12, STAHL)
    if f < AUF:
        tuer(bild, f, 0)
    tuer(leer, 0, 0)


def tuer(b, f, p):
    """Tresortür, Angel rechts; p = wie weit offen (0 zu, 1 ganz auf)."""
    links = T0 + 2 + round((T1 - T0 - 6) * p)
    breit = T1 - 1 - links
    b.rechteck(links, 1, breit, 12, STAHL_H if p > 0 else STAHL)
    b.rechteck(links, 1, breit, 1, STAHL_H)
    b.rechteck(links, 12, breit, 1, STAHL_D)
    b.rechteck(links, 1, 1, 12, STAHL_H)
    if breit > 12:
        mx = links + breit // 2 - round(6 * (1 - p))
        q = max(0.25, 1 - p)
        w = 0.05 * (min(f, LINKS - 2) - RECHTS if f >= RECHTS else 0)
        if f >= LINKS:
            w -= 0.09 * (min(f, NOCHMAL - 2) - LINKS)
        if f >= NOCHMAL:
            w += 0.06 * (min(f, KLICK) - NOCHMAL)
        for y in range(2, 12):                          # das Zahlenrad
            for x in range(mx - 5, mx + 6):
                d = math.hypot((x - mx) / q, y - 6.5)
                if d <= 4.6:
                    b.setze(x, y, RAD if d > 3.4 else (60, 70, 120))
        for k in range(3):
            a = w * 2 * math.pi / 2 + k * 2 * math.pi / 3
            for r in (1, 2, 3):
                b.setze(mx + r * q * math.cos(a), 6.5 + r * math.sin(a), (255, 240, 190))
        b.setze(mx, 6.5, (255, 90, 90))
        gruen = f >= KLICK
        for y in (4, 6, 8) if p == 0 else ():           # die Lämpchen
            an = gruen or y == 4 and f >= LINKS or y == 6 and f >= NOCHMAL
            b.rechteck(mx + 10, y, 2, 1, (90, 255, 120) if an else (240, 60, 70))


def hut(b, x, y, c, d):
    for k, h in enumerate((2, 1, 0)):
        b.rechteck(x - h, y - k, 2 * h + 1, 1, c if k % 2 == 0 else d)


def freunde(b, f):
    """Bär, Kater und Hase hinter der Torte."""
    hops = f >= OFFEN - 6
    for n, (x, z, fb, c, d, haut) in enumerate(((42, BAER[:6], BAERF, (255, 80, 130), (255, 230, 90), "b"), (32, KATER, KATERF, (80, 200, 255), (255, 255, 255), "o"), (52, HASE[:5], HASEF, (130, 230, 110), (255, 120, 200), "w"))):
        h = huepft(f + 5 * n, 1, 7) if hops else 0
        z = list(z)
        if hops and (f // 9 + n) % 3 == 0:
            z = [r.replace("k", haut) if k in (2, 3) else r for k, r in enumerate(z)]
        y = 10 - h
        mal(b, x + (0.5 if n == 1 else 0), y, z, fb)
        hut(b, x - (1 if n != 1 else 0) + (1 if n == 0 else 0), y - len(z) + (1 if n < 2 else 2), c, d) if y - len(z) >= 0 else None
    # die Torte
    b.rechteck(33, 11, 17, 2, (255, 255, 255))
    for k in range(17):
        b.setze(33 + k, 12, (255, 120, 170) if k % 4 < 2 else (255, 215, 225))
    for k in range(4):
        b.setze(35 + 4 * k, 10, (255, 240, 120) if (f // 4 + k) % 3 else (255, 150, 50))


def extra(bild, f, leer):
    if f >= AUF:
        p = weich(f, AUF, OFFEN)
        bild.rechteck(T0 + 2, 1, T1 - T0 - 3, 12, INNEN)
        freunde(bild, f)
        tuer(bild, f, p)
        if p > 0.1:                                     # Licht fällt auf die Maus
            for y in range(4, 14):
                n = round((8 + (y - 4) * 0.6) * p)
                bild.rechteck(T0 - n, y, n, 1, (78, 66, 156))
    if KLICK <= f < AUF + 6:
        ausruf(bild, 18, 0)
    # die Maus
    if f < HORCHT:
        p = (f - SCHLEICHT) / (HORCHT - 6 - SCHLEICHT)
        x = -6 + 25 * min(1, max(0, p))
        y = 13 - (1 if (f // 7) % 2 and p < 1 else 0)
    elif f < AUF:
        x, y = 20, 13
    else:
        x = 20 - 6 * weich(f, AUF + 2, AUF + 14)
        y = 13 - (huepft(f, 3, 9) if f >= FREUT else 0)
    maus(bild, x, y, f, zu_=HORCHT <= f < KLICK and (f // 20) % 2 == 0)
    if f < FREUT - 6:                                   # die schwarze Augenmaske
        m = round(x) - 3
        bild.rechteck(m + 1, y - 2, 4, 1, MASKE)
        bild.setze(m + 3, y - 2, (255, 255, 255))
        bild.setze(m, y - 2 + (f // 6) % 2, MASKE)
    elif f < FREUT + 8:                                 # sie fliegt vor Freude davon
        u = f - FREUT + 6
        bild.rechteck(round(x) - 4 - u // 2, round(10 - u * 0.7 + 0.06 * u * u), 4, 1, MASKE)
    if RECHTS <= f < KLICK and f % 6 < 3:               # tick, tick
        bild.setze(22, 5, (255, 240, 150))
        bild.setze(21, 3, (255, 240, 150))
    if f >= OFFEN - 4:                                  # Konfetti
        for k in range(12):
            y0 = ((f - OFFEN + 4) * 0.32 + 5 * k) % 17 - 1
            if (f - OFFEN + 4) * 0.32 + 5 * k > 0 and y0 < 13:
                bx = (k * 23 + round(math.sin(f / 7 + k))) % 60 + 1
                if (f - OFFEN + 4) * 0.32 >= y0 - 0.5 or f > OFFEN + 44:
                    bild.setze(bx, y0, LAMPEN[k % 5])
        herzen(bild, f, FREUT + 4, ((19, 6), (6, 6))) if f >= FREUT + 4 else None


bilder = wenig_farben(gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200), 24)

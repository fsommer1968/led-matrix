"""Die Maus dreht dreimal am großen Glücksrad, und jedes Mal bleibt es auf dem schwarzen Feld stehen. Um Mitternacht hat das Rad ein Einsehen und dreht sich so schnell, dass alle Farben davonsprühen, und übrig bleibt lauter Gold."""
import math

from szene import eff, szene
from _buehne import draussen, huepft, weich
from _figurinen import bogen, stern
from _gestalten import maus

NAME = "gluecksrad"
TITEL = "Das Glücksrad"
MODELL = "Opus 5.6"

HIMMEL = (18, 26, 98)
FARBEN = ((8, 6, 20), (255, 200, 50), (235, 55, 75), (70, 150, 255), (60, 200, 90), (255, 130, 40), (200, 90, 240), (90, 225, 225))
GOLD, GOLD_H, RAND = (255, 200, 40), (255, 238, 140), (250, 250, 255)
RX, RY, R = 40, 7, 6.4
N = len(FARBEN)
DREH = (20, 66, 112)                                    # so oft dreht die Maus
DAUER, MITTERNACHT, GOLDEN, STEHT, ENDE = 32, 158, 186, 206, 242


def winkel(f):
    """Drehung des Rads; bei 0 steht das schwarze Feld am Zeiger links."""
    w = 0
    for n, t in enumerate(DREH):
        if f >= t:
            p = min(1, (f - t) / DAUER)
            w += 2 * math.pi * (2 + n) * (1 - (1 - p) ** 2.4)
    if f >= MITTERNACHT:
        u = min(f, STEHT) - MITTERNACHT
        w += 0.02 * u * u if u < 24 else 11.52 + 0.96 * (u - 24) - 0.96 * (u - 24) ** 2 / 50
    return w


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for b in (bild, leer):
        for x, y in ((5, 2), (18, 4), (57, 2), (61, 7)):
            b.setze(x, y, (180, 190, 240))
        b.rechteck(RX - 1, 8, 3, 6, (150, 90, 50))      # der Ständer
        b.rechteck(RX - 5, 13, 11, 1, (190, 120, 65))


def rad(bild, f):
    w = winkel(f)
    gold = f >= GOLDEN
    for y in range(RY - 7, RY + 8):
        for x in range(RX - 7, RX + 8):
            d = math.hypot(x - RX, y - RY)
            if d > R + 0.6:
                continue
            if d > R - 0.5:
                bild.setze(x, y, RAND)
                continue
            a = (math.atan2(y - RY, x - RX) - math.pi - w + math.pi / N) % (2 * math.pi)
            k = int(a / (2 * math.pi / N)) % N
            bild.setze(x, y, FARBEN[k] if not gold else (GOLD if k % 2 else GOLD_H))
    bild.rechteck(RX - 2, RY - 1, 5, 3, RAND)           # die Nabe mit Gesicht
    zu = f >= GOLDEN and (f // 12) % 2 or f % 50 < 3
    for s in (-1, 1):
        if not zu:
            bild.setze(RX + s, RY - 1 + (0 if f >= MITTERNACHT else 0), (20, 14, 50))
    if f >= MITTERNACHT:
        bild.rechteck(RX - 1, RY + 1, 3, 1, (230, 60, 90))
    # der Zeiger links
    klack = 1 if any(t < f < t + DAUER - 5 for t in DREH) and (f // 2) % 2 or MITTERNACHT + 4 < f < STEHT - 5 and f % 2 else 0
    for k in range(3):
        bild.rechteck(RX - 11 + k, RY - 2 + k + klack, 1, 5 - 2 * k, (255, 80, 100))


def extra(bild, f, leer):
    rad(bild, f)
    x, y = 23, 13
    if f < 12:
        x = -4 + 27 * weich(f, 0, 12)
        y -= (f // 3) % 2
    dreht = next((t for t in DREH if t - 6 <= f < t + 4), None)
    if dreht is not None:                               # springt hoch und gibt dem Rad einen Schubs
        p = (f - dreht + 6) / 10
        x, y = bogen(p, 23, 13, 27, 12, 4)
    for t in DREH:
        if t + 4 <= f < t + DAUER:                      # fiebert mit
            y = 13 - huepft(f, 2, 6)
            x = 23
        elif t + DAUER <= f < t + DAUER + 14:           # lässt den Kopf hängen
            x = 23 - 2 * weich(f, t + DAUER, t + DAUER + 6)
    if DREH[2] + DAUER <= f < MITTERNACHT + 10:
        x = 23 - 9 * weich(f, DREH[2] + DAUER + 4, MITTERNACHT)
    elif f >= MITTERNACHT + 10:
        x = 14 + 6 * weich(f, GOLDEN, GOLDEN + 10)
        y = 13 - (huepft(f, 3) if f >= GOLDEN else (f // 4) % 2)
    traurig = any(t + DAUER <= f < t + DAUER + 14 for t in DREH) or DREH[2] + DAUER <= f < MITTERNACHT + 8
    maus(bild, x, y, f, DREH[2] + DAUER + 4 < f < MITTERNACHT + 8, zu_=traurig)
    if traurig and f < MITTERNACHT:                     # eine Träne
        u = f % 14
        bild.setze(x + 3, 11 + u // 5, (150, 220, 255))
    # die Farben sprühen davon
    if MITTERNACHT + 12 <= f < STEHT + 10:
        for k in range(22):
            u = (f - MITTERNACHT - 12 + k * 7) % 22
            if f - MITTERNACHT - 12 < u or f - u > GOLDEN + 2:
                continue
            a = 2.4 * k + (f - u) * 0.9
            q = 7.5 + 1.25 * u
            px, py = RX + q * math.cos(a), RY + 0.6 * q * math.sin(a) + 0.012 * u * u
            if 0 <= py < 13.5:
                bild.rechteck(round(px), round(py), 2 if u < 9 else 1, 1, FARBEN[1 + k % (N - 1)])
    if f >= STEHT - 8:                                  # Goldsterne regnen
        for k in range(5):
            u = (f - STEHT + 8 + k * 9) % 44
            if f - STEHT + 8 >= u:
                sx = (6, 13, 30, 52, 60)[k]
                sy = -1 + u * 0.36
                if sy < 13:
                    stern(bild, sx, sy, (255, 225, 90), gross=False)


bilder = szene("kammer", [], [eff("herz", STEHT + 4, 26, 25, 4)], ende=ENDE, hinten=hinten, extra=extra)

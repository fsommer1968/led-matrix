"""Der Kater starrt in den leeren Himmel und wartet auf das Feuerwerk, dabei wedelt er ungeduldig mit dem Schwanz und tunkt ihn hinter sich in die Farbtöpfe. Bei jedem Schlag klatscht eine bunte Blume an den Himmel hinter ihm, Maus und Hase jubeln, und als er sich endlich umdreht, bekommt er ganz große Augen."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import draussen, weich
from _form import mal
from _gestalten import huepft, maus
from _raffen import gerafft
from _spielkiste import haeschen
from _requisiten import KATER, KATERF
from _truhe import LEIB, _gesicht
from _stell import zu

NAME = "pinselschwanz"
TITEL = "Der Kater malt das Feuerwerk"
MODELL = "Opus 5.6"

KX = 40                                                 # Mitte des Katers
FARBEN = ((255, 60, 90), (255, 215, 40), (60, 180, 255))
TOEPFE = (15, 21, 27)                                   # Mitte der Farbtöpfe
# (Bild des Eintunkens, Topf, Mitte der Blume)
SCHLAEGE = ((38, 2, 30, 3), (76, 0, 6, 4), (114, 1, 17, 4))
DREHT, STAUNT, ENDE = 154, 166, 254
PELZ = KATERF["o"]


def hinten(bild, f, leer):
    draussen(bild, leer)


def bluete(b, x, y, farbe, u):
    """Gemalte Blume: ein Klecks platzt auf, acht kurze Strahlen bleiben stehen."""
    r = min(3, 1 + u // 3)
    for k in range(8):
        dx, dy = ((1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1))[k]
        for q in range(1, r + 1):
            if (dx and dy) and q > 2:
                continue
            b.setze(x + q * dx, y + q * dy, farbe)
    b.rechteck(x, y, 1, 1, (255, 255, 240))


def schwanz(b, punkte, spitze):
    """Langer Schwanz als weiche Kurve; die Spitze trägt Farbe."""
    (x0, y0), (x1, y1), (x2, y2) = punkte
    n = 26
    for k in range(n + 1):
        p = k / n
        x = (1 - p) ** 2 * x0 + 2 * p * (1 - p) * x1 + p * p * x2
        y = (1 - p) ** 2 * y0 + 2 * p * (1 - p) * y1 + p * p * y2
        b.setze(x, y, PELZ)
        b.setze(x, y + 1, PELZ)
    if spitze:
        b.rechteck(round(x2) - 1, round(y2), 2, 2, spitze)


def extra(bild, f, leer):
    # die gemalten Blumen bleiben am Himmel
    for t, topf, x, y in SCHLAEGE:
        u = f - t - 12
        if u >= 0:
            bluete(bild, x, y, FARBEN[topf], u)
        elif u >= -4:                                   # der Klecks fliegt
            p = (u + 4) / 4
            bild.rechteck(round(22 + (x - 22) * p), round(5 + (y - 5) * p), 2, 2, FARBEN[topf])
    # drei Farbtöpfe
    for x, c in zip(TOEPFE, FARBEN):
        bild.rechteck(x - 2, 12, 5, 2, (150, 160, 200))
        bild.rechteck(x - 2, 11, 5, 1, c)
        bild.setze(x + 1, 12, c)                        # ein Tropfen läuft herunter
    links = f >= DREHT
    # der Schwanz wedelt, tunkt ein und schlägt
    ruhe = (24, 6 + math.sin(f * 0.2))
    farbe = None
    ziel = ruhe
    for t, topf, x, y in SCHLAEGE:
        px = TOEPFE[topf]
        if t - 8 <= f < t:
            q = weich(f, t - 8, t - 1)
            ziel = ruhe[0] + (px - ruhe[0]) * q, ruhe[1] + (10 - ruhe[1]) * q
        elif t <= f < t + 4:
            ziel, farbe = (px, 10), FARBEN[topf]
        elif t + 4 <= f < t + 9:                        # der Schlag nach oben
            q = weich(f, t + 4, t + 9)
            ziel, farbe = (px + (22 - px) * q, 10 - 6 * q), FARBEN[topf]
        elif t + 9 <= f < t + 16:
            q = weich(f, t + 9, t + 16)
            ziel = 22 + (ruhe[0] - 22) * q, 4 + (ruhe[1] - 4) * q
    if not links:
        schwanz(bild, ((KX - 7, 10), (KX - 11, 13 if ziel[1] > 8 else 11), ziel), farbe)
    else:                                               # jetzt steht er steil nach oben
        schwanz(bild, ((KX + 7, 10), (KX + 9, 9), (KX + 9 + math.sin(f * 0.25), 4)), None)
    # der Kater
    mal(bild, KX + 4 if links else KX - 3, 13, LEIB, KATERF)
    z = _gesicht(list(KATER), "weit" if f >= STAUNT else "links" if links else "zu" if zu(f, 52, 14) else "auf", "zu")
    mal(bild, KX - 0.5 if links else KX + 1.5, 10, z, KATERF)
    # Maus und Hase jubeln hinter seinem Rücken
    erste = SCHLAEGE[0][0] + 14
    jubelt = f >= erste
    maus(bild, 54, 13 - (huepft(f, 2, 8) if jubelt else 0), f, links=True, zu_=jubelt and (f // 9) % 3 == 0)
    haeschen(bild, 61, 13 - (huepft(f + 4, 2, 8) if jubelt else 0), f, froh=jubelt, versatz=9)
    if DREHT + 4 <= f < DREHT + 20:
        ausruf(bild, KX, 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)

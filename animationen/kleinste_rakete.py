"""Drei Raketen stehen im Schnee, eine riesige, eine mittlere und eine winzige, und Bär und Maus warten gespannt. Die riesige steigt auf und macht nur ein winziges Pünktchen, die mittlere macht ein kleines Blümchen. Da rührt sich die winzige, der Bär schaut schon gar nicht mehr hin, und sie füllt den ganzen Himmel, und ihm bleibt der Mund offen stehen."""
import math

from szene import szene
from _form import mal
from _gestalten import huepft, maus
from _krimskrams import puffchen
from _kramkiste import winternacht
from _raffen import gerafft
from _wunderkammer import schaubaer

NAME = "kleinste_rakete"
TITEL = "Die kleinste Rakete"
MODELL = "Opus 5.6"

HIMMEL = (14, 22, 84)
GROSS = ["..r..", ".rrr.", ".www.", ".rrr.", ".www.", ".rrr.", ".www.", "yrrry", "y.o.y"]
MITTEL = [".b.", "bbb", "www", "bbb", "ybY"]
KLEIN = ["g", "g", "o"]
FARBEN = {"r": (240, 50, 74), "w": (255, 255, 255), "y": (255, 206, 60), "Y": (255, 206, 60), "o": (255, 160, 50), "b": (90, 180, 255), "g": (130, 240, 130)}
ORTE = (32, 44, 54)                                     # wo sie im Schnee stehen
START = (26, 82, 146)
STEIGT = 16
KNALL = (START[0] + STEIGT, START[1] + STEIGT, START[2] + 24)
ENDE = 262
BUNT = ((255, 90, 120), (255, 214, 60), (110, 220, 255), (130, 240, 130), (255, 130, 220), (255, 150, 60))
#        nach der Riesenblume platzen noch viele kleine: Verzögerung, x, y
KINDER = ((44, 28, 4), (52, 55, 4), (60, 41, 4), (70, 30, 5), (78, 57, 5), (86, 44, 4))


def blume(b, u, x, y, r, c1, c2, dauer=40, zacken=8):
    """Feuerwerksblume mit durchgezogenen Strahlen, wächst schnell und verglüht von innen."""
    if not 0 <= u < dauer:
        return
    aussen = min(r, 1 + u * r / 9)
    innen = 0 if u < dauer * 0.6 else r * (u - dauer * 0.6) / (dauer * 0.4)
    for k in range(zacken):
        w = 2 * math.pi * k / zacken
        for q in range(int(aussen) + 1):
            if q >= innen:
                b.setze(x + q * math.cos(w), y + q * math.sin(w), c1 if q < 2 else c2)


def himmelsblume(b, u):
    """Sie füllt den ganzen Himmel: 16 lange Strahlen laufen in bunten Stufen von der Mitte bis an den Rand."""
    if not 0 <= u < 56:
        return
    for k in range(16):
        w = 2 * math.pi * k / 16
        for q in range(1, 27):
            if (u - 34) * 1.3 <= q <= u * 1.5:
                x, y = 46 + q * math.cos(w), 5 + q * 0.45 * math.sin(w)
                if x > 22 and y < 12:
                    b.setze(x, y, BUNT[(q // 4 - u // 7) % 6])
    if u < 34:
        b.rechteck(44, 4, 5, 3, (255, 250, 214))
        b.rechteck(45, 3, 3, 5, (255, 250, 214))


def extra(bild, f, leer):
    winternacht(bild, leer, ((3, 2), (20, 1)))
    u3 = f - KNALL[2]
    himmelsblume(bild, u3)
    for k, (d, x, y) in enumerate(KINDER):
        blume(bild, u3 - d, x, y, 4, (255, 250, 214), BUNT[k % 6], 28)
    bild.rechteck(0, 14, 64, 1, (238, 242, 255))
    # die drei Raketen
    for k, (muster, x, t) in enumerate(zip((GROSS, MITTEL, KLEIN), ORTE, START)):
        steigt = STEIGT if k < 2 else 24
        ziel = (3, 4, 5)[k]
        mitte = x + 0.5
        u = f - t
        if u < 0:
            wackelt = ((f // 2) % 2) * 2 - 1 if -10 <= u else 0
            mal(bild, mitte + (wackelt if k < 2 or u > -8 else 0), 13, muster, FARBEN)
        elif u < steigt:
            p = u / steigt
            y = 13 - (13 - ziel + len(muster)) * p ** 1.6 if k == 0 else 13 - (13 - ziel) * p ** 1.4
            xx = x + (46 - x) * p if k == 2 else x
            mal(bild, xx + 0.5, round(y), muster, FARBEN)
            for q in range(3):                          # Funkenschweif
                if (f + q) % 2 and y + 1 + q < 14:
                    bild.setze(xx, y + 1 + q, (255, 190, 70) if q < 2 else (220, 100, 40))
        puffchen(bild, x, 13, u, (226, 232, 255), 4, 10)
    u1 = f - KNALL[0]                                   # nur ein winziges Pünktchen
    if 4 <= u1 < 22:
        bild.setze(ORTE[0], 3, (255, 230, 150) if u1 < 16 else (150, 130, 120))
        if 8 <= u1 < 12:
            for s in (-1, 1):
                bild.setze(ORTE[0] + s, 3, (255, 160, 80))
    blume(bild, f - KNALL[1], ORTE[1], 4, 2, (110, 200, 255), (110, 200, 255), 26)
    # Bär und Maus
    froh = u3 >= 24
    gespannt = [START[k] - 12 <= f < KNALL[k] for k in range(3)]
    if froh:
        blick, staunt = 0, u3 < 60
    else:
        blick = 2 if any(gespannt[:2]) and any(START[k] <= f for k in range(2)) and f < KNALL[1] else 1
        staunt = 0 <= u3
        if KNALL[1] + 20 <= f < KNALL[2]:               # er schaut schon gar nicht mehr hin
            blick = -1
    schaubaer(bild, 5, 13 - (huepft(f, 2, 9) if u3 >= 60 else 0), f, blick=blick if not staunt else 2 if u3 < 10 else 0, staunt=staunt, froh=u3 >= 60, zu_=KNALL[1] + 26 <= f < START[2] and f % 30 < 14)
    maus(bild, 14, 13 - (huepft(f + 4, 2, 9) if u3 >= 10 else 1 if any(gespannt) and (f // 3) % 2 else 0), f, schal=(255, 214, 60))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)

"""Dicker grauer Nebel liegt über allem, und die Maus hat sich verlaufen und sieht gar nichts mehr. Da leuchtet ein kleiner roter Punkt, und sie läuft ihm nach, immer weiter. Der Nebel zieht davon, und der Punkt ist die Nase vom Rentier, und es hat sie bis vor ihr Häuschen gebracht."""
from szene import szene
from _beiwerk import frage
from _gestalten import huepft, maus
from _krabbelkiste import dach, hauswand
from _kramkiste import winternacht
from _krimskrams import wegpunkt
from _raffen import gerafft
from _schatulle import sparblende
from _setzkasten import herzchen
from _stell import mischen
from _tiere import rentier

NAME = "roter_punkt_im_nebel"
TITEL = "Der rote Punkt im Nebel"
MODELL = "Opus 5.6"

NEBEL, NEBEL_H = (92, 100, 134), (112, 121, 156)
ROT = (255, 34, 46)
PUNKT, LOS, DA, KLAR, HELL, FROH, ENDE = 54, 82, 142, 152, 190, 200, 268
SCHLEIER = ((2, 9, 26), (5, 34, 30), (8, 2, 22), (10, 44, 26), (12, 20, 30))   # Zeile, Anfang, Länge


def nase(b, x, y, f, schein):
    """Die Nase: ein runder roter Punkt, im Nebel mit einem Schein ringsum."""
    x, y = round(x), round(y)
    if schein > 0:
        for dy, (a, w) in enumerate(((-1, 3), (-2, 5), (-3, 7), (-3, 7), (-3, 7), (-2, 5), (-1, 3))):
            for px in range(x + a, x + a + w):
                c = b.hole(px, y - 3 + dy)
                if c:
                    b.setze(px, y - 3 + dy, mischen(c, (255, 70, 80), 0.34 * schein))
    if schein > 0.3:
        b.rechteck(x - 1, y - 1, 3, 3, ROT)
        b.setze(x - 1, y - 1, (255, 170, 170))
    else:                                               # ohne Nebel ist sie eine kleine runde Nase
        b.rechteck(x - 1, y - 1, 2, 2, ROT)
        b.setze(x - 1, y - 1, (255, 170, 170))


def extra(bild, f, leer):
    winternacht(bild, leer, ((6, 2), (15, 5), (21, 1), (33, 3)))
    # das Häuschen
    hauswand(bild, 56, 13, 13, 6, an=True, offen=f >= FROH, fenster=(2, 3))
    dach(bild, 56, 7, 15, 4, schornstein=4)
    # das Rentier geht voraus
    rx = wegpunkt(f, ((LOS, 24), (DA, 39)))
    geht = LOS < f < DA
    rentier(bild, rx, 13, f, links=False, geht=geht, zu_=f > FROH and (f // 12) % 3 == 0)
    # der Nebel
    p = 1 - wegpunkt(f, ((KLAR, 0), (HELL, 1)))
    p = round(p * 5) / 5
    if p > 0:
        zeilen = {y: (a, w) for y, a, w in SCHLEIER}
        for y in range(16):
            for x in range(64):
                c = NEBEL
                if y in zeilen:
                    a, w = zeilen[y]
                    if (x - a - f // (6 + y % 3)) % 64 < w:
                        c = NEBEL_H
                bild.px[y][x] = mischen(bild.px[y][x], c, p)
    # die Maus
    mx = wegpunkt(f, ((LOS + 8, 9), (DA + 6, 25)))
    laeuft = LOS + 8 < f < DA + 6
    hop = (f // 3) % 2 if laeuft else huepft(f, 2, 10) if f >= FROH else 0
    maus(bild, mx, 13 - hop, f, links=f < PUNKT and (f // 16) % 2 == 1, schal=(255, 214, 60))
    if 12 <= f < PUNKT - 4:
        frage(bild, 9, 1)
    if f >= PUNKT:
        if f < PUNKT + 14:                              # erst nur ein schwacher Schimmer
            q = (f - PUNKT) / 14
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    bild.setze(rx + 5 + dx, 8 + dy, mischen(NEBEL, ROT, round(q * 4) / 4))
        else:
            nase(bild, rx + 5, 8 - (1 if geht and (f // 4) % 2 else 0), f, p)
    if f >= FROH + 14:
        herzchen(bild, 25, 1 + (f // 10) % 2)


bilder = gerafft(sparblende(szene("kammer", [], [], ende=ENDE, extra=extra)), 208)

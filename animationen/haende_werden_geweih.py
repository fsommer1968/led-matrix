"""Eine braune Kinderhand drückt sich auf das weiße Papier, und daneben noch eine. Zwei Hände, das ist noch gar nichts, doch dann malt der Pinsel darunter einen Kopf, setzt zwei Augen hinein und zuletzt eine dicke rote Nase. Da blinzelt das Bild und lacht, denn die beiden Hände sind das Geweih von einem Rentier."""
import math

from szene import szene
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import herzchen

NAME = "haende_werden_geweih"
TITEL = "Zwei Hände und eine rote Nase"
MODELL = "Opus 5.6"

PAPIER, RAND, HAUT, AERMEL = (220, 228, 250), (164, 180, 230), (255, 206, 168), (60, 120, 236)
BRAUN, HELL, DUNKEL, ROT = (186, 104, 46), (244, 206, 156), (30, 16, 34), (255, 32, 44)
HAND = ["......gg.gg...", "...gg.gg.gg...", "...gg.gg.gg.gg", "...gg.gg.gg.gg", "gg.gg.gg.gg.gg", "gg.ggggggggggg", "ggggggggggggg.", ".ggggggggggg..", "..ggggggggg..."]
HX = 32                                                 # Mitte des Rentiers
LINKS, RECHTS, MALT, SCHNAUZE, AUGE1, AUGE2, NASE, WACH, ENDE = 14, 44, 76, 108, 130, 144, 160, 184, 258


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, PAPIER)
        b.rechteck(0, 0, 1, 16, RAND)
        b.rechteck(63, 0, 1, 16, RAND)


def hand(b, x, y, farbe, links):
    """Kinderhand mit gespreizten Fingern nach oben, 14 breit und 9 hoch; Mitte x, oberste Zeile y."""
    b.figur(round(x) - 7, round(y), HAND, {"g": farbe}, spiegeln=links)


def fleck(b, cx, cy, rx, ry, farbe, anteil):
    """Oval, das der Pinsel von links nach rechts ausmalt."""
    for y in range(math.floor(cy - ry), math.ceil(cy + ry) + 1):
        for x in range(math.floor(cx - rx), math.ceil(cx + rx) + 1):
            if ((x - cx) / (rx + 0.2)) ** 2 + ((y - cy) / (ry + 0.2)) ** 2 <= 1 and x <= cx - rx + (2 * rx + 1) * anteil and y < 16:
                b.setze(x, y, farbe)


def pinsel(b, x, y, farbe):
    """Ein Pinsel kommt von unten: Borsten voll Farbe, silberner Ring, blauer Stiel."""
    x, y = round(x), round(y)
    b.rechteck(x, y, 2, 3, farbe)
    b.rechteck(x, y + 3, 2, 1, (150, 160, 200))
    b.rechteck(x, y + 4, 2, 14, AERMEL)


def extra(bild, f, leer):
    wach = f >= WACH
    hop = 1 if wach and (f // 8) % 2 else 0
    # die beiden Abdrücke
    if f >= LINKS + 12:
        hand(bild, HX - 13, 0 + hop, BRAUN, False)
    if f >= RECHTS + 12:
        hand(bild, HX + 13, 0 + hop, BRAUN, True)
    # Kopf, Schnauze, Augen, Nase
    q = min(1, max(0, (f - MALT - 6) / 22))
    if q:
        fleck(bild, HX, 10, 8, 4, BRAUN, q)
        bild.rechteck(HX - 8, 7, round(17 * q), 1, BRAUN) if q > 0.9 else None
    q2 = min(1, max(0, (f - SCHNAUZE - 6) / 12))
    if q2:
        fleck(bild, HX, 13, 6, 2.6, HELL, q2)
    zu = wach and (WACH + 4 <= f < WACH + 8 or f % 48 in (2, 3, 4) or f > WACH + 40 and (f // 12) % 3 == 0)
    for t, dx in ((AUGE1, -5), (AUGE2, 4)):
        if f >= t + 7:
            if zu:
                bild.rechteck(HX + dx - (dx < 0), 8, 3, 1, DUNKEL)
            else:
                bild.rechteck(HX + dx, 7, 2, 2, DUNKEL)
                if wach:
                    bild.setze(HX + dx, 7, (255, 255, 255))
    if f >= NASE + 7:
        bild.rechteck(HX - 1, 9, 3, 4, ROT)
        bild.rechteck(HX - 2, 10, 5, 2, ROT)
        bild.setze(HX - 1, 10, (255, 190, 190))
    if wach and f >= WACH + 10:
        bild.rechteck(HX - 3, 14, 7, 1, (170, 30, 60))
        bild.setze(HX - 4, 13, (170, 30, 60))
        bild.setze(HX + 4, 13, (170, 30, 60))
    # die Hände drücken
    for t, x, links in ((LINKS, HX - 13, False), (RECHTS, HX + 13, True)):
        u = f - t
        if 0 <= u < 28:
            y = wegpunkt(u, ((0, 17), (10, 0), (15, 0), (27, 17)))
            hand(bild, x, y, HAUT, links)
            bild.rechteck(x - 4, round(y) + 9, 8, 16, HAUT)
            bild.rechteck(x - 5, round(y) + 11, 10, 16, AERMEL)
    # der Pinsel malt
    if MALT <= f < MALT + 36:
        u = f - MALT
        pinsel(bild, wegpunkt(u, ((0, 20), (6, 24), (28, 40), (36, 46))), wegpunkt(u, ((0, 18), (6, 9), (28, 9), (36, 18))) + (2 if 6 <= u < 28 and (u // 3) % 2 else 0), BRAUN)
    if SCHNAUZE <= f < SCHNAUZE + 24:
        u = f - SCHNAUZE
        pinsel(bild, wegpunkt(u, ((0, 22), (6, 26), (18, 37), (24, 42))), wegpunkt(u, ((0, 18), (6, 12), (18, 12), (24, 18))), HELL)
    for t, x, y, c in ((AUGE1, HX - 5, 7, DUNKEL), (AUGE2, HX + 4, 7, DUNKEL), (NASE, HX, 10, ROT)):
        if t <= f < t + 14:
            pinsel(bild, x, wegpunkt(f - t, ((0, 18), (6, y), (8, y), (13, 18))), c)
    if wach and f > WACH + 14:
        herzchen(bild, 57, 9 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

"""Der Clown lässt alle an seiner großen Blume riechen, da spritzt sie dem Kater Wasser ins Gesicht und dann dem Hund, und der Clown lacht sich krumm. Zuletzt hält er sie dem Elefanten hin, der saugt mit dem Rüssel das ganze Wasser aus der Blume und spritzt zurück, bis der Clown patschnass dasitzt."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import huepft, weich
from _form import mal, strich
from _raffen import gerafft
from _schelme import buehne
from _stell import zu
from _tiere import ELEFANT, ELEFANTF
from _truhe import hund, kater

NAME = "clownsblume"
TITEL = "Die Spritzblume"
MODELL = "Opus 5.6"

WAND = (36, 60, 150)
CLOWN = ["...bbb...", "..bbbbb..", "oowwwwwoo", "oowkwkwoo", "oowwrwwoo", ".owrrrwo.", "..yyyyy..", ".gggpggg.", ".gpgggpg.", ".ggggggg.", "..ggggg..", "..gg.gg..", ".rr...rr."]
NASS = ["..wwwww..", "o.wkwkw.o", "oowwrwwoo", "o.wwwww.o", "o.yyyyy.o", ".gggpggg.", ".gpgggpg.", ".gggggggg", "..gggggrr", "..rr....."]
CF = {"b": (60, 130, 255), "o": (255, 130, 30), "w": (255, 246, 236), "k": (24, 14, 40), "r": (240, 40, 60), "y": (255, 225, 80), "g": (50, 190, 110), "p": (255, 110, 190)}
WASSER, WASSER_H = (70, 170, 255), (200, 236, 255)
CX, BLX, BLY = 17, 29, 6                                # Clown, Blume
KATER_, KSPRITZ, KWEG = 8, 34, 58
HUND_, HSPRITZ, HWEG = 72, 94, 118
ELE, SAUGT, DICK, SPRITZT, SITZT, ENDE = 126, 156, 178, 188, 200, 254


def hinten(bild, f, leer):
    buehne(bild, leer, WAND)


def blume(b, x, y, welk=0.0):
    x, y = round(x), round(y + 4 * welk)
    c = (255, 90, 150) if welk < 0.5 else (190, 110, 140)
    for dx, dy in ((-1, -2), (0, -2), (1, -2), (-2, -1), (2, -1), (-2, 0), (2, 0), (-2, 1), (2, 1), (-1, 2), (0, 2), (1, 2)):
        b.setze(x + dx, y + dy, c)
    b.rechteck(x - 1, y - 1, 3, 3, (255, 220, 70) if welk < 0.5 else (170, 140, 80))
    b.setze(x, y, (120, 60, 20))


def strahl(b, f, x0, y0, x1, y1, dick=1):
    """Wasserstrahl mit hellen Tropfen."""
    n = abs(x1 - x0)
    for q in range(n + 1):
        x = x0 + (x1 - x0) * q / n
        y = y0 + (y1 - y0) * q / n - 1.2 * math.sin(math.pi * q / n)
        b.rechteck(round(x), round(y), 1, dick, WASSER_H if (q + f) % 4 == 0 else WASSER)


def spritzer(b, f, x, y):
    for k in range(5):
        u = (f * 2 + 5 * k) % 10
        w = math.pi * (1.1 + 0.2 * k)
        b.setze(x + (2 + u * 0.6) * math.cos(w), y + (2 + u * 0.5) * math.sin(w), WASSER_H)


def extra(bild, f, leer):
    lacht = KSPRITZ + 8 <= f < HUND_ or HSPRITZ + 8 <= f < ELE + 4
    welk = weich(f, SAUGT + 4, DICK)
    # der Clown
    if f < SITZT:
        z = list(CLOWN)
        if zu(f, 50, 20) or lacht and (f // 8) % 2:
            z[3] = "oowwwwwoo"
        if lacht:
            z[5] = ".owkkkwo."
        staunt = SAUGT + 8 <= f
        if staunt:
            z[5] = ".owwkwwo."
        y = 12 - (huepft(f, 1, 5) if lacht else 0)
        mal(bild, CX + 0.5, y, z, CF)
        bild.linie(CX + 4, 7, BLX - 3, 7 + round(3 * welk), CF["g"])  # der Arm mit der Blume
        blume(bild, BLX, BLY, welk)
    else:
        mal(bild, CX + 0.5, 12, NASS, CF)
        for k in range(3):                              # er tropft
            u = (f + 7 * k) % 20
            bild.setze(CX - 4 + 4 * k, 4 + u * 0.45, WASSER)
        bild.rechteck(CX - 6, 12, 12, 1, WASSER)        # Pfütze
        mal(bild, CX + 0.5, 12, NASS, CF)
        # der Hut fliegt weg und landet daneben
        p = min(1, (f - SITZT) / 14)
        hx, hy = CX + 14 * p, 2 + 10 * p - 10 * p * (1 - p)
        bild.rechteck(round(hx) - 2, round(hy), 5, 1, CF["b"])
        bild.rechteck(round(hx) - 1, round(hy) - 1, 3, 1, CF["b"])
    # Kater und Hund
    for gast, t0, ts, tw in ((kater, KATER_, KSPRITZ, KWEG), (hund, HUND_, HSPRITZ, HWEG)):
        if not t0 <= f < tw + 14:
            continue
        x = 72 - 30 * weich(f, t0, ts - 8) + 34 * weich(f, tw - 4, tw + 13)
        geht = f < ts - 8 or f > tw - 4
        nass = ts <= f < tw
        zittert = (f // 2) % 2 if ts + 12 <= f < tw - 4 else 0
        if gast is kater:
            kater(bild, x + zittert, 12, f, links=f <= tw - 4, geht=geht, augen="zu" if nass else "auf")
        else:
            hund(bild, x + zittert, 12, f, links=f <= tw - 4, geht=geht)
        if ts <= f < ts + 14:
            strahl(bild, f, BLX + 3, BLY, round(x) - 5, 6)
            spritzer(bild, f, x - 4, 6)
        elif ts + 14 <= f < tw - 4:                     # er schüttelt sich
            spritzer(bild, f, x - 2, 5)
    # der Elefant
    if f >= ELE:
        x = 76 - 28 * weich(f, ELE, SAUGT - 6)
        z = list(ELEFANT)
        froh = f > SITZT + 4
        if zu(f, 52, 10) or froh and (f // 9) % 2:
            z[3] = z[3].replace("k", "b")
        if f < SAUGT - 6 and (f // 5) % 2:
            z[-2], z[-1] = "...bbb.bbb...bb.", "...ddd.ddd......"
        y = 12 - (huepft(f, 1, 9) if froh else 0)
        z2 = [r if n < 6 else r[:14 if n < 9 else 12].ljust(16, ".") for n, r in enumerate(z)]
        mal(bild, x, y, z2, ELEFANTF, True)
        # der Rüssel
        rx, ry = round(x) - 7, y - 5
        b = ELEFANTF["b"]
        if f < SAUGT - 2:
            strich(bild, [(rx, ry), (rx - 1, ry + 4)], b, 2)
        elif f < DICK:
            strich(bild, [(rx, ry), (rx - 4, ry + 1), (BLX + 4, BLY + 1 + round(3 * welk))], b, 2)
            if f >= SAUGT + 2:                          # das Wasser wandert durch den Rüssel
                u = (f // 2) % 6
                bild.rechteck(BLX + 4 + u, BLY + 1 + round(3 * welk * (1 - u / 8)), 2, 2, WASSER)
        elif f < SPRITZT:                               # dicke Backen, er holt Luft
            strich(bild, [(rx, ry), (rx - 4, ry - 1 - (f - DICK) // 5)], b, 3)
            bild.rechteck(rx + 1, ry - 1, 3, 4, WASSER)
        elif f < SITZT + 10:
            strich(bild, [(rx, ry), (rx - 4, ry - 1)], b, 2)
            strahl(bild, f, rx - 5, ry - 1, CX + 4, 5, 3)
            spritzer(bild, f, CX + 2, 4)
            spritzer(bild, f + 3, CX - 3, 6)
        else:
            h = (f // 8) % 2
            strich(bild, [(rx, ry), (rx - 3, ry - 2), (rx - 4, ry - 4 - h)], b, 2)
    if DICK - 6 <= f < SPRITZT + 4:
        ausruf(bild, 9, 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

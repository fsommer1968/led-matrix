"""Am Nordpol will die Sonne nicht untergehen, und die Tiere warten vergeblich auf das Feuerwerk. Da taucht der Tintenfisch auf und spritzt den ganzen Himmel mit seiner Tinte dunkel, und endlich steigen die Raketen."""
import math

from szene import eff, szene
from _buehne import huepft, scheibe, weich
from _figurinen import hase, pinguin
from _form import mal
from _stell import bluete, zu

NAME = "tintennacht"
TITEL = "Die Tintennacht"
MODELL = "Opus 5.6"

TAG, NACHT, EIS, EIS_D, MEER, MEER_H = (70, 140, 215), (12, 16, 66), (232, 242, 255), (140, 180, 230), (10, 70, 150), (60, 140, 215)
KRAKE = ["...oooo...", "..oooooo..", ".oooooooo.", ".owwoowwo.", ".owkoowko.", ".oooooooo.", "..oorroo..", ".oooooooo."]
KC = {"o": (240, 90, 130), "w": (255, 255, 255), "k": (20, 14, 40), "r": (150, 30, 70)}
KX = 45                                                 # wo er auftaucht
GAEHNT, KOMMT, OBEN, SPRITZT, DUNKEL, RAKETEN, ENDE = 40, 62, 78, 88, 150, 158, 236
# Tintenflecken: (Bild, x, y, Halbmesser)
KLECKSE = ((0, 45, 3, 9), (7, 34, 2, 9), (14, 55, 4, 10), (21, 24, 3, 10), (28, 62, 9, 9), (34, 14, 2, 10), (40, 34, 9, 10), (46, 4, 4, 11), (48, 18, 9, 11), (50, 48, 9, 11), (52, 62, 3, 9), (53, 28, 5, 11))


def hinten(bild, f, leer):
    for b, himmel in ((bild, TAG if f < DUNKEL else NACHT), (leer, TAG)):
        b.rechteck(0, 0, 64, 12, himmel)
    # die Sonne steht hartnäckig am Himmel
    sx, sy = 27, 4
    if f < DUNKEL:
        scheibe(bild, sx, sy, 3, (255, 220, 70))
        for s in (-1, 1):
            bild.setze(sx + s, sy - 1, (150, 80, 20))
        bild.rechteck(sx - 1, sy + 1, 3, 1, (235, 110, 50))
        for k in range(8):
            w = k * math.pi / 4 + f * 0.02
            bild.setze(sx + 5 * math.cos(w), sy + 5 * math.sin(w), (255, 235, 130))
    for t, x, y, r in KLECKSE:                          # Klecks für Klecks wird es dunkel
        u = f - SPRITZT - t
        if u >= 8 and f < DUNKEL:
            q = r * weich(u, 8, 18)                     # ein zackiger Fleck aus vier Tupfern
            for dx, dy, g in ((0, 0, 0.72), (-0.75, 0.3, 0.5), (0.75, -0.15, 0.55), (0.2, 0.7, 0.42)):
                if q > 1:
                    scheibe(bild, x + dx * q, y + dy * q, g * q, NACHT)
            if u < 24:
                for k in range(3):                      # Tropfen laufen herunter
                    bild.rechteck(x - 5 + 5 * k, round(y + r * 0.7), 1, 2 + k % 2, NACHT)
    if f >= DUNKEL:
        for x, y in ((6, 2), (22, 1), (37, 4), (58, 2)):
            if (f // 14 + x) % 4:
                bild.setze(x, y, (220, 225, 255))
        for t, x, y, c in ((0, 30, 4, (255, 90, 130)), (22, 56, 4, (255, 220, 80)), (40, 14, 3, (110, 240, 130)), (58, 35, 5, (100, 210, 255))):
            u = f - RAKETEN - t
            if 0 <= u < 12:
                h = round(11 - (11 - y) * u / 12)
                bild.setze(x, h, (255, 255, 255))
                bild.setze(x, h + 1, (255, 190, 60))
            bluete(bild, f, RAKETEN + t + 12, x, y, c, NACHT, 5)
    for b in (bild, leer):
        b.rechteck(0, 12, 64, 1, MEER_H)
        b.rechteck(0, 13, 64, 3, MEER)
        b.rechteck(0, 11, 22, 1, EIS)                   # die Scholle
        b.rechteck(0, 12, 23, 1, EIS)
        b.rechteck(1, 13, 20, 1, EIS_D)


def krake(bild, f):
    if f < KOMMT:
        return
    y = 19 - 7 * weich(f, KOMMT, OBEN)
    y = round(y + 0.6 * math.sin(f * 0.15))
    if f > RAKETEN:
        y -= huepft(f, 1, 9)
    z = list(KRAKE)
    pustet = any(0 <= f - SPRITZT - t < 6 for t, *_ in KLECKSE)
    if pustet:
        z[0] = "..oooooo.."
        z[3], z[4] = ".oooooooo.", ".oeeooeeo."
    elif zu(f, 44, 20) or f > RAKETEN and (f // 11) % 3 == 0:
        z[3], z[4] = ".oooooooo.", ".oeeooeeo."
    mal(bild, KX, y, z, {**KC, "e": (120, 20, 60)})
    for s in (-1, 1):                                   # zwei Arme winken aus dem Wasser
        w = math.sin(f * 0.2 + s)
        bild.linie(KX + s * 6, y - 1, KX + s * 8, round(y - 3 - w), KC["o"])
        bild.setze(KX + s * 8, round(y - 4 - w), (255, 190, 210))
    for k in range(-7, 8):                              # das Wasser davor
        bild.setze(KX + k, 12, MEER_H)
        for r in (13, 14, 15):
            bild.setze(KX + k, r, MEER)
    for t, x, yy, _ in KLECKSE:                         # der Tintenstrahl
        u = f - SPRITZT - t
        if 0 <= u < 10:
            p = u / 9
            for q in (0, 0.12, 0.24):
                r = max(0, p - q)
                bild.rechteck(round(KX + (x - KX) * r), round(3 + (yy - 3) * r - 2 * math.sin(math.pi * r)), 2, 2, NACHT)


def extra(bild, f, leer):
    # die Rakete steckt bereit
    if f < RAKETEN:
        bild.rechteck(19, 7, 1, 4, (190, 130, 80))
        bild.rechteck(18, 4, 3, 4, (235, 50, 70))
        bild.setze(19, 3, (255, 220, 80))
    hoch = huepft(f, 2) if f > RAKETEN + 8 else (f // 4) % 2 if GAEHNT <= f < KOMMT else 0
    pinguin(bild, 4, 10 - hoch, f, froh=f > RAKETEN + 20)
    hase(bild, 12, 10 - (huepft(f + 5, 2) if f > RAKETEN + 8 else 0), f, froh=f > RAKETEN + 20, versatz=14)
    krake(bild, f)


bilder = szene("kammer", [], [eff("frage", 18, 22, 45, 3), eff("ausruf", OBEN - 4, 12, 58, 2), eff("herz", RAKETEN + 60, 22, 46, 2)], ende=ENDE, hinten=hinten, extra=extra)

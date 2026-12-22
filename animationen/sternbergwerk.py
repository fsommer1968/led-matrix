"""Der Himmel ist leer, tief im Berg klopft der Wichtel mit der Hacke, und mit jedem Schlag springt ein goldener Stern aus dem Stein in den Wagen. Der volle Wagen rollt hinaus in die Nacht, kippt um, und alle Sterne fliegen an ihren Platz."""
import math

from szene import szene
from _buehne import huepft, weich
from _figurinen import bogen, stern
from _form import mal
from _raffen import gerafft
from _schwenk import Blick, flaeche

NAME = "sternbergwerk"
TITEL = "Das Sternbergwerk"
MODELL = "Opus 5.6"

NACHT, FELS, FELS_D, STOLLEN, BALKEN = (12, 18, 78), (96, 88, 158), (62, 56, 112), (38, 30, 66), (176, 110, 60)
SCHNEE, SCHATTEN, GOLD_, GOLD_H = (228, 235, 252), (128, 146, 208), (255, 210, 60), (255, 246, 180)
SCHIENE, WAGEN, WAGEN_D, RAD = (150, 150, 180), (214, 90, 60), (150, 50, 44), (40, 34, 60)
WICHTEL = ["..yrr...", ".rrrr...", ".hhkh...", ".hhhh...", ".wwww...", "gggwgg..", "ggggggh.", ".gggg...", ".d..d..."]
WF = {"y": (255, 250, 170), "r": (240, 50, 60), "h": (245, 200, 165), "k": (20, 15, 40), "w": (255, 255, 255), "g": (60, 200, 100), "d": (150, 110, 90)}
WX, WAGEN_X, AUSGANG, PORTAL = 17, 33, 58, 66
SCHLAEGE = (34, 54, 74, 94, 114)                        # in diesen Bildern trifft die Hacke
ROLLT, STEHT, KIPPT, ENDE = 140, 186, 194, 252
# Plätze der Sterne am Himmel (Bühnenspalten; der Blick steht am Ende bei 58)
HIMMEL_ = ((83, 3), (92, 5), (101, 3), (110, 6), (118, 3))
BLICK_ENDE = 58


def kamera(f):
    return BLICK_ENDE * weich(f, ROLLT + 6, STEHT)


def hinten(bild, f, leer):
    flaeche(leer, NACHT)
    b = Blick(bild, kamera(f))
    b.rechteck(0, 0, 130, 16, NACHT)
    b.rechteck(0, 0, AUSGANG + 1, 16, FELS)
    for x in range(AUSGANG + 1, PORTAL + 1):            # der Berg fällt rechts bis zum Portal ab
        oben = min(5, x - AUSGANG)
        b.rechteck(x, oben, 1, 16 - oben, FELS)
        b.setze(x, oben - 1, SCHNEE)
    b.rechteck(9, 2, AUSGANG - 9, 12, STOLLEN)          # Stollen, zum Ausgang hin niedriger
    b.rechteck(AUSGANG, 5, 3, 9, STOLLEN)
    b.rechteck(AUSGANG + 3, 7, PORTAL - AUSGANG - 2, 7, STOLLEN)
    b.rechteck(PORTAL, 6, 2, 8, BALKEN)                 # das Tor nach draußen
    b.rechteck(PORTAL, 7, 1, 7, STOLLEN)
    for x in (24, 46):                                  # Stützbalken
        b.rechteck(x, 2, 1, 12, BALKEN)
    b.rechteck(38, 2, 1, 1, BALKEN)                     # Lampe an der Decke
    b.rechteck(37, 3, 3, 2, (255, 246, 180))
    b.rechteck(9, 14, 70, 1, SCHIENE)
    b.rechteck(9, 15, 70, 1, FELS_D)
    b.rechteck(PORTAL + 2, 14, 80, 1, SCHNEE)
    b.rechteck(PORTAL + 2, 15, 80, 1, SCHATTEN)


def wagen(b, x, sterne, kipp):
    x = round(x)
    if kipp < 0.5:
        for k in range(sterne):                         # Sterne schauen oben heraus
            stern(b, x - 3 + (k % 3) * 3, 8 - (k // 3) * 2, GOLD_ if k % 2 else (255, 180, 40), GOLD_H, False)
        b.rechteck(x - 5, 8, 11, 1, WAGEN_D)
        b.rechteck(x - 5, 9, 11, 3, WAGEN)
        b.rechteck(x - 4, 12, 9, 1, WAGEN)
    else:                                               # nach rechts gekippt
        for k in range(8):
            b.rechteck(x - 3 + k, 5 + k // 2 + (1 if k > 5 else 0), 4 if k < 6 else 3, 5 if k < 6 else 4, WAGEN)
        b.rechteck(x + 6, 7, 1, 5, WAGEN_D)
    for d in (-3, 3):
        b.rechteck(x + d - 1, 12, 3, 2, RAD)
        b.setze(x + d, 12, (200, 200, 220))


def hacke(b, x, y, w):
    """Hacke am Ende des Arms: Stiel in Richtung w, quer davor das Eisen."""
    ex, ey = x + 5 * math.cos(w), y + 5 * math.sin(w)
    for q in range(6):
        b.setze(x + q * math.cos(w), y + q * math.sin(w), (206, 134, 66))
    for q in (-2, -1, 0, 1, 2):
        b.setze(ex - q * math.sin(w), ey + q * math.cos(w), (220, 226, 245))


def extra(bild, f, leer):
    b = Blick(bild, kamera(f))
    # im Fels links funkeln noch Sterne
    for k, t in enumerate(SCHLAEGE):
        x, y = ((6, 9), (6, 5), (2, 7), (6, 13), (2, 11))[k]
        if f < t:
            stern(b, x, y, GOLD_, GOLD_H, False)
    weg = weich(f, ROLLT, STEHT)
    zurueck = min((t - f for t in SCHLAEGE if t > f), default=99)
    seit = min((f - t for t in SCHLAEGE if f >= t), default=99)
    # der Wagen
    gefangen = sum(f >= t + 16 for t in SCHLAEGE)
    kipp = weich(f, KIPPT, KIPPT + 6) if f >= KIPPT else 0
    vx = WAGEN_X + (85 - WAGEN_X) * weg
    if f < KIPPT + 34:
        wagen(b, vx, gefangen if f < KIPPT + 3 else 0, kipp)
    else:
        wagen(b, vx, 0, 0)
    # Sterne springen aus dem Stein über ihn hinweg in den Wagen
    for t in SCHLAEGE:
        if t <= f < t + 16:
            x, y = bogen((f - t) / 16, 8, 9, WAGEN_X, 8, 5.5)
            stern(b, x, max(4, y), GOLD_, GOLD_H)
    # der Wichtel: hackt nach links, schiebt dann nach rechts
    if f < ROLLT - 10:
        mal(b, WX, 13, WICHTEL, WF, True)
        w = math.pi * (1.5 if 2 < zurueck < 10 else 1.02 if seit < 6 or zurueck <= 2 else 1.3)
        hacke(b, WX - 3, 9, w)
        if seit < 5:                                    # Funken am Stein
            for k in range(4):
                b.setze(9 + seit * 0.5 + k % 2, 6 + 2 * k - seit * 0.4, (255, 250, 210))
    else:
        px = WX + 5 * weich(f, ROLLT - 10, ROLLT) + (85 - WAGEN_X) * weg
        jubel = f >= KIPPT + 10
        y = 13 - ((f // 3) % 2 if 0 < weg < 1 else huepft(f, 2, 9) if jubel else 0)
        mal(b, px, y, WICHTEL, WF)
    # und fliegen hinauf an den Himmel
    for k, (x1, y1) in enumerate(HIMMEL_):
        t = KIPPT + 5 + 4 * k
        if f >= t:
            p = weich(f, t, t + 16)
            x, y = 91 + (x1 - 91) * p, 10 + (y1 - 10) * p - 2.5 * math.sin(math.pi * p)
            hell = p >= 1 and (f // 7 + k) % 4 == 0
            stern(b, x, max(2, y), GOLD_H if hell else GOLD_, GOLD_H)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 236)

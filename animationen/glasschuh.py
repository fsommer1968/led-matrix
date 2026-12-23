"""Auf dem roten Kissen liegt ein gläserner Schuh, und von oben probiert ihn ein Fuß nach dem anderen an, der vom Elefanten ist zu dick, der von der Ente zu breit und der vom Storch zu dünn. Da springt die Maus mit dem ganzen Körper hinein, er passt ihr wie ein Schlitten, und sie saust damit durch den Schnee davon."""
import math

from szene import szene
from _buehne import draussen, huepft, weich
from _flohmarkt import strecke, tanne
from _form import glanz, mal
from _gestalten import maus
from _kramladen import kreuz
from _raffen import gerafft

NAME = "glasschuh"
TITEL = "Der gläserne Schuh"
MODELL = "Opus 5.6"

HIMMEL = (44, 50, 146)
SCHUH = ["gg.........", "gwg........", "ggwg.......", "ggggw..ggg.", "gg.ggggwwgg", "gg...gggggg"]
SF = {"g": (150, 226, 255), "w": (255, 255, 255)}
CX = 32
FUESSE = (18, 60, 102)                                  # Elefant, Ente, Storch
MAUS, HINEIN, LOS, ENDE = 140, 158, 170, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def kissen(b, x, tief=0):
    x = round(x)
    b.rechteck(x - 9, 12 + tief, 19, 2 - tief, (240, 50, 80))
    b.rechteck(x - 8, 11 + tief, 17, 1, (255, 100, 120))
    for s in (-10, 10):
        b.setze(x + s, 13, (255, 210, 60))
        b.setze(x + s, 11 + tief, (255, 210, 60))


def bein(b, art, x, y):
    """Ein Bein kommt von oben, die Sohle steht auf Zeile y."""
    x, y = round(x), round(y)
    if art == 0:                                        # Elefant
        b.rechteck(x - 7, -1, 15, y - 1, (150, 170, 222))
        b.rechteck(x - 8, y - 3, 17, 4, (150, 170, 222))
        b.rechteck(x + 5, -1, 2, y - 2, (118, 136, 196))
        for k in range(4):
            b.rechteck(x - 7 + 4 * k, y - 1, 3, 2, (250, 236, 240))
    elif art == 1:                                      # Ente
        b.rechteck(x - 1, -1, 3, y - 2, (255, 150, 30))
        for k in range(4):
            b.rechteck(x - 3 - 2 * k, y - 3 + k, 7 + 4 * k, 1, (255, 150, 30))
        for dx in (-5, 0, 5):
            b.rechteck(x + dx, y - 1, 1, 2, (214, 100, 20))
    else:                                               # Storch
        b.rechteck(x, -1, 1, y + 1, (255, 70, 60))
        b.rechteck(x - 1, y - 7, 3, 2, (255, 70, 60))
        b.rechteck(x, y, 3, 1, (255, 70, 60))


def extra(bild, f, leer):
    fahrt = 1.5 * max(0, f - LOS - 10) ** 1.1 if f > LOS + 10 else 0
    strecke(bild, fahrt, [(o, lambda b, x: tanne(b, x, 13)) for o in (74, 92, 118, 131, 160, 178, 204)])
    # der Schuh
    x, y, tief = CX, 10, 0
    im_schuh = f >= HINEIN + 8
    if f >= LOS:
        q = weich(f, LOS, LOS + 10)
        x, y = CX + 6 * q, 10 + 3 * q
    huepfer = 0
    if fahrt:
        huepfer = max(0, round(3 * math.sin((f - LOS) * 0.21)))
        x = 38 - 8 * weich(f, LOS + 10, LOS + 40)
    # die Beine probieren an
    for art, t in enumerate(FUESSE):
        u = f - t
        if 0 <= u < 38:
            ziel = (4, 4, 9)[art]                       # der Storch kommt ganz hinein
            q = weich(u, 0, 9) - weich(u, 28, 37)
            fy = -4 + (ziel + 4) * q
            if art < 2 and u >= 9 and u < 28:
                tief = 1 if (u // 4) % 2 else 0
                fy += tief
            fx = CX + (0, 0, 2)[art] + (round(1.2 * math.sin(u * 0.9)) if 10 < u < 26 else 0)
            if art == 2:                                # der Schuh baumelt am dünnen Bein und fällt wieder herunter
                if 20 <= u < 28:
                    y -= round(3 * weich(u, 20, 26))
                    fy = y - 1
                elif 28 <= u < 32:
                    y -= (3, 2, 1, 0)[u - 28]
            bein(bild, art, fx, fy)
            if 11 <= u < 30:
                kreuz(bild, 51, 5)
    kx = CX - fahrt
    if kx > -14:
        kissen(bild, kx, tief)
    if im_schuh:
        maus(bild, x + 1, y - 2 - huepfer, f, zu_=fahrt and (f // 12) % 3 == 0)
    mal(bild, x + 0.5, y + tief - huepfer, SCHUH, SF)
    if f < LOS:
        glanz(bild, f, x - 4, 5, (255, 255, 255))
    if fahrt:
        for k in range(3):                              # Schnee stiebt hinterher
            u = (f + 3 * k) % 9
            bild.setze(x - 7 - u, 13 - (u * (8 - u)) // 6, (235, 245, 255))
        for k in range(2):
            bild.rechteck(round(x) - 14 - (5 * f + 9 * k) % 12, 6 + 3 * k, 4, 1, (110, 124, 220))
    # die Maus kommt und hüpft hinein
    if MAUS <= f < HINEIN + 8:
        q = weich(f, MAUS, HINEIN)
        mx, my = -6 + 24 * q, 13 - huepft(f, 1, 4)
        if f >= HINEIN:
            p = (f - HINEIN) / 8
            mx, my = 18 + 15 * p, 13 - 5 * p - 5 * math.sin(math.pi * p)
        maus(bild, mx, my, f)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

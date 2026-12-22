"""Die Maus legt beim Silvesterfest Platten auf, da springt der Kater auf den Plattenteller und wetzt daran seine Krallen, es ratscht, und alle erstarren. Doch er kratzt weiter, hin und her und genau im Takt, und auf einmal klingt es so gut, dass alle wilder tanzen als zuvor."""
import math

from szene import szene
from _beiwerk import baer, ausruf
from _buehne import huepft
from _figurinen import bogen, hase
from _form import mal, oval
from _gestalten import maus
from _manege import herzen, note
from _raffen import gerafft
from _stell import zimmer
from _strahlen import strahlen

NAME = "kratzkater"
TITEL = "Der Kater an den Plattentellern"
MODELL = "Opus 5.6"

WAND = (48, 28, 104)
PULT, PULT_H, PULT_D, PLATTE, RILLE, ETIKETT = (90, 110, 210), (170, 190, 255), (60, 74, 160), (22, 18, 40), (120, 124, 176), (255, 90, 130)
PX, MX = 27, 43                                         # Plattenteller und Maus
SPRUNG, DRAUF, STILL, TAKT, WILD, ENDE = 48, 62, 66, 104, 128, 254
SITZT = [".o...o.", "ooooooo", "ogkogko", "oownwoo", "wwwwwww", ".ooooo.", ".ooooo.", "oowwwoo"]
KF = {"o": (255, 140, 40), "g": (120, 255, 120), "k": (20, 12, 36), "w": (255, 245, 230), "n": (255, 90, 130), "s": (30, 30, 60)}
LICHTER = ((255, 80, 110), (255, 215, 70), (100, 200, 255), (130, 240, 140))


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (150, 90, 130), (92, 54, 96), 14)
    for b, g in ((bild, f), (leer, 0)):
        an = g < DRAUF or g >= TAKT
        for k in range(4):                              # bunte Lampen an der Decke
            c = LICHTER[(k + (g // 16 if an else 0)) % 4]
            b.rechteck(6 + 17 * k, 0, 2, 1, c if an or b is leer else tuple(v // 3 for v in c))
    for n in range(3):
        strahlen(bild, f, WILD + 8 + 34 * n, (48, 17, 49)[n], (4, 4, 5)[n],
                 ((255, 250, 210), LICHTER[n % 4]), 3, WAND, 24)


def dreh(f):
    """Winkel der Platte: erst gleichmäßig, dann Stillstand, dann hin und her."""
    if f < DRAUF:
        return f * 0.22
    if f < TAKT:
        kratzt = f >= STILL + 8
        return DRAUF * 0.22 + (0.5 * math.sin((f - STILL) * 0.8) if kratzt and (f // 8) % 2 else 0)
    return DRAUF * 0.22 + 1.1 * math.sin((f - TAKT) * 0.42)


def extra(bild, f, leer):
    tanzt = f < DRAUF or f >= WILD
    wild = f >= WILD
    still = DRAUF <= f < TAKT
    # das Pult mit dem Plattenteller
    bild.rechteck(PX - 11, 11, 32, 1, PULT_H)
    bild.rechteck(PX - 11, 12, 32, 2, PULT)
    for k in range(2):
        bild.rechteck(PX + 13 + 3 * k, 12, 2, 1, LICHTER[(k + f // 10) % 4] if not still else PULT_D)
    oval(bild, PX, 8, 11, 2.4, PLATTE)
    oval(bild, PX, 8, 7, 1.2, (62, 58, 104))            # eine breite Rille glänzt
    oval(bild, PX, 8, 5, 0.9, PLATTE)
    a = dreh(f)
    for r in (4, 7):                                    # die Rillen glänzen und drehen sich mit
        for q in (0, math.pi):
            bild.setze(PX + r * 1.3 * math.cos(a + q), 8 + 2.2 * math.sin(a + q) * r / 7, RILLE)
    bild.rechteck(PX - 2, 8, 5, 1, ETIKETT)
    bild.rechteck(PX - 1, 7, 3, 3, ETIKETT)
    bild.setze(PX, 8, (255, 255, 255))
    # der Kater
    if f < DRAUF:
        if f >= SPRUNG:
            x, y = bogen((f - SPRUNG) / (DRAUF - SPRUNG), -6, 13, PX, 8, 4)
            mal(bild, x + 0.5, max(8, y), SITZT, KF)
    else:
        z = list(SITZT)
        s = 0
        kratzt = f >= STILL + 8
        if kratzt:                                      # beide Pfoten hin und her
            s = round(2.2 * math.sin((f - STILL) * 0.8)) if f < TAKT else round(2.6 * math.sin((f - TAKT) * 0.42))
        if f < TAKT and (f // 10) % 3 == 0 or f % 50 in (10, 11):
            z[2] = "ooooooo"
        if wild:                                        # mit Sonnenbrille
            z[2] = "sssosss"
        mal(bild, PX + 0.5 + (round(math.sin(f * 0.21)) if wild else 0), 8, z, KF)
        for q in (-1, 1):
            bild.rechteck(PX + q * 4 + s - (1 if q < 0 else 0), 8, 2, 2, KF["w"])
            if kratzt and f < TAKT:                     # ratsch!
                for k in range(2):
                    if (f // 3 + k) % 2:
                        bild.setze(PX + q * (9 + k), 7 - k, (255, 240, 150))
        bild.setze(PX - 5, 7 - (f // 7) % 2, KF["o"])
        bild.setze(PX - 6, 6 - (f // 7) % 2, KF["o"])
    # die Maus mit den Kopfhörern
    my = 10 - (huepft(f, 1, 6) if tanzt else 0)
    maus(bild, MX, my, f, links=True)
    bild.rechteck(MX - 1, my - 5, 3, 1, (240, 240, 255))
    bild.rechteck(MX + 1, my - 4, 1, 2, (240, 60, 90))
    # die Gäste
    baer(bild, 8, 13 - (huepft(f, 3 if wild else 1, 7 if wild else 11) if tanzt else 0), f, froh=tanzt, schreck=still and f < TAKT - 12)
    hase(bild, 57, 13 - (huepft(f + 4, 4 if wild else 2, 7 if wild else 11) if tanzt else 0), f, froh=tanzt)
    if DRAUF <= f < DRAUF + 16:
        ausruf(bild, 16, 1)
        ausruf(bild, 50, 2)
    # Musik
    if tanzt:
        for k in range(2 if wild else 1):
            u = (f + 13 * k) % 36
            if u < 28 and (f >= u + WILD or f < DRAUF):
                note(bild, 48 + (u // 6) % 2 if k == 0 else 36 + (u // 6) % 2, 5 - u // 6, ((255, 235, 120), (130, 230, 255), (255, 150, 210))[k])
    if f > WILD + 20:
        herzen(bild, f, WILD + 20, ((16, 3),))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 172)

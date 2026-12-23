"""Auf der großen Waage liegt links ein dickes Paket, die Maus wirft auf die andere Schale einen Lebkuchen, dann eine Christbaumkugel, und sogar der Kater legt sich dazu, doch nichts bewegt sich. Da wirft sie ein winziges rotes Herz hinauf, und auf einmal wiegt es mehr als alles andere, das Paket fliegt hoch, springt auf, und heraus regnen lauter Herzen."""
import math

from szene import szene
from _beiwerk import frage, herz
from _buehne import huepft, weich
from _figurinen import bogen, kugel
from _gestalten import maus
from _manege import funkeln
from _raffen import gerafft
from _stell import zimmer
from _truhe import kater
from _zutaten import schlafkater

NAME = "herzwaage"
TITEL = "Das schwere Herz"
MODELL = "Opus 5.6"

WAND = (46, 56, 140)
GOLD, GOLD_D = (255, 196, 60), (190, 120, 40)
PAPIER, BAND = (40, 190, 120), (255, 240, 120)
KEKS, GUSS = (230, 150, 70), (255, 255, 255)
W1, L1, W2, L2, KOMMT, SPRUNG, KLIEGT, HOLT, W3, L3, OFFEN, ENDE = 26, 38, 60, 72, 78, 94, 106, 124, 144, 158, 176, 254
LX, RX, MX = 12, 52, 32                                 # Mitte der Schalen und der Säule


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (206, 130, 80), (140, 84, 60))


def lebkuchen(b, x, y):
    b.rechteck(round(x) - 1, round(y) - 2, 3, 3, KEKS)
    b.setze(x, y - 1, GUSS)


def extra(bild, f, leer):
    # wie schief der Balken hängt: 1 = links unten, -1 = rechts unten
    k = 1 - 2 * weich(f, L3, L3 + 10)
    if L3 + 10 <= f < L3 + 26:                          # er federt nach
        k += 0.34 * math.sin((f - L3 - 10) * 0.8) * (1 - (f - L3 - 10) / 16)
    ly, ry = round(3 + 3 * k), round(3 - 3 * k)
    # Säule, Fuß und Balken
    bild.rechteck(MX, 2, 2, 11, GOLD)
    bild.rechteck(MX - 4, 13, 10, 1, GOLD)
    bild.linie(LX, ly, RX, ry, GOLD)
    bild.rechteck(MX, 2, 2, 2, (255, 240, 190))
    for x, y in ((LX, ly), (RX, ry)):
        for s in (-1, 1):
            bild.linie(x, y, x + 7 * s, y + 5, GOLD_D)
        bild.rechteck(x - 8, y + 6, 17, 1, GOLD)
    # links das dicke Paket; es fliegt hoch, landet neben der Säule und springt auf
    gx, py = LX, ly + 5
    if f >= L3 + 4:
        gx, py = bogen((f - L3 - 4) / 16, LX, 11, 22, 13, 7)
        gx, py = round(gx), max(5, round(py))
    offen = f >= OFFEN
    bild.rechteck(gx - 5, py - 5, 11, 6, PAPIER)
    bild.rechteck(gx - 1, py - 5, 3, 6, BAND)
    if not offen:
        bild.rechteck(gx - 5, py - 3, 11, 1, BAND)
        for dx in (-2, -1, 1, 2):
            bild.setze(gx + dx, py - 6, BAND)
    else:                                               # der Deckel ist fort, Herzen quellen heraus
        bild.rechteck(gx - 5, py - 5, 11, 1, (18, 100, 70))
        for n in range(4):
            u = f - OFFEN - 9 * n
            if u >= 0:
                u %= 36
                if u < 26:
                    herz(bild, round(gx + (n - 1.5) * (1.5 + u * 0.14)), max(0, round(py - 7 - u * 0.36)), ((255, 90, 140), (255, 160, 190), (255, 60, 100), (255, 120, 90))[n])
    if OFFEN <= f < OFFEN + 16:                         # der Deckel fliegt
        x, y = bogen((f - OFFEN) / 16, gx, py - 6, 5, 13, 4)
        bild.rechteck(round(x) - 4, round(y), 9, 1, PAPIER)
    elif offen:
        bild.rechteck(1, 13, 9, 1, PAPIER)
    # rechts: Lebkuchen, Kugel, Kater, Herz
    oben = ry + 5
    if f >= L1:
        lebkuchen(bild, 56, oben)
    if f >= L2:
        kugel(bild, 59, oben - 1, (240, 60, 200))
    if f >= KLIEGT:
        schlafkater(bild, 49.5, oben, f, links=True)
    if f >= L3:
        herz(bild, 50, oben - 7, (255, 40, 80))
        if f < L3 + 12 or f % 40 < 14:
            funkeln(bild, f, 50, oben - 6, (255, 230, 150), 4)
    # der Kater kommt und springt auf die Schale
    if KOMMT <= f < SPRUNG:
        kater(bild, 74 - 14 * weich(f, KOMMT, SPRUNG - 3), 13, f, links=True, geht=True)
    elif SPRUNG <= f < KLIEGT:
        x, y = bogen((f - SPRUNG) / (KLIEGT - SPRUNG), 60, 13, 49, oben, 1.5)
        schlafkater(bild, x, y, 0, links=True, farben={"k": (20, 12, 36)})
    # was noch am Boden liegt
    if f < W1 - 14:
        lebkuchen(bild, 26, 13)
    if f < W2 - 12:
        kugel(bild, 21, 12, (240, 60, 200))
    # die Maus wirft
    if f < W2 - 20:
        x = 27 + 13 * weich(f, W1 - 14, W1 - 2) - 16 * weich(f, L1 + 2, W2 - 12)
    else:
        x = 24 + 16 * weich(f, W2 - 12, W2 - 2)
    links = L1 + 2 <= f < W2 - 12
    froh = f >= OFFEN
    y = 13 - (huepft(f, 2, 9) if froh else 0)
    maus(bild, x, y, f, links=links or froh and (f // 20) % 2 == 1)
    if W1 - 14 <= f < W1:
        lebkuchen(bild, x, 7)
    elif W1 <= f < L1:
        lebkuchen(bild, *bogen((f - W1) / (L1 - W1), 40, 7, 56, 5, 4))
    if W2 - 12 <= f < W2:
        kugel(bild, x, 6, (240, 60, 200))
    elif W2 <= f < L2:
        kugel(bild, *bogen((f - W2) / (L2 - W2), 40, 6, 59, 4, 3.5), (240, 60, 200))
    if L1 + 2 <= f < L1 + 14 or KLIEGT + 4 <= f < HOLT:
        frage(bild, 37, 3)
    if HOLT <= f < W3:                                  # das Herz aus ihrer Brust
        p = weich(f, HOLT, HOLT + 10)
        herz(bild, 40, round(9 - 5 * p), (255, 40, 80))
        funkeln(bild, f, 40, round(10 - 5 * p), (255, 200, 120), 4)
    elif W3 <= f < L3:
        hx, hy = bogen((f - W3) / (L3 - W3), 40, 4, 50, -1, 2)
        herz(bild, round(hx), max(0, round(hy)), (255, 40, 80))
    if f >= OFFEN + 24:                                 # Herzen regnen auch rechts herab
        for n, (hx, t) in enumerate(((43, 0), (61, 14))):
            hy = (f - OFFEN - 24 - t) * 0.45
            if hy >= 0:
                hy = hy % 16 - 3
                if hy < (4 if n == 0 else 8):
                    herz(bild, hx, round(hy), ((255, 150, 180), (255, 90, 140))[n])


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

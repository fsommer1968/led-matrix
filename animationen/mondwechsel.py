"""Der alte Mond ist grau und flackert nur noch müde, da hebt der Elefant die Maus mit dem Rüssel hinauf, und sie schraubt ihn aus dem Himmel wie eine Lampe. Einen Augenblick ist es ganz dunkel, dann schraubt sie einen nagelneuen hinein, und er strahlt so hell und fröhlich, dass das neue Jahr gleich losgehen kann."""
import math

from szene import szene
from _buehne import NACHT, SCHATTEN, SCHNEE, draussen, scheibe, weich
from _fundus import elefant
from _gestalten import huepft, maus
from _kabinett import daemmer
from _raffen import gerafft
from _sammelsurium import mond
from _strahlen import strahlen

NAME = "mondwechsel"
TITEL = "Ein neuer Mond, bitte"
MODELL = "Opus 5.6"

EX, MX, PLATZ, KISTE = 10, 23, (33, 5), 56              # Elefant, Maus, Fassung am Himmel, Karton
HEBT, OBEN, AB, SINKT, WEG, KARTON, SCHWEBT, DA, FEST, AN, ENDE = 16, 34, 70, 74, 94, 96, 104, 130, 134, 164, 254
GRAU, GRAU_H, FLECK, MATT, HELL = (112, 116, 150), (170, 166, 150), (78, 80, 116), (206, 200, 180), (255, 230, 100)


def hinten(bild, f, leer):
    draussen(bild, leer)
    for b in (bild, leer):
        for x, y in ((5, 1), (46, 2), (62, 4)):
            b.setze(x, y, (120, 130, 184))
        b.rechteck(PLATZ[0] - 1, 0, 3, 1, (200, 206, 230))      # die Fassung


def kugel(b, x, y, farbe, fleck, w=0.0):
    """Mond ohne Gesicht; beim Schrauben (Winkel w) wandern die Flecken um ihn herum."""
    x, y = round(x), round(y)
    scheibe(b, x, y, 4.3, farbe)
    for a, dy, h in ((0.5, -2, 2), (2.4, 1, 2), (4.2, -1, 1), (5.4, 2, 1)):
        if math.cos(a + w) > 0.15:
            b.rechteck(x + round(3.1 * math.sin(a + w)) - (h > 1), y + dy, h, h, fleck)
    b.rechteck(x - 1, y - 5, 3, 1, (200, 206, 230))     # das Gewinde


def extra(bild, f, leer):
    an = f >= AN
    froh = f >= AN + 6
    schraubt = OBEN + 2 <= f < AB or FEST <= f < AN - 4
    q = weich(f, HEBT, OBEN)                            # so hoch hebt der Rüssel die Maus
    my = 13 - round(6 * q)
    # der alte Mond flackert, wird herausgeschraubt und geht unter
    if f < WEG:
        flackert = (f // 3) % 7 in (1, 4) or (f // 11) % 3 == 2
        y = PLATZ[1] + round(1.0 * weich(f, OBEN + 20, AB)) + 14 * weich(f, SINKT, WEG)
        kugel(bild, PLATZ[0], y, GRAU if flackert or f >= AB else GRAU_H, FLECK, 0.45 * max(0, min(f, AB) - OBEN - 2))
        bild.rechteck(0, 14, 64, 1, SCHNEE)
        bild.rechteck(0, 15, 64, 1, SCHATTEN)
    # der neue schwebt aus dem Karton herüber
    if f >= KARTON:
        p = weich(f, SCHWEBT, DA)
        x = KISTE + (PLATZ[0] - KISTE) * weich(p, 0.2, 1)
        y = 14 - 4 * weich(f, KARTON, SCHWEBT) - 4 * p
        w = 0.45 * (f - FEST) if FEST <= f < AN - 4 else 0
        if an:
            mond(bild, PLATZ[0], PLATZ[1], 4.3, f, farbe=HELL, dunkel=HELL, zu_=froh and (f // 9) % 4 == 3)
        else:
            kugel(bild, x, y if f < DA else PLATZ[1] + (1 if f < FEST + 14 else 0), MATT, (150, 146, 140), w)
        if f < SCHWEBT + 8:                             # der Schnee liegt davor
            bild.rechteck(0, 14, 64, 1, SCHNEE)
            bild.rechteck(0, 15, 64, 1, SCHATTEN)
    # der Karton
    auf = f >= KARTON
    bild.rechteck(KISTE - 5, 9, 11, 5, (222, 142, 78))
    bild.rechteck(KISTE - 1, 11, 3, 2, (255, 232, 110))
    if not auf:
        bild.rechteck(KISTE - 6, 8, 13, 2, (255, 190, 120))
    else:                                               # die Klappen stehen offen
        for s in (-1, 1):
            for k in range(3):
                bild.setze(KISTE + s * (6 + k), 8 - k // 2, (255, 190, 120))
    # Elefant und Maus
    ruettelt = (f // 3) % 2 if schraubt else 0
    ruessel = [(0, 0), (3, 3), (7, min(5, my - 5.6)), (9, min(5, my - 5.6))] if q > 0 else [(0, 0), (1, 3), (2, 5)]
    elefant(bild, EX, 13, f, ruessel, froh=froh)
    maus(bild, MX + (1 if schraubt else 0), my - (huepft(f, 1, 8) if froh else ruettelt), f, zu_=froh and (f // 9) % 2)
    # ohne Mond ist es dunkel
    if AB <= f < AN + 6:
        daemmer(bild, 0.3 * weich(f, AB, AB + 4) * (1 - weich(f, AN, AN + 5)))
    if an:
        for k in range(12):                             # er strahlt
            w = k * math.pi / 6
            if (f // 6 + k) % 2:
                bild.setze(PLATZ[0] + 6.4 * math.cos(w), PLATZ[1] + 6.4 * math.sin(w), (255, 240, 170))
        for t, x, y, c in ((AN + 14, 47, 4, ((255, 235, 240), (255, 70, 110))), (AN + 44, 47, 4, ((225, 250, 255), (80, 190, 255)))):
            strahlen(bild, f, t, x, y, c, r=3.6, grund=NACHT, dauer=26)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)

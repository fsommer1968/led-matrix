"""Lauter Pakete liegen verstreut herum, und der Wichtel ist zu müde zum Tragen, da spielt er auf der Flöte, ein Paket nach dem anderen bekommt Beine und hüpft im Takt in den großen Sack. Zuletzt tanzt auch der Kater herbei und schaut selig oben heraus."""
import math

from szene import szene
from _beiwerk import herz, tropfen
from _buehne import huepft, weich
from _figurinen import WICHTEL, WICHTELF, paket
from _form import mal
from _raffen import gerafft
from _requisiten import katerkopf
from _stell import stell, zimmer, zu
from _zutaten import ORANGE, notenflug

NAME = "paketpfeifer"
TITEL = "Der Paketpfeifer"
MODELL = "Opus 5.6"

WAND = (24, 66, 100)
STOFF, STOFF_D, SCHNUR = (212, 140, 74), (166, 98, 48), (255, 215, 80)
SX, WX = 41, 58                                         # Sack und Wichtel
# Ort, Breite, Höhe, Farbe, Band, Bild, in dem es Beine bekommt
PAKETE = ((27, 7, 5, (235, 50, 70), (255, 220, 90), 46), (17, 6, 7, (70, 140, 255), (255, 255, 255), 74),
          (5, 8, 6, (60, 195, 95), (255, 120, 170), 102))
SPIELT, KATER, DRIN, ENDE = 34, 142, 186, 254
LANG = 34                                               # so lange braucht jedes bis in den Sack
FARBEN = ((255, 235, 120), (150, 225, 255), (255, 150, 200))


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)


def sack(bild, n, wackelt):
    """n = wie viele schon darin sind; er wird mit jedem dicker. Liefert die Zeile des Randes."""
    b, h = 11 + 2 * n, 6 + (n + 1) // 2 + (1 if wackelt else 0)
    x = SX - b // 2
    for k in range(h):
        e = 1 if k in (0, h - 1) else 0
        bild.rechteck(x + e, 13 - k, b - 2 * e, 1, STOFF)
    bild.rechteck(x + 1, 13, b - 2, 1, STOFF_D)
    bild.rechteck(SX - 4, 13 - h, 9, 1, SCHNUR)
    bild.rechteck(SX - 5, 12 - h, 11, 1, STOFF)
    for dx, dy in ((-3, 3), (2, 2)):
        bild.rechteck(SX + dx, 13 - dy, 2, 2, STOFF_D)
    return 12 - h


def lebt(bild, x, y, b, h, farbe, band, f, wach):
    if not wach:
        paket(bild, x, y, b, h, farbe, band)
        return
    paket(bild, x, y - 2, b, h, farbe, band)
    s = (f // 4) % 2
    for k, dx in enumerate((-2, 1)):
        bild.rechteck(round(x) + dx, round(y) - 1, 1, 2 if k == s else 1, (255, 235, 200))
    for dx in (-2, 1):                                  # Augen
        bild.setze(round(x) + dx + 1, round(y) - h + 1, (20, 14, 40))


def extra(bild, f, leer):
    n = sum(f >= p[5] + LANG for p in PAKETE)
    letzte = max([p[5] + LANG for p in PAKETE if f >= p[5] + LANG] + ([DRIN] if f >= DRIN else []), default=-99)
    if f >= DRIN:
        n = 4
    # erst was noch hineinhüpft, dann der Sack davor
    for x0, b, h, farbe, band, t in PAKETE:
        u = f - t
        if u >= LANG:
            continue
        if u < 0:
            w = (f // 3) % 2 if u > -10 else 0
            lebt(bild, x0 + w, 13, b, h, farbe, band, f, False)
            continue
        rand = SX - 6 - n - b // 2 - 1
        if u < LANG - 14:
            p = u / (LANG - 14)
            x, y = x0 + (rand - x0) * p, 13 - round(2.4 * abs(math.sin(u * math.pi / 7)))
        else:                                           # der letzte Satz geht hinein
            p = (u - LANG + 14) / 14
            x = rand + (SX - rand) * min(1, p * 1.25)
            y = 13 - 8.5 * math.sin(min(1, p * 1.25) * math.pi / 2) + (10 * (p - 0.7) / 0.3 if p > 0.7 else 0)
        lebt(bild, x, y, b, h, farbe, band, f, True)
    if KATER <= f < DRIN:                               # auch der Kater tanzt herbei
        u = f - KATER
        if f < DRIN - 14:
            x = -7 + 32 * u / (DRIN - 14 - KATER)
            stell(bild, "kater", x, 13 - huepft(f, 2, 7), "geht", f // 4, farben=ORANGE)
        else:
            p = (f - DRIN + 14) / 14
            stell(bild, "kater", 25 + 15 * min(1, p * 1.2), 13 - 9 * math.sin(min(1, p * 1.3) * math.pi / 2) + (9 * (p - 0.75) / 0.25 if p > 0.75 else 0), "springt", 0, farben=ORANGE)
    if f >= DRIN + 6:
        hoch = round(5 * (1 - weich(f, DRIN + 6, DRIN + 14)))
        katerkopf(bild, SX + 0.5, 5 + hoch - huepft(f, 1, 9), 1, zu_=f >= DRIN + 16 and (f // 12) % 2)
        sack(bild, 4, False)
    else:
        sack(bild, n, 0 <= f - letzte < 5)
    # der Wichtel
    muede = f < SPIELT
    z = list(WICHTEL)
    if muede and (f // 8) % 3 or zu(f, 50, 12) or not muede and (f // 14) % 2:
        z[3] = ".hhhh."
    if not muede:
        z[5], z[6], z[7] = ".wwwww", "gggggh", ".gggg."
    y = 13 - (0 if muede else huepft(f, 1, 9))
    mal(bild, WX, y, z, WICHTELF, links=True)
    if muede:
        tropfen(bild, f, 61, 5)
    else:                                               # die Flöte
        bild.rechteck(WX - 7, y - 3, 5, 1, (255, 225, 120))
        bild.setze(WX - 7, y - 3, (200, 140, 50))
        k = (f - SPIELT) // 22                          # eine Note nach der anderen steigt auf
        notenflug(bild, (f - SPIELT) % 22 / 20, 50, 5, 53, FARBEN[k % 3], 5)
    if f >= DRIN + 20:
        herz(bild, SX - 9, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 232)

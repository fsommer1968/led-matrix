"""Das große Krokodil sperrt das Maul auf, und die Maus hüpft über seine Zähne wie über Klaviertasten, aus jedem Zahn steigt eine Note und wird zum bunten Funkenstern. Zum Schluss kichert das Krokodil, und die Maus purzelt auf seine Nase."""
import math

from szene import eff, szene
from _buehne import huepft, weich
from _figurinen import bogen
from _gestalten import maus
from _raffen import gerafft
from _strahlen import strahlen

NAME = "zahnklavier"
TITEL = "Das Zahnklavier"
MODELL = "Opus 5.6"

NACHT, SCHNEE, SCHATTEN = (12, 16, 66), (226, 234, 252), (128, 146, 208)
GRUEN, GRUEN_H, GRUEN_D, ZAHN, GAUMEN = (50, 180, 80), (120, 225, 110), (24, 110, 60), (255, 255, 250), (225, 80, 110)
FARBEN = ((255, 80, 100), (255, 160, 50), (255, 225, 70), (110, 235, 110), (90, 200, 255), (210, 120, 255))
ZX = tuple(9 + 6 * n for n in range(6))                 # linke Kante der sechs Zähne
NOTE = [".xx", ".x.", "xx.", "xx."]
GELENK = 47                                             # hier hängt der Oberkiefer
AUF, START, ENDE_T, KICHERT, ZU_, ENDE = 6, 34, 172, 176, 192, 254
# (Bild, Zahn): erst langsam eine Tonleiter, dann quer durcheinander
TOENE = ((36, 0), (50, 1), (64, 2), (78, 3), (92, 4), (106, 5), (118, 3), (128, 1), (137, 4), (146, 2), (155, 0), (164, 3))


def offen(f):
    """Wie weit ist das Maul offen (0 bis 1)?"""
    return weich(f, AUF, AUF + 18) * (1 - weich(f, ZU_, ZU_ + 12))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, NACHT)
        for x, y in ((3, 3), (28, 2), (61, 2)):
            b.setze(x, y, (140, 150, 210))
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)


def druck(f, n):
    """Ist Zahn n gerade gedrückt?"""
    return any(z == n and t <= f < t + 6 for t, z in TOENE)


def kroko(bild, f):
    p = offen(f)
    kichert = KICHERT <= f and f < ZU_ + 30 and (f // 3) % 2
    dy = 1 if kichert else 0
    # Rumpf und Hinterkopf rechts, mit Rückenzacken
    bild.rechteck(GELENK - 1, 7 + dy, 18, 7 - dy, GRUEN)
    bild.rechteck(GELENK + 2, 6 + dy, 15, 1, GRUEN)
    bild.rechteck(GELENK + 6, 12, 11, 2, GRUEN_H)
    for x in (56, 60):
        bild.rechteck(x, 4 + dy, 2, 2, GRUEN_D)
        bild.setze(x, 3 + dy, GRUEN_D)
    # Unterkiefer
    bild.rechteck(5, 12, GELENK - 4, 2, GRUEN)
    bild.rechteck(4, 12, 1, 1, GRUEN)
    bild.rechteck(6, 13, GELENK - 6, 1, GRUEN_H)
    if p > 0.3:
        bild.rechteck(6, 11, GELENK - 6, 1, GAUMEN)
    for n, x in enumerate(ZX):                          # die Zähne sind die Tasten
        unten = druck(f, n)
        if p > 0.3:
            hoch = 9 + (1 if unten else 0)
            bild.rechteck(x, hoch, 5, 12 - hoch, FARBEN[n] if unten else ZAHN)
    # Oberkiefer: klappt am Gelenk nach oben
    w = 1.05 * p
    for q in range(0, 43):                              # vom Gelenk bis zur Nase
        dick = 4 if q > 6 else 5
        if q > 36:
            dick = 5
        for d in range(dick):
            x = GELENK - q * math.cos(w) + d * math.sin(w)
            y = 11 + dy - q * math.sin(w) - d * math.cos(w)
            c = GRUEN if d else GAUMEN if p > 0.3 else GRUEN_D
            bild.setze(x, y, c)
            if p > 0.1 and d:
                bild.setze(x + 0.5, y, c)
    if p < 0.1:                                         # geschlossen: Nase und Zähne schauen heraus
        bild.rechteck(6, 6 + dy, 3, 1, GRUEN)
        bild.setze(7, 7 + dy, GRUEN_D)
        for x in range(8, GELENK - 4, 6):
            bild.rechteck(x, 11, 2, 2, ZAHN)
    # Auge
    ex, ey = GELENK + 1, 2 + dy
    bild.rechteck(ex, ey, 5, 5, GRUEN)
    if f >= KICHERT or f % 60 < 3:
        bild.rechteck(ex + 1, ey + 2, 3, 1, (10, 50, 30))
        if f >= KICHERT:
            bild.setze(ex, ey + 3, (10, 50, 30))
            bild.setze(ex + 4, ey + 3, (10, 50, 30))
    else:
        bild.rechteck(ex + 1, ey + 1, 3, 3, (255, 255, 255))
        blick = 1 if f < START else 0
        bild.rechteck(ex + 1, ey + 2 - (0 if blick else 0), 1, 2, (10, 10, 30))


def note(bild, x, y, farbe):
    bild.figur(round(x) - 1, round(y) - 2, NOTE, {"x": farbe})


def extra(bild, f, leer):
    kroko(bild, f)
    for k, (t, n) in enumerate(TOENE):                  # jede Note steigt auf und platzt
        u = f - t
        ziel = 4 + (n * 5 + k) % 3
        x = min(30, ZX[n] + 2) if n < 5 else 29
        if 2 <= u < 12:
            note(bild, x, 7 - (7 - ziel) * u / 12, FARBEN[n])
        strahlen(bild, f, t + 12, x, ziel, (FARBEN[n], FARBEN[n]), 4, NACHT, 18)
    # die Maus
    if f < START:
        p = weich(f, 12, START - 2)
        x, y = bogen(p, -6, 13, ZX[0] + 2, 8, 4)
        maus(bild, x, max(4, y), f)
    elif f < ENDE_T:
        k = max([i for i, (t, _) in enumerate(TOENE) if f >= t], default=-1)
        von = TOENE[k][1] if k >= 0 else 0
        nach = TOENE[k + 1][1] if k + 1 < len(TOENE) else von
        t0 = TOENE[k][0] + 5 if k >= 0 else START
        t1 = TOENE[k + 1][0] if k + 1 < len(TOENE) else ENDE_T
        p = min(1, max(0, (f - t0) / (t1 - t0)))
        x, y = bogen(p, ZX[von] + 2, 8, ZX[nach] + 2, 8, 2.4 if abs(nach - von) < 2 else 3.4)
        maus(bild, x, max(4, y) + (1 if druck(f, von) and p == 0 else 0), f, nach < von)
    elif f < ZU_:                                       # es kitzelt, sie wird durchgeschüttelt
        maus(bild, ZX[3] + 2 + (f // 2) % 2, 8 - (f // 3) % 2, f)
    else:                                               # und purzelt auf die Nase
        p = min(1, (f - ZU_) / 14)
        x, y = bogen(p, ZX[3] + 2, 8, 12, 7, 2)
        maus(bild, x, max(4, y) - (huepft(f, 2, 8) if p >= 1 else 0), f, p < 1)
    if f >= ZU_ + 14:
        for t, x, y, c in ((0, 25, 4, (4, 2)), (14, 38, 3, (0, 2)), (28, 25, 4, (5, 3))):
            strahlen(bild, f, ZU_ + 14 + t, x, y, (FARBEN[c[0]], FARBEN[c[1]]), 5, NACHT, 24)


bilder = gerafft(szene("kammer", [], [eff("ausruf", AUF + 14, 12, 40, 0), eff("herz", ZU_ + 34, 22, 5, 5)], ende=ENDE, hinten=hinten, extra=extra), 245)

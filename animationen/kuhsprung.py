"""Die Kuh nimmt Anlauf und will über den Mond springen, beim ersten Mal plumpst sie auf den Po, beim zweiten bumst sie an seine Nase. Da sinkt der Mond freundlich ein Stück tiefer, und um Mitternacht segelt sie in hohem Bogen über ihn hinweg."""
import math

from szene import eff, szene
from _buehne import draussen, rakete, scheibe, weich
from _form import mal
from _gestalten import wurf
from _stell import platzer, zu

NAME = "kuhsprung"
TITEL = "Die Kuh springt über den Mond"
MODELL = "Opus 5.6"

HIMMEL = (18, 28, 104)
MOND, MOND_D = (255, 232, 130), (225, 175, 70)
# Kuh, Blick nach rechts
KUH = [".........h.h.", "s.......wwww.", "swwkkwwwwkwk.", ".wwkkkwwwwppp", ".wwwwwwwwwppp", ".wkkwwkkww...", "..w.w..w.w..."]
SPRINGT = ["..........h.h", "s........wwww", ".swwkkwwwwkwk", "..wwkkkwwwppp", ".wwwwwwwwwppp", "ww.kkwwkkwww.", "w.........ww."]
SITZT = [".......h.h...", "......wwww...", "......wkwk...", "....wwwwppp..", "..wwkkwwppp..", ".swwkkkwww...", "swwwwwwwwww.."]
KC = {"w": (252, 252, 255), "k": (24, 20, 44), "h": (245, 215, 140), "p": (255, 160, 185), "s": (190, 200, 235)}
MX = 42                                                 # Mitte des Mondes
LAUF1, HOPP1, PO, ZURUECK, LAUF2, HOPP2, BUMS, RUTSCHT, SINKT, TIEF, LAUF3, HOPP3, LANDET, STEIGT, ENDE = 2, 22, 38, 54, 66, 74, 88, 98, 112, 134, 138, 152, 188, 196, 246


def mondhoehe(f):
    if f < SINKT:
        return 5
    if f < STEIGT:
        return 5 + 7.4 * weich(f, SINKT, TIEF)
    return 12.4 - 7.4 * weich(f, STEIGT, STEIGT + 24)


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for t, x, y, c in ((HOPP3 - 4, 10, 4, (255, 90, 130)), (HOPP3 + 12, 58, 4, (90, 220, 255)), (LANDET + 4, 12, 4, (255, 170, 70)), (LANDET + 26, 28, 4, (120, 240, 130))):
        rakete(bild, f, t - 12, x, y, c, 4)
    # der Mond
    y = mondhoehe(f)
    dx = (f // 2) % 2 if BUMS <= f < BUMS + 8 else 0
    scheibe(bild, MX + dx, y, 4.2, MOND)
    yy = round(y)
    for s in (-1, 1):                                   # Gesicht
        ax = MX + dx + s * 2 - (s > 0)
        if BUMS <= f < RUTSCHT or f >= STEIGT + 24 and (f // 10) % 2 or zu(f, 54, 10):
            bild.rechteck(ax, yy - 1, 2, 1, (120, 70, 40))
        else:
            hoch = 2 if SINKT + 12 <= f < STEIGT else 1  # er schaut ihr nach oben entgegen
            bild.rechteck(ax + (1 if s < 0 else 0) - (1 if f < SINKT else 0), yy - hoch, 1, 2, (60, 34, 40))
    if BUMS <= f < RUTSCHT + 6:
        bild.rechteck(MX - 1, yy + 2, 2, 2, (180, 70, 70))
        bild.rechteck(MX - 3 + dx, yy, 2, 2, (255, 110, 100))       # die rote Nase
    else:
        bild.setze(MX - 1, yy + 1, MOND_D)
        bild.rechteck(MX - 2, yy + 2, 4, 1, (190, 80, 70))
    for b in (bild, leer):                              # der Schnee vorn verdeckt ihn, wenn er sinkt
        b.rechteck(0, 14, 64, 1, (225, 232, 250))
        b.rechteck(0, 15, 64, 1, (120, 136, 192))


def kuh(bild, f):
    def zeig(z, x, y, links=False):
        z = list(z)
        if zu(f, 50, 24):
            z = [r.replace("wkwk", "wwww") if n in (1, 2) else r for n, r in enumerate(z)]
        mal(bild, x, y, z, KC, links)
    trab = 1 if (f // 3) % 2 else 0
    if f < HOPP1:
        zeig(KUH, -8 + 26 * (f - LAUF1) / (HOPP1 - LAUF1) if f >= LAUF1 else -8, 13 - trab)
    elif f < PO:                                        # ein kleiner Hopser, plumps
        x, y = wurf((f - HOPP1) / (PO - HOPP1), 18, 13, 29, 13, 4)
        zeig(SPRINGT, x, y)
    elif f < ZURUECK:
        zeig(SITZT, 29, 13)
    elif f < LAUF2:
        zeig(KUH, 29 - 19 * weich(f, ZURUECK, LAUF2), 13 - trab, True)
    elif f < HOPP2:
        zeig(KUH, 10 + 9 * (f - LAUF2) / (HOPP2 - LAUF2), 13 - trab)
    elif f < BUMS:                                      # höher – aber genau auf die Nase
        p = (f - HOPP2) / (BUMS - HOPP2)
        zeig(SPRINGT, 19 + 13 * p, 13 - 5 * math.sin(p * math.pi / 2))
    elif f < RUTSCHT:
        zeig(SPRINGT, 31 - 2 * weich(f, BUMS, RUTSCHT), 8 + 5 * weich(f, BUMS + 2, RUTSCHT))
    elif f < SINKT + 4:
        zeig(SITZT, 28, 13)
    elif f < LAUF3:                                     # sie geht noch einmal zurück
        zeig(KUH, 28 - 22 * weich(f, SINKT + 4, LAUF3 - 6), 13 - trab, f < LAUF3 - 6)
    elif f < HOPP3:
        zeig(KUH, 6 + 12 * (f - LAUF3) / (HOPP3 - LAUF3), 13 - trab)
    elif f < LANDET:                                    # und hui
        p = (f - HOPP3) / (LANDET - HOPP3)
        y = 13 - 6.4 * math.sin(math.pi * p) ** 0.55
        zeig(SPRINGT, 18 + 38 * p, max(6.6, y))
    else:
        zeig(KUH, 56, 13 - round(2 * abs(math.sin((f - LANDET) * 0.22))), True)


def extra(bild, f, leer):
    kuh(bild, f)
    platzer(bild, f, PO, 28, 13, (255, 255, 255), 7, 9)
    platzer(bild, f, BUMS, 38, 5, (255, 170, 70), 6, 9)
    if HOPP3 + 2 <= f < LANDET + 4:                     # ein Schweif aus Sternchen
        for k in range(4):
            p = (f - 3 - 3 * k - HOPP3) / (LANDET - HOPP3)
            if 0 < p < 1:
                bild.setze(12 + 38 * p, 11 - 6.4 * math.sin(math.pi * p) ** 0.55 + (k % 2) * 2, (255, 240, 150))


bilder = szene("kammer", [], [eff("frage", PO + 4, 12, 19, 5), eff("herz", STEIGT + 22, 28, 32, 5)], ende=ENDE, hinten=hinten, extra=extra)

"""Der Topf auf dem Herd rumpelt, und die Maus setzt sich vorsichtshalber ein Sieb auf den Kopf. Da fliegt der Deckel davon, das Popcorn springt heraus, und jedes Korn platzt in der Luft auf wie ein kleines Feuerwerk."""
import math

from szene import eff, gestalt, szene
from _buehne import weich

NAME = "popcornfeuerwerk"
TITEL = "Das Popcornfeuerwerk"
MODELL = "Opus 5.6"

WAND, BODEN, KANTE = (36, 40, 104), (170, 110, 70), (210, 150, 100)
TOPF, TOPF_H, TOPF_D, HERD, PLATTE = (225, 50, 60), (255, 130, 130), (160, 25, 45), (120, 126, 160), (255, 130, 40)
SIEB, SIEB_H = (200, 206, 225), (120, 126, 165)
WEISSES, KARAMELL, MAIS = (255, 250, 230), (255, 205, 100), (255, 190, 0)
TX = 5                                                  # linke Kante des Topfs
MX = 50
RUMPELT, HELM, POP, ENDEPOP, SCHUESSEL, FRISST, ENDE = 12, 40, 66, 160, 190, 206, 240
# Start, Gipfel (x, y), Landeplatz
KOERNER = [(0, 27, 4, 25), (10, 38, 3, 36), (18, 20, 3, 28), (27, 46, 4, 42), (35, 31, 5, 31), (44, 56, 3, 45), (52, 24, 4, 24), (60, 41, 5, 39), (67, 33, 3, 34),
           (74, 49, 5, 43), (81, 27, 3, 27), (90, 37, 4, 37)]
PUFF = [".oo.", "ookw", "oooo", ".wo."]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, KANTE)
        b.rechteck(0, 15, 64, 1, BODEN)
        b.rechteck(TX - 3, 12, 20, 4, HERD)
        b.rechteck(TX - 1, 11, 16, 1, PLATTE)


def topf(bild, f):
    ruettelt = RUMPELT <= f < ENDEPOP and (f // 2) % 2
    x = TX + (1 if ruettelt and f % 12 < 8 else 0)
    bild.rechteck(x, 5, 14, 6, TOPF)
    bild.rechteck(x + 2, 6, 2, 4, TOPF_H)
    bild.rechteck(x, 10, 14, 1, TOPF_D)
    bild.rechteck(x - 2, 6, 2, 2, TOPF_D)
    bild.rechteck(x + 14, 6, 2, 2, TOPF_D)
    if f < POP:                                         # der Deckel klappert
        hoch = 1 if f >= RUMPELT and (f // 3) % 2 else 0
        if f > HELM and (f // 3) % 4 == 0:
            hoch = 2
        bild.rechteck(x - 1, 4 - hoch, 16, 1, TOPF_H)
        bild.rechteck(x + 6, 3 - hoch, 2, 1, KANTE)
        if hoch:
            bild.rechteck(x + 1, 5 - hoch, 12, hoch, KARAMELL if f > HELM else WAND)
    else:
        u = f - POP                                     # und fliegt davon
        if u < 12:
            bild.rechteck(x - 1 - u, 4 - u, 16, 1, TOPF_H)
        bild.rechteck(x + 1, 4, 12, 1, KARAMELL)


def popcorn(bild, x, y, farbe=WEISSES):
    bild.figur(round(x), round(y), PUFF, {"o": farbe, "w": KARAMELL, "k": KARAMELL})


def koerner(bild, f):
    for n, (t, gx, gy, zx) in enumerate(KOERNER):
        u = f - POP - t
        if u < 0:
            continue
        if u < 12:                                      # das Korn schießt hoch
            p = u / 12
            x = TX + 7 + (gx - TX - 7) * p
            y = 4 + (gy - 4) * p - 5 * math.sin(math.pi * p) * 0.4
            bild.rechteck(round(x), max(0, round(y)), 2, 2, MAIS)
        elif u < 26:                                    # und platzt wie ein Feuerwerk
            r = min(4, 1 + (u - 12) * 0.5)
            farbe = ((255, 130, 160), (255, 225, 90), (130, 230, 255), (160, 255, 150))[n % 4]
            for k in range(8):
                w = k * math.pi / 4 + n
                bild.setze(gx + r * math.cos(w), gy + r * math.sin(w), farbe if u < 21 else tuple(c // 2 for c in farbe))
            popcorn(bild, gx - 2, gy - 2)
        else:                                           # dann schaukelt es zu Boden
            p = min(1, (u - 26) / 16)
            x = gx - 2 + (zx - gx) * p + (1.5 * math.sin(u * 0.4) if p < 1 else 0)
            popcorn(bild, x, gy - 2 + (12 - gy - (2 if n > 8 and n % 2 else 0)) * p)


def maus(bild, f):
    z, c = gestalt("maus", "sitzt")
    x = MX
    if RUMPELT + 6 <= f < HELM and (f // 3) % 2:
        x += 1                                          # sie bibbert
    y = 6
    bild.figur(x, y, z, c, spiegeln=True)
    if f % 50 > 46:
        bild.setze(x + 2, y + 2, c["m"])
    if HELM - 14 <= f < SCHUESSEL:                      # das Sieb als Helm
        sy = round(-5 + 10 * weich(f, HELM - 14, HELM))
        if any(0 <= f - POP - t - 40 < 5 for t, *_ in KOERNER):
            sy += 1
        for k, (a, b) in enumerate(((3, 4), (1, 8), (0, 10))):
            bild.rechteck(x + a, sy - 1 + k, b, 1, SIEB)
        for a in (2, 5, 8):
            bild.setze(x + a, sy, SIEB_H)
        bild.rechteck(x + 10, sy + 1, 3, 1, SIEB_H)
    elif f >= SCHUESSEL:                                # umgedreht ist es eine Schüssel
        p = weich(f, SCHUESSEL, SCHUESSEL + 12)
        sx, sy = round(x - 8 * p), round(4 + 7 * p)
        bild.rechteck(sx - 1, sy, 10, 1, SIEB)
        bild.rechteck(sx, sy + 1, 8, 1, SIEB)
        bild.rechteck(sx + 2, sy + 2, 4, 1, SIEB)
        for a in (1, 4, 7):
            bild.setze(sx + a, sy + 1, SIEB_H)
        if p >= 1:
            for a in (0, 3, 6):
                bild.rechteck(sx + a, sy - 2, 2, 2, WEISSES)
                bild.setze(sx + a + 1, sy - 1, KARAMELL)
            if f >= FRISST and (f // 6) % 2:
                bild.rechteck(x - 2, y + 4, 2, 2, WEISSES)


def extra(bild, f, leer):
    topf(bild, f)
    koerner(bild, f)
    maus(bild, f)


bilder = szene("kammer", [], [eff("ausruf", RUMPELT + 4, 16, 47, 1), eff("herz", FRISST + 6, 24, 45, 4)], ende=ENDE, hinten=hinten, extra=extra)

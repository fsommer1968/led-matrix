"""Dem Christbaum fehlt der Stern, und Maus und Bär haben nur einen roten Apfel. Die Maus hüpft darauf, da springt er quer in zwei Hälften, und in jeder steckt ein kleiner Stern, der eine fliegt leuchtend auf die Spitze, und der andere bleibt für die beiden."""
from szene import szene
from _beiwerk import ausruf
from _buehne import scheibe, weich
from _figurinen import bogen
from _gestalten import huepft, maus
from _raffen import gerafft
from _sammelsurium import baerchen
from _setzkasten import grosser_stern, herzchen
from _spielkiste import BAUM, BAUMF
from _form import mal
from _stell import zimmer

NAME = "apfelstern"
TITEL = "Der Stern im Apfel"
MODELL = "Opus 5.6"

WAND = (40, 60, 150)
ROT, HELL, FLEISCH, KERN = (236, 36, 56), (255, 130, 140), (255, 250, 214), (236, 150, 20)
AX, BX = 29, 55                                         # Apfel und Christbaum
LAUF, SPRUNG, DRAUF, HOPS, AUF, LIEGT, FLUG, DA, ENDE = 40, 56, 66, 78, 92, 104, 128, 152, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (206, 128, 76), (134, 80, 60))


def baum(b, f, hell):
    mal(b, BX + 0.5, 13, BAUM[1:], BAUMF)
    for k, (dx, y, c) in enumerate(((-3, 12, (255, 70, 80)), (1, 12, (90, 190, 255)), (4, 11, (255, 215, 60)), (-2, 9, (255, 120, 220)), (2, 9, (255, 90, 60)), (-1, 6, (255, 215, 60)))):
        b.setze(BX + dx, y, c if hell and (f // 7 + k) % 3 else tuple(v * 2 // 3 for v in c))


def apfel(b, x, y, platt=0, blatt=True):
    """Ganzer Apfel mit Stiel und Blatt, 11 breit und 10 hoch."""
    z = [".rrr.rrr.", "rrrrrrrrr", "rhrrrrrrrr", "rhrrrrrrr", "rrrrrrrrr", "rrrrrrrrr", ".rrrrrrr.", "..rrrrr.."]
    z = [r[:9] for r in z]
    if platt:
        z = z[1:]
    mal(b, x + 0.5, y, z, {"r": ROT, "h": HELL})
    oben = y - len(z)
    b.rechteck(x, oben - 1, 1, 2, (176, 104, 70))
    if blatt:
        b.rechteck(x + 1, oben - 1, 2, 1, (90, 220, 90))


def haelfte(b, x, y, mit_stern=True):
    """Aufgeschnittene Apfelhälfte, 11 breit und 11 hoch, in der Mitte der Stern des Kerngehäuses."""
    x, y = round(x), round(y)
    scheibe(b, x, y, 5.3, ROT)
    scheibe(b, x, y, 4.3, FLEISCH)
    grosser_stern(b, x, y, KERN if mit_stern else (240, 224, 164))


def extra(bild, f, leer):
    hell = f >= DA
    baum(bild, f, hell)
    # der Apfel springt auf: zwei Hälften rollen auseinander
    if f < AUF:
        platt = DRAUF <= f < DRAUF + 4 or HOPS + 8 <= f < AUF
        if f >= HOPS + 8:
            bild_x = AX + (1 if (f // 2) % 2 else 0)
        else:
            bild_x = AX
        apfel(bild, bild_x, 13, platt, f < DRAUF - 4)
        if f >= HOPS + 8:                               # ein Riss läuft hindurch
            bild.rechteck(bild_x, 7, 1, 7, FLEISCH)
    else:
        q = weich(f, AUF, LIEGT)
        haelfte(bild, AX + 6 * q, 8, f < FLUG)
        haelfte(bild, AX - 6 * q, 8)
    # Maus und Bär
    froh = f >= DA + 4
    baerchen(bild, 5, 13 - (huepft(f, 1, 9) if froh else 0), f, froh=froh, staunt=AUF <= f < FLUG)
    if f < LAUF:
        maus(bild, 13, 13, f)
    elif f < SPRUNG:
        maus(bild, 13 + 5 * weich(f, LAUF, SPRUNG), 13, f)
    elif f < AUF:                                       # hinauf und noch einmal kräftig gehüpft
        if f < DRAUF:
            x, y = bogen((f - SPRUNG) / (DRAUF - SPRUNG), 18, 13, AX, 5, 1.5)
        elif f < HOPS:
            x, y = AX, 5
        else:
            x, y = bogen((f - HOPS) / 8, AX, 5, AX, 5, 1) if f < HOPS + 8 else (AX, 6)
        maus(bild, x, max(4, y), f)
    else:                                               # sie purzelt zurück zum Bären
        x, y = bogen((f - AUF) / 12, AX, 6, 13, 13, 1.5)
        maus(bild, x, y - (huepft(f, 2, 10) if froh else 0), f, zu_=froh and (f // 10) % 2 == 0)
    if f < FLUG and (f // 12) % 2:                      # hier fehlt etwas: gestrichelt blinkt der Platz für den Stern
        for dx, dy in ((0, -3), (-2, -2), (2, -2), (-3, 0), (3, 0), (-2, 2), (2, 2)):
            bild.setze(BX + dx, 3 + dy, (150, 170, 240))
    if AUF + 6 <= f < FLUG:
        ausruf(bild, 13, 1)
    # der Stern fliegt auf die Spitze
    if f >= FLUG:
        p = weich(f, FLUG, DA)
        x, y = bogen(p, AX + 6, 8, BX, 3, 1)
        y = max(3, y)
        if p < 1:
            for k in range(1, 4):
                x2, y2 = bogen(max(0, p - 0.12 * k), AX + 6, 8, BX, 3, 1)
                bild.setze(x2, max(3, y2) + 1, (255, 236, 150))
        grosser_stern(bild, x, y, (255, 214, 60), (255, 250, 200))
        if p >= 1:
            for k, (dx, dy) in enumerate(((-5, -1), (5, -1), (-5, 2), (5, 2))):
                if (f // 6 + k) % 2:
                    bild.setze(BX + dx, 3 + dy, (255, 236, 150))
    if f >= DA + 14:
        herzchen(bild, 9, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)

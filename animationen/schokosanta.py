"""Der Weihnachtsmann aus Schokolade steht zu nah am warmen Ofen, wird weich und neigt sich tiefer und tiefer zur Seite. Schnell schiebt ihn die Maus ans offene Fenster, wo es hereinschneit, da wird er wieder hart, mitten in einem schwungvollen Tanzschritt, und die Maus stellt sich genauso schief daneben."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _gestalten import MAUS, MF, maus
from _manege import funkeln, note
from _raffen import gerafft
from _requisiten import SANTA
from _stell import mischen, zimmer, zu

NAME = "schokosanta"
TITEL = "Der weiche Schokoladenmann"
MODELL = "Opus 5.6"

WAND = (120, 176, 232)
SCHOKO = {"r": (136, 64, 34), "w": (255, 236, 205), "h": (206, 134, 84), "k": (44, 14, 20), "n": (236, 170, 116), "y": (255, 205, 60)}
OFEN, OFEN_H = (56, 60, 104), (104, 112, 170)
FX, FY = 50, 1                                          # das Fenster
WEICH, SCHIEF, MAUS_, SCHIEBT, DA, HART, TANZT, ENDE = 30, 86, 72, 98, 138, 168, 184, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (190, 120, 70), (120, 70, 44))
    for b in (bild, leer):
        b.rechteck(1, 4, 11, 10, OFEN)                  # der Ofen
        b.rechteck(0, 4, 13, 1, OFEN_H)
        b.rechteck(5, 0, 3, 4, OFEN)
        b.rechteck(3, 7, 7, 5, (255, 120, 20))
        b.rechteck(FX - 1, FY - 1, 15, 9, (250, 250, 255))
        b.rechteck(FX, FY, 13, 7, (24, 40, 130))        # Nacht vor dem Fenster
    for k in range(3):                                  # die Glut flackert
        h = 2 + (f // 5 + k) % 3
        bild.rechteck(4 + 2 * k, 12 - h, 1, h, (255, 220, 80))
    if f < HART + 20:                                   # warme Luft
        for k in range(2):
            u = (f + 11 * k) % 22
            bild.setze(14 + u // 5, 8 - k * 3 + round(math.sin(u * 0.6)), (255, 200, 130))


def schoko(b, x, y, f, schief=0.0, tropft=0.0, kalt=0.0, bein=False, hand=False):
    """Schokoladenmann, spaltenweise geschert: oben wandert er am weitesten nach rechts."""
    n = len(SANTA)
    for r, z in enumerate(SANTA):
        hoch = n - 1 - r
        dx = round(schief * (hoch / (n - 1)) ** 1.5)
        dy = round(tropft * 2 * hoch / (n - 1))
        for c, q in enumerate(z):
            if q == ".":
                continue
            if r == n - 1 and bein and c > 4:
                continue
            farbe = SCHOKO[q]
            if q == "k" and r == 4 and zu(f, 50, 18):
                farbe = SCHOKO["h"]
            if kalt:
                farbe = mischen(farbe, (190, 220, 255), kalt)
            b.setze(round(x) - 4 + c + dx, y - hoch + dy, farbe)
    if bein:                                            # ein Bein schwungvoll zur Seite
        for q in range(4):
            b.rechteck(round(x) + 2 + q, y - 1 - q // 2, 1, 2, mischen(SCHOKO["r"], (190, 220, 255), kalt))
        b.rechteck(round(x) + 6, y - 4, 1, 3, mischen(SCHOKO["k"], (190, 220, 255), kalt))


def extra(bild, f, leer):
    if f < DA:
        schief = 6 * weich(f, WEICH, SCHIEF)
    else:
        schief = 6 - 2 * weich(f, DA, HART)
    tropft = weich(f, WEICH, SCHIEF) * (1 - weich(f, DA, HART))
    x = 19 + 19 * weich(f, SCHIEBT, DA)
    kalt = 0.0
    if DA <= f < HART + 14:
        kalt = 0.35 * min(1, (f - DA) / 14) * min(1, max(0, (HART + 14 - f) / 14))
    kalt = round(kalt * 8) / 8
    y = 13
    if f >= TANZT and (f // 10) % 2:                    # der steife Schokomann wippt im Takt
        y = 12
    schoko(bild, x, y, f, schief, tropft, kalt, bein=f >= DA)
    if WEICH + 8 <= f < DA:                             # Tropfen
        for k in range(2):
            u = (f + 9 * k) % 18
            if u < 9:
                bild.setze(round(x) + (3 if k else -2) + round(schief / 3), 8 + u * 0.7, SCHOKO["r"])
        bild.rechteck(round(x) - 3, 13, 7, 1, SCHOKO["r"])
    if WEICH + 14 <= f < SCHIEBT:
        ausruf(bild, 32, 1)
    # es schneit herein
    if f >= SCHIEBT:
        for k in range(7):
            u = (f + 13 * k) % 44
            bild.setze(FX + 12 - (k * 5) % 13 - u * 0.25, FY + u * 0.28 - 0.5, (255, 255, 255))
    else:
        for k in range(4):
            u = (f + 13 * k) % 44
            if u * 0.2 < 7:
                bild.setze(FX + 1 + (k * 4) % 12, FY + u * 0.2, (255, 255, 255))
        bild.rechteck(FX + 6, FY, 1, 7, (250, 250, 255))  # noch ist es zu
    # die Maus
    if f < MAUS_:
        return
    if f < SCHIEBT:
        p = weich(f, MAUS_, SCHIEBT)
        maus(bild, 64 - 32 * p, 13, f, links=True)
    elif f < DA:                                        # sie schiebt von hinten
        maus(bild, x - 8, 13, f, links=False)
    elif f < TANZT:
        maus(bild, x - 8, 13, f, zu_=f > HART)
    else:                                               # und stellt sich genauso schief daneben
        for r, z in enumerate(MAUS):
            for c, q in enumerate(z):
                if q != ".":
                    if q == "k" and zu(f, 44, 8):
                        q = "b"
                    bild.setze(round(x) - 11 + c + (4 - r) // 2, y - 4 + r, MF[q])
        bild.linie(round(x) - 6, y, round(x) - 5, y - 2, MF["b"])
        if (f // 16) % 2:
            note(bild, 18, 4 + (f // 5) % 2, (255, 60, 110))
        else:
            note(bild, 24, 2 + (f // 5) % 2, (140, 40, 200))
    if HART <= f < HART + 20:
        funkeln(bild, f, x + 1, 7, (255, 255, 255), 7)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

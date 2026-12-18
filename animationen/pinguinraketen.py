"""Kurz vor Mitternacht tauchen drei Pinguine nacheinander ins Eisloch und bleiben verschwunden, während die Glocke im Turm schlägt. Beim letzten Glockenschlag schießen sie zugleich wie Raketen aus dem Wasser in den Himmel, und genau über ihnen platzt das Feuerwerk."""
import math

from szene import blume, eff, szene
from _winterbild import winterhimmel

NAME = "pinguinraketen"
TITEL = "Pinguinraketen"
MODELL = "Opus 5.5"

WASSER, GLANZ, SPRITZER = (0, 40, 120), (90, 150, 230), (220, 235, 255)
TURM, DACH, GLOCKE, KLANG = (40, 46, 80), (70, 40, 90), (255, 190, 0), (150, 170, 255)
HUTE = [(255, 0, 160), (0, 200, 255), (120, 255, 80)]
PF = {"d": (30, 50, 150), "a": (255, 255, 255), "e": (255, 150, 0), "w": (225, 230, 250), "f": (255, 110, 0)}
PINGUIN = ["..H..", ".HHH.", ".ddd.", ".ddae", "ddww.", "ddww.", ".dww.", ".f.f."]
FLATTERT = ["..H..", ".HHH.", ".ddd.", "dddae", "ddww.", "ddww.", ".dww.", ".f.f."]
RAKETE = ["..H..", ".HHH.", ".ddd.", ".aea.", "dwwwd", "dwwwd", ".www.", ".f.f."]   # von vorn, Flügel angelegt
LOCH = (26, 39)                                     # Eisloch von x bis x
SCHLAEGE = [112, 126, 140, 154]                     # Glockenschläge; beim letzten geht es los
START = SCHLAEGE[-1]
OBEN, PLATZT, FALLEN, UNTEN = START + 16, START + 18, 196, 212
# Pinguine: (Startplatz, Absprung, Eintauchstelle, Auftauchstelle, Landeplatz)
PINGUINE = [(18, 34, 30, 28, 20), (12, 56, 32, 32, 44), (6, 78, 35, 36, 50)]
ZIEL = [20, 32, 44]                                 # dorthin fächern die Raketen aus


def turm(b, f):
    """Kirchturm rechts; die Glocke schwingt bei jedem Schlag."""
    for y in range(3):
        b.rechteck(59 - y, y, 2 * y + 2, 1, DACH)
    b.rechteck(56, 3, 9, 10, TURM)
    b.rechteck(58, 4, 5, 4, (4, 6, 30))
    u = min((f - s for s in SCHLAEGE if f >= s), default=99)
    s = (0, -1, 0, 1)[u // 3] if u < 12 else 0
    b.rechteck(59 + s, 5, 3, 2, GLOCKE)
    b.setze(60 + s, 7, GLOCKE)
    b.setze(60, 4, GLOCKE)
    if u < 10 and u % 4 < 2:                            # Klang
        for dy in (-1, 0, 1):
            b.setze(54, 6 + dy, KLANG)
        b.setze(52, 4, KLANG)
        b.setze(52, 8, KLANG)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        b.rechteck(LOCH[0] + 1, 13, LOCH[1] - LOCH[0] - 1, 1, WASSER)
        b.rechteck(LOCH[0], 14, LOCH[1] - LOCH[0] + 1, 1, WASSER)
        b.rechteck(LOCH[0] + 3, 15, LOCH[1] - LOCH[0] - 5, 1, WASSER)
        b.rechteck(LOCH[0] + 4 + (f // 20) % 3, 14, 2, 1, GLANZ)
        turm(b, f)


def pinguin(bild, x, fuss, farbe, zeilen, links=False, bis=13):
    """Pinguin mit Mitte x und Füßen auf Zeile fuss; was unter Zeile bis liegt, ist im Wasser verborgen."""
    farben = dict(PF, H=farbe)
    for dy, z in enumerate(zeilen):
        for dx, c in enumerate(z):
            py = fuss - 7 + dy
            if c != "." and py < bis:
                bild.setze(x - 2 + (4 - dx if links else dx), py, farben[c])


def spritzer(bild, f, t, x):
    u = f - t
    if 0 <= u < 10:
        for dx, h in ((-3, 2), (-2, 3), (2, 3), (3, 2)):
            bild.setze(x + dx * (1 + u // 5), 12 - h + u // 3, SPRITZER)


def extra(bild, f, leer):
    for t, x in ((10, 46), (26, 40), (184, 8)):          # in der Ferne schon ein paar Raketen
        blume(bild, f, t, x, 3, HUTE[t % 3], 2)
    for i, (heim, ab, ein, aus, land) in enumerate(PINGUINE):
        farbe = HUTE[i]
        if f < ab - 14:                                 # warten am Ufer, schauen zum Loch
            pinguin(bild, heim, 13, farbe, PINGUIN)
        elif f < ab:                                    # watscheln an den Rand
            p = (f - ab + 14) / 14
            x = round(heim + (LOCH[0] - 2 - heim) * p)
            pinguin(bild, x, 13 - (f // 3) % 2, farbe, PINGUIN)
        elif f < ab + 12:                               # Kopfsprung ins Loch
            p = (f - ab) / 12
            x = round(LOCH[0] - 2 + (ein - LOCH[0] + 2) * p)
            pinguin(bild, x, round(13 - 5 * math.sin(math.pi * p) + 9 * p * p), farbe, FLATTERT)
        elif f < START:                                 # unter Wasser: nur Bläschen
            if (f + i * 7) % 16 < 3:
                bild.setze(aus + (f // 16) % 2, 13, SPRITZER)
        elif f < OBEN:                                  # Raketenstart
            p = (f - START) / (OBEN - START)
            fuss = round(21 - 31 * p * p)
            x = round(aus + (ZIEL[i] - aus) * p * p)
            pinguin(bild, x, fuss, farbe, RAKETE)
            for k in range(1, 6):                       # Funkenschweif
                if (f + k) % 3:
                    bild.setze(x - round((ZIEL[i] - aus) * k / 14) + (k + f) % 3 - 1, fuss + k,
                               (255, 220, 80) if k < 3 else (255, 110, 0))
        elif FALLEN <= f < UNTEN:                       # plumpsen zurück aufs Eis
            p = (f - FALLEN) / (UNTEN - FALLEN)
            pinguin(bild, land, round(-1 + 14 * p * p), farbe, FLATTERT)
        elif f >= UNTEN:                                # jubeln
            hops = 1 if (f // 6 + i) % 2 else 0
            pinguin(bild, land, 13 - hops, farbe, FLATTERT if hops else PINGUIN, links=i > 0)
        if f >= START:
            spritzer(bild, f, START, aus)
        if ab + 10 <= f:
            spritzer(bild, f, ab + 10, ein)
    for i, x in enumerate(ZIEL):                        # genau über ihnen platzt das Feuerwerk
        blume(bild, f, PLATZT + i * 3, x, 4, HUTE[i], 4)


bilder = szene("kammer", [],
    [eff("konfetti", UNTEN, 30, 36, 0), eff("herz", UNTEN + 12, 26, 33, 4)],
    ende=240, hinten=hinten, extra=extra)

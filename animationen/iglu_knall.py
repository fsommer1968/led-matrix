"""Im Iglu feiern die Pinguine Silvester, und durch die Fugen zwischen den Schneeblöcken blinkt es bunt im Takt der Musik. Um Mitternacht fliegt die Kuppel mit einem Knall ab wie ein Sektkorken, die Pinguine springen jubelnd heraus, und am Ende plumpst die Kuppel genau wieder an ihren Platz."""
import math

from szene import blume, eff, szene
from _winterbild import winterhimmel

NAME = "iglu_knall"
TITEL = "Der Iglu-Korken"
MODELL = "Opus 5.5"

BLOCK, KANTE, FUGE, TUER = (150, 165, 210), (240, 245, 255), (70, 80, 130), (10, 10, 30)
PARTY = [(255, 0, 160), (0, 200, 255), (255, 210, 0), (0, 220, 90)]
MX, DECKEL = 32, 6                                  # Mitte des Iglus; Zeile der Fuge, an der die Kuppel abhebt
POP, OBEN, ZURUECK, SITZT = 124, 136, 200, 212
PF = {"d": (30, 50, 150), "a": (255, 255, 255), "e": (255, 150, 0), "w": (225, 230, 250), "f": (255, 110, 0)}
PINGUIN = ["..H..", ".HHH.", ".ddd.", ".ddae", "ddww.", "ddww.", ".dww.", ".f.f."]
FLATTERT = ["..H..", ".HHH.", ".ddd.", "dddae", "ddww.", "ddww.", ".dww.", ".f.f."]
# Pinguine: (Mitte innen, Sprung ab, Landung, Mitte draußen, Hutfarbe)
PINGUINE = [(28, 130, 144, 9, PARTY[0]), (36, 138, 152, 55, PARTY[1]), (32, 146, 162, 15, PARTY[2])]


def oben(x):
    d = (x - MX) / 13.5
    return round(12.5 - 9.5 * math.sqrt(1 - d * d)) if abs(d) < 1 else None


def fugen(x, y):
    """Liegt (x, y) auf einer Fuge zwischen den Schneeblöcken?"""
    if y in (DECKEL, 9):
        return True
    versatz = {0: 0, 1: 3, 2: 0}[0 if y < DECKEL else 1 if y < 9 else 2]
    return (x - MX + versatz) % 6 == 0


def kuppel(b, f, dx=0, dy=0, nur_deckel=False, ohne_deckel=False):
    licht = PARTY[(f // 6) % 4]
    for x in range(MX - 14, MX + 15):
        y0 = oben(x)
        if y0 is None:
            continue
        for y in range(y0, 13):
            deckel = y < DECKEL
            if (nur_deckel and not deckel) or (ohne_deckel and deckel):
                continue
            if y == y0:
                farbe = KANTE
            elif fugen(x, y):
                farbe = licht if (x + y + f // 6) % 3 else FUGE
            else:
                farbe = BLOCK
            if ohne_deckel and y == DECKEL:
                farbe = KANTE                       # offener Rand
            b.setze(x + dx, y + dy, farbe)
    if not nur_deckel:                              # Eingang rechts, drinnen buntes Licht
        b.rechteck(MX + 12, 10, 5, 3, BLOCK)
        b.rechteck(MX + 12, 9, 4, 1, KANTE)
        b.rechteck(MX + 14, 10, 3, 3, licht)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        offen = POP <= f < SITZT
        kuppel(b, f, ohne_deckel=offen)


def pinguin(bild, x, fuss, farbe, links, flattert, hinter=None):
    zeilen = FLATTERT if flattert else PINGUIN
    farben = dict(PF, H=farbe)
    for dy, z in enumerate(zeilen):
        for dx, c in enumerate(z):
            if c == ".":
                continue
            px, py = x - 2 + (4 - dx if links else dx), fuss - 7 + dy
            if hinter is None or py < hinter(px):
                bild.setze(px, py, farben[c])


def wand(x):
    """Oberkante der offenen Iglu-Wand: was darunter liegt, ist von der Wand verdeckt."""
    if abs(x - MX) <= 8:
        return DECKEL
    y = oben(x)
    return 99 if y is None else y


def extra(bild, f, leer):
    if POP <= f < SITZT:                            # die Kuppel fliegt wie ein Korken davon und kommt wieder
        if f < OBEN:
            p = (f - POP) / (OBEN - POP)
            kuppel(bild, f, dx=round(2 * p), dy=-round(12 * p * p) - 1, nur_deckel=True)
        elif f >= ZURUECK:
            p = (f - ZURUECK) / (SITZT - ZURUECK)
            kuppel(bild, f, dy=-round(10 * (1 - p * p)), nur_deckel=True)
    elif 96 <= f < POP:                             # der Deckel ruckelt immer heftiger
        if (f // (4 if f > 112 else 8)) % 2:
            for x in range(MX - 9, MX + 10):
                if oben(x) < DECKEL:                # Licht quillt durch den Spalt
                    bild.setze(x, DECKEL - 1, PARTY[(f // 3) % 4])
            kuppel(bild, f, dy=-1, nur_deckel=True)
    elif SITZT <= f < SITZT + 8:                    # Schnee stäubt beim Aufsetzen
        for k in (-1, 1):
            bild.setze(MX + k * (10 + (f - SITZT) // 2), DECKEL - 1 - (f - SITZT) // 4, KANTE)
    for t, x, y, farbe in ((150, 50, 2, PARTY[0]), (166, 12, 2, PARTY[1]), (182, 46, 2, PARTY[2]), (222, 22, 2, PARTY[3])):
        blume(bild, f, t, x, y, farbe, 3)
    for mitte, ab, landet, aussen, farbe in PINGUINE:
        links = aussen < MX
        if f < ab:                                  # feiern drinnen, schauen über den Rand
            hops = 1 if f >= POP and (f // 5) % 2 else 0
            if f >= POP:
                pinguin(bild, mitte, 12 - hops, farbe, links, hops, lambda x: DECKEL)
        elif f < landet:                            # Sprung über die Wand, anfangs noch hinter ihr
            p = (f - ab) / (landet - ab)
            x = mitte + (aussen - mitte) * p
            pinguin(bild, round(x), round(12 - 5 * math.sin(math.pi * p)), farbe, links, True,
                    wand if p < 0.5 else None)
        else:                                       # jubeln draußen
            hops = 1 if (f // 6 + mitte) % 2 else 0
            pinguin(bild, aussen, 13 - hops, farbe, not links if f >= ZURUECK + 2 else links, hops)


bilder = szene("kammer", [],
    [eff("note", 20, 18, 21, 2), eff("note", 44, 18, 43, 2), eff("note", 68, 18, 21, 2), eff("note", 88, 18, 43, 2),
     eff("stern", POP, 8, 25, 1), eff("stern", POP, 8, 39, 1), eff("konfetti", POP + 4, 40, 32, 0)],
    ende=240, hinten=hinten, extra=extra)

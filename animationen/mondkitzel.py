"""Der Astronaut hüpft über den großen Mond, und bei jedem Schritt muss der Mond kichern, denn das kitzelt, dann steckt er ihm auch noch eine Fahne direkt über die Nase. Der Mond holt tief Luft und niest, der Astronaut wirbelt hoch durch das Feuerwerk und landet weich auf seiner Nasenspitze."""
import math

from szene import szene
from _beiwerk import herz
from _buehne import scheibe, weich
from _form import mal
from _raffen import gerafft
from _strahlen import strahlen
from _werkbank import gedreht

NAME = "mondkitzel"
TITEL = "Der kitzlige Mond"
MODELL = "Opus 5.6"

ALL = (14, 14, 66)
MOND, KRATER, DUNKEL, BACKE = (255, 232, 140), (226, 188, 90), (50, 34, 70), (255, 170, 120)
MX, MY, R = 32, 27, 20.4                                # der Mond schaut unten herein
MANN = [".www.", "wbbbw", "wbbbw", ".www.", "wwrww", ".www.", ".w.w."]
MF = {"w": (240, 244, 255), "b": (60, 90, 200), "r": (255, 70, 90)}
SCHRITTE = (12, 32, 52, 72)                             # Beginn jedes Hüpfers
ZIELE = (18, 24, 30, 37)
FAHNE, HOLTLUFT, NIEST, LANDET, FEST, ENDE = 100, 116, 134, 188, 200, 254


def oben(x):
    """Oberste Mondzeile in Spalte x."""
    d = R * R - (x - MX) ** 2
    return MY - math.sqrt(d) if d > 0 else 16


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, ALL)
        for x, y in ((3, 9), (12, 2), (50, 2), (60, 11)):
            b.setze(x, y, (170, 176, 230))
    for n, (t, x, y) in enumerate(((NIEST + 10, 8, 5), (NIEST + 22, 54, 6), (NIEST + 36, 9, 8), (NIEST + 50, 56, 5), (NIEST + 66, 8, 5), (NIEST + 80, 55, 7), (NIEST + 94, 9, 6))):
        strahlen(bild, f, t, x, y, ((255, 250, 210), ((255, 90, 120), (110, 190, 255), (120, 235, 140), (225, 120, 255), (255, 200, 60))[n % 5]), 5, ALL, 26)


def extra(bild, f, leer):
    # wann er kichert
    kichert = any(t + 12 <= f < t + 20 for t in SCHRITTE) or FAHNE <= f < FAHNE + 8
    niest = NIEST <= f < NIEST + 10
    luft = HOLTLUFT <= f < NIEST
    dx = (f // 2) % 2 if kichert else 0
    dy = -round(weich(f, HOLTLUFT, NIEST - 2)) + (2 if NIEST <= f < NIEST + 5 else 1 if NIEST + 5 <= f < NIEST + 9 else 0)
    if f >= NIEST:
        dy += 1 if f < NIEST + 5 else 0
    cx, cy = MX + dx, MY + dy
    scheibe(bild, cx, cy, R, MOND)
    for x, y, b in ((-14, -12, 2), (12, -14, 2), (-3, -19, 2)):
        bild.rechteck(cx + x, cy + y, b, 1, KRATER)
    # Gesicht
    ey = cy - 17
    froh = f >= FEST
    if niest or luft and f > NIEST - 8:
        for s in (-1, 1):
            bild.rechteck(cx + 6 * s - 1, ey + 1, 3, 1, DUNKEL)
    elif kichert or froh and (f // 11) % 2:
        for s in (-1, 1):
            bild.setze(cx + 6 * s - 1, ey + 1, DUNKEL)
            bild.setze(cx + 6 * s, ey, DUNKEL)
            bild.setze(cx + 6 * s + 1, ey + 1, DUNKEL)
    else:
        for s in (-1, 1):
            hoch = 1 if FAHNE + 8 <= f < HOLTLUFT or f >= LANDET else 0      # er schielt hinauf
            bild.rechteck(cx + 6 * s, ey - hoch, 2, 2, DUNKEL)
    bild.rechteck(cx - 1, ey + 1, 3, 2, BACKE)          # die Nase
    if luft or niest:
        g = 3 if niest else 1 + round(weich(f, HOLTLUFT, NIEST))
        bild.rechteck(cx - g // 2 - 1, ey + 4, g + 2, 2, DUNKEL)
    elif kichert or froh:
        bild.rechteck(cx - 3, ey + 4, 7, 1, DUNKEL)
        bild.rechteck(cx - 2, ey + 5, 5, 1, (230, 80, 100))
    else:
        bild.rechteck(cx - 2, ey + 4, 5, 1, DUNKEL)
    for s in (-1, 1):
        bild.rechteck(cx + 10 * s - 1, ey + 3, 2, 1, BACKE)
    # die Fahne steckt über der Nase
    if FAHNE <= f < NIEST + 2 and f >= FAHNE:
        fx, fy = MX + dx, round(oben(MX)) + dy
        bild.rechteck(fx, fy - 5, 1, 6, (225, 230, 250))
        bild.rechteck(fx + 1, fy - 5, 4, 2, (255, 60, 90))
        bild.setze(fx + 4, fy - 5 + (f // 5) % 2, (255, 255, 255))
    # der Astronaut
    if f < NIEST:
        x, y = 13, None
        for k, (t, z) in enumerate(zip(SCHRITTE, ZIELE)):
            von = ZIELE[k - 1] if k else 13
            if f >= t:
                p = min(1, (f - t) / 13)
                x = von + (z - von) * p
                y = oben(x) - 1 - 4 * 2.4 * p * (1 - p)
        if y is None:
            y = oben(x) - 1 - 9 * (1 - weich(f, 0, 10))
        if f >= FAHNE - 8:                              # er bückt sich zur Fahne und tritt zurück
            x = 37 + 3 * weich(f, FAHNE + 4, FAHNE + 12)
            y = oben(x) - 1
        if x < 37 and y < 6:
            y = max(6, y)
        zittern = (f // 2) % 2 if luft and f > NIEST - 10 else 0
        mal(bild, round(x) + 0.5 + zittern, max(6, round(y) + dy), MANN, MF, links=False)
        if FAHNE - 14 <= f < FAHNE:                     # die Fahne in der Hand
            bild.rechteck(round(x) - 3, max(1, round(y) - 6), 1, 6, (225, 230, 250))
            bild.rechteck(round(x) - 6, max(1, round(y) - 6), 3, 2, (255, 60, 90))
    elif f < LANDET:                                    # er wirbelt in großem Bogen durchs Feuerwerk
        p = (f - NIEST) / (LANDET - NIEST)
        w = p * 2 * math.pi
        x = 39 - 7 * p + 17 * math.sin(w)
        gedreht(bild, x, 4, MANN, MF, p * 6 * math.pi)
        for k in range(3):                              # die Fahne fliegt davon
            if f < NIEST + 24:
                q = (f - NIEST) / 24
                bild.rechteck(round(30 - 34 * q), round(4 - 2 * q), 3, 2, (255, 60, 90))
    else:
        mal(bild, MX + 0.5, 6 + (1 if f < LANDET + 4 else 0), MANN, MF)
    if NIEST <= f < NIEST + 12:                         # Hatschi
        u = f - NIEST
        for s in (-1, 1):
            for k in range(3):
                scheibe(bild, MX + s * (4 + u * (0.8 + 0.4 * k)), 7 - k * 2 - u * 0.2, 1 if u < 7 else 0.4, (225, 235, 255))
    if f > FEST + 4:
        herz(bild, 43, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 214)

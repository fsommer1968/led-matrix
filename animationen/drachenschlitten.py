"""Der Wind packt den Papierdrachen des Kindes und zieht es auf dem Schlitten quer über das Schneefeld, immer schneller. Erst als der Drache in einer Tanne hängen bleibt, rutscht der Schlitten sanft in einen Schneehaufen und bleibt stecken."""
import math

from szene import P, R, L, eff, fig, gestalt, szene
from _winterbild import winterhimmel

NAME = "drachenschlitten"
TITEL = "Vom Drachen gezogen"
MODELL = "Opus 5.5"

WIND, ZIEHT, FANG, BREMS = 26, 44, 156, 18          # Böe, Schlitten rollt an, Drache hängt fest, Bremsweg (Bilder)
TEMPO, VOR = 1.3, 26                                # Höchsttempo (Spalten je Bild), Vorsprung des Drachen
SCHNEE, KANTE = (200, 215, 240), (240, 245, 255)
TANNE, STAMM, KLEIN = (0, 105, 40), (45, 18, 0), (0, 80, 45)
SCHNUR, STRICH = (70, 70, 95), (235, 240, 255)
DRACHE = {"r": (255, 0, 30), "y": (255, 210, 0)}
FORM = ["..r..", ".ryr.", "ryyyr", ".ryr.", "..r.."]


def weg():
    """Weltposition des Schlittens je Bild: anfahren, sausen, im Schneehaufen sanft auslaufen."""
    x, v, liste = 4.0, 0.0, []
    for f in range(241):
        if ZIEHT <= f < FANG:
            v = TEMPO * min(1, (f - ZIEHT) / 90)
        elif f >= FANG:
            v = max(0, TEMPO * (1 - (f - FANG) / BREMS))
        x += v
        liste.append((x, v))
    return liste


WEG = weg()
ENDE = WEG[-1][0]
BAUM = WEG[FANG][0] + VOR + 2                       # Mitte der Tanne in der Welt
KAMERA_ENDE = ENDE - 22


def kamera(f):
    return min(max(0, WEG[f][0] - 12), KAMERA_ENDE)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)


def drache(bild, x, y, f):
    bild.figur(x, y, FORM, DRACHE)
    for k in range(1, 4):                               # flatternder Schwanz mit Schleifen
        bild.setze(x + 2 - k, y + 4 + k + (1 if (f // 3 + k) % 2 else 0), DRACHE["ry"[k % 2]])


def extra(bild, f, leer):
    c = round(kamera(f))
    for wx in range(10, round(BAUM) + 60, 23):          # kleine Tannen in der Ferne ziehen vorbei
        x = wx - c
        if -3 < x < 64 and not ENDE - 4 < wx < BAUM + 8:
            bild.rechteck(x, 10, 3, 3, KLEIN)
            bild.setze(x + 1, 9, KLEIN)
            bild.setze(x + 1, 8, KANTE)
    bx = round(BAUM) - c                                # die große Tanne
    if bx < 70:
        for y in range(2, 12):
            h = (y - 2) // 2
            bild.rechteck(bx - h, y, 2 * h + 1, 1, TANNE)
            if y % 2 == 1:
                bild.setze(bx - h, y, KANTE)
                bild.setze(bx + h, y, KANTE)
        bild.rechteck(bx, 12, 1, 2, STAMM)
    sx, v = WEG[f]
    sx = round(sx) - c
    if f < WIND:                                        # Drache schwebt, dann reißt die Böe ihn nach vorn
        dx, dy = 13, 3
    else:
        p = min(1, (f - WIND) / 24)
        dx, dy = 13 + (VOR - 13) * p, 3 - 2 * p
    dy += round(math.sin(f / 5))
    if f >= FANG:                                       # hängt in der Tannenspitze
        kx, ky = bx - 2, 0
    else:
        kx, ky = sx + round(dx), max(0, round(dy))
    bild.linie(sx + 6, 5, kx, ky + 2, SCHNUR)
    jubel = f >= 196 and (f // 6) % 2
    zeilen, farben = gestalt("kind_rot", "jubelt" if jubel else "winkt")
    bild.figur(sx + 2, 4, zeilen[:6], farben)
    bild.figur(sx, 8, *gestalt("schlitten"))
    drache(bild, kx, ky, f)
    if v > 0.5:                                         # Fahrtwind und Schneestaub hinter dem Schlitten
        for k in range(3):
            if (f + k) % 3:
                bild.setze(sx - 1 - k * 2 - (f % 2), 12 - k % 2, STRICH)
        if v > 0.9:
            bild.rechteck(sx - 7 - (f % 3), 9, 3, 1, STRICH)
    hx = round(ENDE) + 8 - c                            # Schneehaufen vor der Tanne
    if hx < 64:
        for x in range(hx, hx + 9):
            h = 3 - abs(x - hx - 4) // 2
            if h > 0:
                bild.rechteck(x, 13 - h, 1, h, SCHNEE)
                bild.setze(x, 13 - h, KANTE)
        u = f - FANG - BREMS + 6
        if 0 <= u < 12:                                 # Schnee stiebt auf
            for k in range(4):
                bild.setze(hx + 1 + k * 2, 9 - u // 3 - k % 2, KANTE)
    if WIND <= f < WIND + 30:                           # Windstriche
        for k, y in enumerate((2, 5, 8)):
            x = (f - WIND) * 3 - k * 9
            if 0 <= x < 60:
                bild.rechteck(x, y, 4, 1, STRICH)


bilder = szene("kammer", [],
    [eff("ausruf", FANG - 2, 12, 46, 0), eff("frage", FANG + BREMS - 2, 16, 26, 0), eff("herz", 200, 28, 18, 3)],
    ende=240, extra=extra, hinten=hinten)

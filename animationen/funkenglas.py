"""Das Kind fängt die letzten Funken des Feuerwerks in einem Einmachglas und schraubt schnell den Deckel zu. Zu Hause leuchtet das Glas die ganze Nacht neben seinem Bett weiter."""
import math

from basis import mischen
from szene import blume, eff, gestalt, schnarchen, szene
from _buehne import NACHT, SCHATTEN, SCHNEE
from _pfad import pfad

NAME = "funkenglas"
TITEL = "Das Funkenglas"
MODELL = "Opus 5.6"

GLAS, DECKEL, WEISS = (120, 160, 215), (255, 170, 0), (255, 255, 255)
KIND, KF = {h: gestalt("kind_pink", h)[0] for h in ("steht", "geht", "jubelt")}, gestalt("kind_pink")[1]
SCHRITT = gestalt("kind_pink", "geht", 1)[0]
FARBEN = ((255, 60, 80), (255, 210, 0), (80, 200, 255), (90, 240, 110), (255, 90, 220))
# hier fällt jeder Funke ins Glas: Bild, Ort, Farbe
FAENGE = ((52, 24), (70, 44), (90, 16), (109, 36), (126, 54))
WAND, HOLZ, DECKE, KISSEN, HAAR, HAUT = (20, 16, 52), (150, 80, 24), (40, 110, 230), (235, 238, 255), (130, 66, 20), (238, 190, 156)
ZU, GEHT, DUNKEL, HELL, ENDE = 134, 144, 164, 174, 250


def draussen_oder_drinnen(b, f):
    if f < DUNKEL:
        b.rechteck(0, 0, 64, 14, NACHT)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
    else:
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 2, (60, 32, 20))


def hinten(bild, f, leer):
    for b in (bild, leer):
        draussen_oder_drinnen(b, f)
    if f < DUNKEL:                                      # die letzten drei Raketen
        for t, x, y, farbe in ((10, 14, 5, FARBEN[0]), (20, 44, 4, FARBEN[2]), (32, 29, 4, FARBEN[1])):
            blume(bild, f, t, x, y, farbe, 5)


def glas(bild, x, y, n, f, zu=False):
    """Einmachglas, 7 breit und 7 hoch, linke obere Ecke; n Funken tanzen darin."""
    bild.rechteck(x, y + 1, 7, 6, GLAS)
    bild.rechteck(x + 1, y + 1, 5, 5, (16, 24, 74))
    if zu:
        bild.rechteck(x, y, 7, 1, DECKEL)
    else:
        bild.setze(x, y, GLAS)
        bild.setze(x + 6, y, GLAS)
    for k in range(n):
        w = f * 0.09 * (1 if k % 2 else -1) + k * 1.9
        fx, fy = x + 3 + round(1.9 * math.cos(w)), y + 3.5 + round(1.7 * math.sin(w * 1.3))
        bild.setze(fx, fy, WEISS if (f // 3 + k) % 5 == 0 else FARBEN[k])


def funken(bild, f):
    """Die Funken schaukeln langsam herab, einer nach dem anderen."""
    for k, (t, x) in enumerate(FAENGE):
        u = t - f
        if 0 < u < 46:
            fx, fy = round(x + 3.4 * math.sin(u * 0.17)), round(7 - u * 0.2)
            bild.rechteck(fx, fy, 2, 2, FARBEN[k])
            bild.setze(fx + (f // 3) % 2, fy, WEISS)


def kind(bild, f):
    """Es hält das Glas vor sich, schaut hinauf und läuft unter jeden Funken."""
    weg = [(0, 30, 0), (36, 30, 0)] + [p for t, x in FAENGE for p in ((t - 4, x - 6, 0), (t + 3, x - 6, 0))] + [(GEHT, 42, 0), (DUNKEL - 4, 52, 0)]
    x = pfad(f, weg)[0]
    laeuft = abs(pfad(f + 2, weg)[0] - x) > 0.5
    n = sum(f >= t for t, _ in FAENGE)
    hopp = 1 if any(t <= f < t + 5 for t, _ in FAENGE) else 0
    x = round(x)
    z = KIND["jubelt"] if ZU + 2 <= f < GEHT else SCHRITT if laeuft and (f // 3) % 2 else KIND["geht"]
    bild.figur(x - 3, 6 - hopp, z, KF)
    glas(bild, x + 3, 7 - hopp, n, f, zu=f >= ZU)
    if ZU - 8 <= f < ZU:                                # und schnell den Deckel darauf
        bild.rechteck(x + 3, 7 - (ZU - f) // 2, 7, 1, DECKEL)


def stube(bild, f):
    """Nachts: links das Bett, rechts auf dem Nachttisch das leuchtende Glas."""
    puls = 0.5 + 0.5 * math.sin((f - DUNKEL) * 0.12)
    farbe = FARBEN[(f // 20) % 5]
    for r, stark in ((10, 0.22), (8, 0.36)):            # der bunte Schein an der Wand
        rr = r + puls
        for y in range(0, 14):
            for x in range(32, 64):
                if math.hypot((x - 46.5) * 0.8, y - 5) <= rr:
                    bild.setze(x, y, mischen(WAND, farbe, stark))
    bild.rechteck(40, 10, 14, 1, HOLZ)
    bild.rechteck(41, 11, 2, 3, HOLZ)
    bild.rechteck(51, 11, 2, 3, HOLZ)
    glas(bild, 43, 3, 5, f, zu=True)
    # das Bett
    atmet = 1 if (f // 16) % 2 else 0
    bild.rechteck(1, 4, 2, 10, HOLZ)
    bild.rechteck(34, 8, 2, 6, HOLZ)
    bild.rechteck(3, 11, 31, 2, KISSEN)
    bild.rechteck(4, 8, 8, 3, KISSEN)
    bild.rechteck(12, 8 - atmet, 21, 4 + atmet, DECKE)
    bild.rechteck(12, 8 - atmet, 2, 4 + atmet, WEISS)
    bild.rechteck(6, 5, 6, 5, HAUT)
    bild.rechteck(5, 4, 6, 2, HAAR)
    bild.rechteck(5, 5, 2, 4, HAAR)
    bild.rechteck(9, 7, 2, 1, (40, 20, 20))
    bild.setze(11, 9, (200, 60, 70))
    schnarchen(bild, f, 14, 2, (170, 180, 250))


def extra(bild, f, leer):
    if f < DUNKEL:
        funken(bild, f)
        kind(bild, f)
    else:
        stube(bild, f)
    if DUNKEL - 12 <= f < HELL + 4:                     # das Bild schließt sich um das Glas und geht am Bett wieder auf
        if f < DUNKEL:
            r, cx, cy = (DUNKEL - f - 2) * 3.2, 42 + 10 * min(1, (f - GEHT) / (DUNKEL - 4 - GEHT)) + 6, 10
        else:
            r, cx, cy = (f - DUNKEL) * 5, 46, 6
        for y in range(16):
            for x in range(64):
                if math.hypot(x - min(cx, 58), y - cy) > r:
                    bild.px[y][x] = (0, 0, 0)


bilder = szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra)

"""Links im Tal steht ein roter Glockenturm und rechts ein blauer, und sie können nicht zueinander. Da läutet der linke, und eine Note fliegt hinüber, und der rechte freut sich und läutet zurück. Um Mitternacht läuten beide zugleich, und genau in der Mitte treffen sich ihre Noten und werden ein großes Herz aus Feuerwerk."""
import math

from szene import szene
from _raffen import gerafft
from _setzkasten import feuerblume, nacht
from _stell import zu
from _strahlen import strahlen

NAME = "zwei_tuerme_laeuten"
TITEL = "Zwei Türme läuten sich zu"
MODELL = "Opus 5.6"

ROT, ROT_D, BLAU, BLAU_D, WEISS, GOLD, DUNKEL, LUKE = (222, 96, 84), (170, 62, 76), (92, 132, 226), (62, 92, 180), (246, 249, 255), (255, 200, 50), (40, 20, 60), (50, 30, 84)
LX, RX = 8, 55
RUFT, HOERT, ANTWORT, HOERT2, BEIDE, TREFFEN, ENDE = 34, 66, 78, 110, 134, 160, 260
HERZ = [".xx...xx.", "xxxx.xxxx", "xxxxxxxxx", "xxxxxxxxx", ".xxxxxxx.", "..xxxxx..", "...xxx...", "....x...."]


def hinten(bild, f, leer):
    nacht(bild, leer, ((20, 2), (30, 5), (42, 1), (25, 9), (38, 8)))


def turm(b, x, oben, dach, breit, farbe, dunkel, f, laeutet, froh, blick, laune):
    """Kirchturm mit Schneedach, Glocke in der Luke und Gesicht; oben = Zeile der Spitze, dach = Höhe des Dachs."""
    h = breit // 2
    for k in range(dach):                               # spitzes Dach mit Schnee
        w = round((h + 1) * k / (dach - 1))
        b.rechteck(x - w, oben + k, 2 * w + 1, 1, WEISS)
    oben += dach
    b.rechteck(x - h, oben, breit, 14 - oben, farbe)
    b.rechteck(x + h, oben, 1, 14 - oben, dunkel)
    # große Luke mit schwingender Glocke, unten breit und mit Klöppel
    y = oben
    b.rechteck(x - 3, y, 7, 4, LUKE)
    s = round(1.3 * math.sin(f * 0.9)) if laeutet else 0
    b.setze(x, y, GOLD)
    b.rechteck(x - 1 + s, y + 1, 3, 1, GOLD)
    b.rechteck(x - 2 + s, y + 2, 5, 1, (255, 226, 120))
    b.setze(x + 2 * s, y + 3, (255, 150, 60))
    # Gesicht
    y = oben + 5
    for q in (-1, 1):
        e = x + 2 * q + blick
        if zu(f, 52, 14 + x % 9) or froh and (f // 10) % 2:
            b.rechteck(e - (q < 0), y + 1, 2, 1, DUNKEL)
        else:
            b.rechteck(e, y, 1, 2, DUNKEL)
    if laune == "froh":
        b.setze(x - 2, y + 3, DUNKEL)
        b.setze(x + 2, y + 3, DUNKEL)
        b.rechteck(x - 1, y + 4, 3, 1, DUNKEL)
    elif laune == "traurig":
        b.rechteck(x - 1, y + 3, 3, 1, DUNKEL)
        b.setze(x - 2, y + 4, DUNKEL)
        b.setze(x + 2, y + 4, DUNKEL)
    else:
        b.rechteck(x, y + 3, 1, 2, DUNKEL)


def note(b, x, y, farbe):
    """Achtelnote, 4 breit und 6 hoch."""
    x, y = round(x), round(y)
    b.rechteck(x, y + 4, 3, 2, farbe)
    b.rechteck(x + 2, y, 1, 5, farbe)
    b.rechteck(x + 3, y, 1, 2, farbe)


def extra(bild, f, leer):
    froh1, froh2 = f >= HOERT2, HOERT <= f
    beide = f >= BEIDE
    turm(bild, LX, 0, 3, 11, ROT, ROT_D, f, RUFT <= f < RUFT + 24 or BEIDE - 6 <= f, froh1 and f > HOERT2 + 6, 1, "froh" if froh1 else "traurig" if f < RUFT else "o")
    turm(bild, RX, 0, 3, 11, BLAU, BLAU_D, f, ANTWORT <= f < ANTWORT + 24 or BEIDE - 6 <= f, froh2 and f > HOERT + 30, -1, "froh" if froh2 else "traurig")
    # die Noten fliegen hinüber
    if RUFT + 2 <= f < HOERT:
        p = (f - RUFT - 2) / (HOERT - RUFT - 2)
        note(bild, 16 + 29 * p, 3 + 1.6 * math.sin(p * 9), (255, 150, 160))
    if ANTWORT + 2 <= f < HOERT2:
        p = (f - ANTWORT - 2) / (HOERT2 - ANTWORT - 2)
        note(bild, 45 - 29 * p, 4 + 1.6 * math.sin(p * 9), (150, 210, 255))
    if BEIDE <= f < TREFFEN:
        p = (f - BEIDE) / (TREFFEN - BEIDE)
        note(bild, 16 + 12 * p, 4 + 1.2 * math.sin(p * 7), (255, 150, 160))
        note(bild, 45 - 13 * p, 4 - 1.2 * math.sin(p * 7), (150, 210, 255))
    # sie treffen sich in der Mitte: ein Feuerwerk, daraus wird das Herz
    if f >= TREFFEN:
        strahlen(bild, f, TREFFEN, 31, 6, ((255, 250, 200), (255, 90, 150)), 7, (14, 22, 84), 26)
        if f >= TREFFEN + 14:
            n = min(9, (f - TREFFEN - 14) // 2 + 1)
            for r, z in enumerate(HERZ):
                for k, c in enumerate(z):
                    if c == "x" and abs(k - 4) + abs(r - 3) < n:
                        hell = (k * 3 + r * 5 + f // 5) % 11 == 0
                        bild.setze(27 + k, 2 + r + ((f // 10) % 2), (255, 200, 216) if hell else (255, 60, 120))
        for t, x, y, c in ((TREFFEN + 30, 20, 4, (255, 214, 60)), (TREFFEN + 40, 43, 4, (120, 230, 255)), (TREFFEN + 62, 20, 9, (130, 235, 130)), (TREFFEN + 70, 43, 10, (230, 130, 255))):
            feuerblume(bild, f - t, x, y, c, 3, 22)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 206)

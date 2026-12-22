"""Zwei dicke Schneemänner stampfen auf wie Sumoringer, nehmen Anlauf und prallen mit den Bäuchen zusammen. Beim zweiten Mal stiebt eine große Schneewolke auf, und als sie sich legt, steht da ein einziger riesiger Schneemann mit zwei Köpfen, die sich verdutzt anschauen."""
import math

from szene import eff, szene
from _buehne import draussen, huepft, weich
from _form import oval
from _gestalten import maus
from _raffen import gerafft

NAME = "schneesumo"
TITEL = "Das Schneesumo"
MODELL = "Opus 5.6"

HIMMEL = (36, 54, 150)
MANN, MANN_D, AUGE, MOEHRE = (252, 252, 255), (176, 194, 240), (24, 20, 44), (255, 140, 40)
GURT = ((240, 40, 60), (40, 130, 250))
HUTE = ((170, 100, 250), (255, 200, 50))
CX = 30
WEIT = (12, 48)                                         # hier stampfen sie
TREFFEN = (23, 37)                                      # hier berühren sich die Bäuche
STAMPF, LOS1, PRALL1, LOS2, PRALL2, LEGT, KLAR, LACHT, ENDE = 12, 58, 74, 112, 126, 160, 176, 206, 252


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for b in (bild, leer):
        for x, y in ((3, 2), (61, 1)):
            b.setze(x, y, (150, 165, 230))


def kopf(bild, f, x, y, n, blick, art):
    """Kopf, 7 breit und 4 hoch, unterste Zeile y, mit Zylinder; blick -1 oder 1. art: böse, weit, froh."""
    x, y = round(x), round(y)
    bild.rechteck(x - 2, y - 3, 5, 4, MANN)
    bild.rechteck(x - 3, y - 2, 7, 2, MANN)
    bild.rechteck(x - 3, y - 4, 7, 1, HUTE[n])
    bild.rechteck(x - 2, y - 6, 5, 2, HUTE[n])
    ax = x + blick
    if art == "boese":                                  # grimmige Brauen
        for s in (-1, 1):
            bild.setze(ax + s, y - 2, AUGE)
            bild.setze(ax + 2 * s, y - 3, AUGE)
    else:
        for s in (-1, 1):
            bild.setze(ax + s, y - 2, AUGE)
    bild.rechteck(ax + (0 if blick > 0 else -3), y - 1, 4, 1, MOEHRE)
    if art == "froh":
        bild.rechteck(ax - 1, y, 3, 1, (220, 50, 80))
    elif art == "weit":
        bild.setze(ax, y, AUGE)


def ringer(bild, f, x, n, hoch, art, quetsch=0.0, kipp=0):
    """Dicker Schneemann mit Sumogurt; quetsch macht ihn schmal."""
    blick = 1 if n == 0 else -1
    x, y = round(x), 13 - hoch
    b = 6 - round(1.4 * quetsch)                        # halbe Breite des Bauchs
    for dy, w in enumerate((b - 3, b - 1, b, b, b, b - 1, b - 3)):
        bild.rechteck(x - w, y - 6 + dy, 2 * w + 1, 1, MANN)
    bild.rechteck(x - b, y - 3, 2 * b + 1, 2, GURT[n])
    bild.rechteck(x - 1 + 2 * blick, y - 1, 3, 1, GURT[n])
    bild.setze(x, y - 5, AUGE)
    kopf(bild, f, x + kipp, y - 7, n, blick, art)
    bild.rechteck(x + kipp - 2, y - 6, 5, 1, MANN_D)     # Schatten unter dem Kopf
    for s in (-1, 1):                                   # Zweigarme
        for k in range(2):
            bild.setze(x + s * (b + 1 + k), y - 5 - k * (1 if art != "weit" else 2), (160, 100, 60))


def wolke(bild, f):
    """Die Schneewolke wächst, brodelt und legt sich."""
    p = weich(f, PRALL2, PRALL2 + 8)
    q = weich(f, LEGT, KLAR)
    if q < 0.6:
        oval(bild, CX, 8 + 3 * q, 14 * p, 6 * p * (1 - q), MANN)
    for k in range(8):                                  # brodelnde Ballen am Rand
        w = k * math.pi / 4 + f * 0.07
        r = (3 + k % 3) * p * (1 - q)
        if r > 0.8:
            oval(bild, CX + 14 * p * math.cos(w), 8 + 3 * q + 4 * p * math.sin(w), r, r * 0.85, MANN if k % 2 else (206, 218, 250))


def doppel(bild, f):
    """Ein Riesenbauch mit zwei Gurten und zwei Köpfen."""
    froh = f >= LACHT
    hoch = huepft(f, 1, 9) if froh else 0
    y = 13 - hoch
    for dy, w in enumerate((8, 10, 11, 12, 12, 11, 8)):
        bild.rechteck(CX - w, y - 6 + dy, 2 * w + 1, 1, MANN)
    bild.rechteck(CX - 12, y - 3, 12, 2, GURT[0])
    bild.rechteck(CX, y - 3, 13, 2, GURT[1])
    for s in (-1, 1):
        bild.rechteck(CX + 6 * s - 2, y - 6, 5, 1, MANN_D)
        bild.setze(CX + 6 * s, y - 5, AUGE)
        for k in range(3):
            bild.setze(CX + s * (13 + k), y - 5 - (k if froh or (f // 8) % 2 else 0), (160, 100, 60))
    # erst schauen sie sich an, dann nach vorn, dann wieder an
    u = f - KLAR
    abgewandt = 12 <= u < 20
    art = "froh" if froh else "weit"
    kopf(bild, f, CX - 6, y - 7, 0, -1 if abgewandt else 1, art)
    kopf(bild, f, CX + 6, y - 7, 1, 1 if abgewandt else -1, art)


def extra(bild, f, leer):
    # die Maus ist Schiedsrichterin am Rand
    jubel = PRALL1 <= f < PRALL1 + 20 or f >= LACHT
    maus(bild, 60, 13 - (huepft(f, 2, 7) if jubel else 0), f, True, (255, 215, 60))
    if f < PRALL2 + 6:
        for n in range(2):
            x, hoch, art, quetsch, kipp = WEIT[n], 0, "boese", 0.0, 0
            s = 1 if n == 0 else -1
            if STAMPF <= f < LOS1 - 6:                  # stampfen abwechselnd auf
                u = (f - STAMPF + 11 * n) % 22
                hoch = round(1.3 * math.sin(math.pi * u / 11)) if u < 11 else 0
                kipp = -s if u < 11 else 0
            elif LOS1 <= f < PRALL1:
                p = ((f - LOS1) / (PRALL1 - LOS1)) ** 1.5
                x += (TREFFEN[n] - x) * p
                hoch = (f // 3) % 2
                kipp = s
            elif PRALL1 <= f < PRALL1 + 24:             # federn ab
                u = f - PRALL1
                quetsch = max(0, 1 - u / 5)
                p = weich(u, 3, 24)
                x = TREFFEN[n] + (WEIT[n] - TREFFEN[n]) * p
                hoch = round(1.4 * math.sin(math.pi * p))
                art = "weit"
            elif LOS2 <= f < PRALL2:
                p = ((f - LOS2) / (PRALL2 - LOS2)) ** 1.5
                x += (TREFFEN[n] + 1 * s - x) * p
                hoch = (f // 2) % 2
                kipp = s
            elif f >= PRALL2:
                x, quetsch, art = TREFFEN[n] + s, 1.0, "weit"
            ringer(bild, f, x, n, hoch, art, quetsch, kipp)
            if STAMPF <= f < LOS1 - 6 and (f - STAMPF + 11 * n) % 22 in (11, 12, 13):
                for d in (-8, 8):                       # der Boden bebt
                    bild.rechteck(round(x) + d - 1, 12, 2, 1, (225, 232, 250))
    if PRALL1 <= f < PRALL1 + 8:                        # Aufprall
        r = 2 + (f - PRALL1) * 0.7
        for k in range(8):
            w = k * math.pi / 4 + 0.4
            bild.setze(CX + 0.5 + r * math.cos(w), 6 + r * 0.8 * math.sin(w), (255, 235, 90))
    if f >= PRALL2 + 6:
        if f >= LEGT:
            doppel(bild, f)
        if f < KLAR:
            wolke(bild, f)
    elif f >= PRALL2:
        wolke(bild, f)


bilder = gerafft(szene("kammer", [], [eff("ausruf", KLAR + 2, 14, 13, 1), eff("frage", KLAR + 4, 18, 48, 1), eff("herz", LACHT + 6, 24, 48, 3)], ende=ENDE, hinten=hinten, extra=extra), 234)

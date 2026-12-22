"""Kleine Zeichenhilfen der siebenundzwanzigsten Welle: Ovale, dicke Striche, eigene Figuren, Christbaum und Scheiben von 0 bis 1."""
import math

from baukasten import BUNT, ZEICHEN

TANNE, TANNE_H, STAMM = (0, 125, 50), (30, 165, 75), (120, 70, 35)
STUFEN = (0, 1, 2, 3, 2, 4, 5, 6, 4, 6, 8, 9)            # halbe Breite je Zeile, von der Spitze an


def anteil(f, t0, t1):
    """0 bis 1 zwischen t0 und t1, gleichmäßig."""
    return min(1, max(0, (f - t0) / (t1 - t0)))


def oval(bild, cx, cy, rx, ry, farbe):
    for y in range(int(cy - ry - 1), int(cy + ry + 2)):
        for x in range(int(cx - rx - 1), int(cx + rx + 2)):
            if ((x - cx) / (rx + 0.2)) ** 2 + ((y - cy) / (ry + 0.2)) ** 2 <= 1:
                bild.setze(x, y, farbe)


def strich(bild, punkte, farbe, dick=1):
    """Linienzug durch die Punkte; dick = Zeilen und Spalten je Tupfer."""
    for (x0, y0), (x1, y1) in zip(punkte, punkte[1:]):
        n = max(1, math.ceil(max(abs(x1 - x0), abs(y1 - y0))))
        for k in range(n + 1):
            x, y = round(x0 + (x1 - x0) * k / n), round(y0 + (y1 - y0) * k / n)
            bild.rechteck(x, y, dick, dick, farbe)


def mal(bild, x, y, zeilen, farben, links=False):
    """Eigene Figur: Mitte bei x, unterste Zeile y; links = gespiegelt."""
    breit = max(map(len, zeilen))
    bild.figur(round(x - breit / 2), round(y) - len(zeilen) + 1, [z.ljust(breit, ".") for z in zeilen], farben, spiegeln=links)


def tannenbaum(bild, x, oben, unten=12, farbe=TANNE, hell=TANNE_H, stamm=True):
    """Kahler Christbaum mit Zweigstufen, Spitze bei (x, oben), unterste Zweige auf Zeile unten."""
    n = unten - oben + 1
    for k in range(n):
        halb = STUFEN[min(len(STUFEN) - 1, k)]
        bild.rechteck(x - halb, oben + k, 2 * halb + 1, 1, farbe)
        if k and halb > STUFEN[min(len(STUFEN) - 1, k + 1)] or k == n - 1:
            bild.setze(x - halb, oben + k, hell)
            bild.setze(x + halb, oben + k, hell)
    if stamm:
        bild.rechteck(x - 1, unten + 1, 3, 1, STAMM)


def halbbreit(zeile, oben):
    return STUFEN[min(len(STUFEN) - 1, max(0, round(zeile) - oben))]


def glanz(bild, f, x, y, farbe=(255, 255, 255)):
    """Kurzes Funkeln als Kreuzchen (vier Bilder an, acht aus – versetzt je Ort)."""
    if (f + 5 * x + 3 * y) % 24 < 5:
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            bild.setze(x + dx, y + dy, farbe)


def bunt(k):
    return BUNT[k % len(BUNT)]


def zeichen(bild, f, art, t, dauer, x, y, farbe):
    """Ausruf- oder Fragezeichen in eigener Farbe (für helle Gründe)."""
    if t <= f < t + dauer:
        for dy, z in enumerate(ZEICHEN[art][0]):
            for dx, c in enumerate(z):
                if c == "x":
                    bild.setze(x + dx, y + dy, farbe)

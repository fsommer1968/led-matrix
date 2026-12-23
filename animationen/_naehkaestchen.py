"""Figuren und Kniffe der siebenundfünfzigsten Welle in hellen Farben: Lok mit Dampf, Geschenkkarton mit Deckel, Mauskopf, großes Z, funkelnder Stern und eine große Bühne für Kamerafahrten mit Zoom."""
import math

from _form import mal
from _stell import zu
from basis import Bild

LOK = ["rrrrrr...yy.....", ".gLLg....yy.....", ".gLLg..gggggggg.", ".gggggggggggggGg", ".gggggggggggggGg", "gggggggggggggGGg", "rrrrrrrrrrrrrrrr", ".kkk..kkk..kkk..", ".kkk..kkk..kkk.."]
LOKF = {"r": (240, 60, 70), "g": (40, 176, 110), "G": (130, 236, 170), "L": (255, 236, 140), "y": (255, 200, 60), "k": (255, 170, 60)}


def lok(b, x, y, f, faehrt=True):
    """Kleine Lok von der Seite, 16 breit und 9 hoch, fährt nach rechts; x = linke Spalte, y = unterste Zeile."""
    x, y = round(x), round(y)
    b.figur(x, y - 8, LOK, LOKF)
    k = (f // 3) % 4 if faehrt else 0
    for r in (2, 7, 12):                                # ein dunkler Fleck läuft im Rad um
        dx, dy = ((0, -1), (1, 0), (0, 1), (-1, 0))[k]
        b.setze(x + r + dx, y - 1 + dy, (150, 60, 50))


def dampf(b, x, y, f, n=4, takt=9, weht=-0.7, farbe=(226, 230, 250)):
    """Runde Dampfwolken steigen aus einem Schlot und ziehen mit dem Fahrtwind davon."""
    from _buehne import scheibe
    for k in range(n):
        u = f % takt + k * takt
        scheibe(b, x + weht * u, y - u * 0.12, 0.8 + min(1.6, u * 0.09), farbe)


def kiste(b, x, y, breit, hoch, farbe, band, deckel=True, dunkel=None):
    """Geschenkkarton mit überstehendem Deckel und Schleife: Mitte bei x, Boden auf y."""
    x0, y = round(x) - breit // 2, round(y)
    d = dunkel or tuple(v * 2 // 3 for v in farbe)
    b.rechteck(x0, y - hoch + 1, breit, hoch, farbe)
    m = x0 + breit // 2 - 1
    b.rechteck(m, y - hoch + 1, 2, hoch, band)
    if deckel:
        kistendeckel(b, x, y - hoch + 1, breit, farbe, band)
    else:
        b.rechteck(x0, y - hoch + 1, breit, 1, d)


def kistendeckel(b, x, y, breit, farbe, band, schleife=True):
    """Deckel, zwei Zeilen hoch und zwei Spalten breiter als der Karton; y = seine untere Zeile."""
    x0, y = round(x) - breit // 2 - 1, round(y)
    hell = tuple(min(255, v + 50) for v in farbe)
    b.rechteck(x0, y - 1, breit + 2, 2, hell)
    m = x0 + breit // 2
    b.rechteck(m, y - 1, 2, 2, band)
    if schleife:
        b.setze(m - 1, y - 2, band)
        b.setze(m + 2, y - 2, band)


def minimaus(b, x, y, f=0, links=False, zu_=False, schleife=None):
    """Kleiner Mauskopf mit Ohren zum Herausschauen, 5 breit und 4 hoch."""
    z = ["a...a", "abbba", "bkbkb", ".bnb."]
    if zu_ or zu(f, 46, 12):
        z[2] = "bbbbb"
    mal(b, x + 0.5, y, z, {"a": (255, 120, 160), "b": (206, 210, 232), "k": (18, 12, 34), "n": (255, 120, 160)}, links)
    if schleife:
        x, y = round(x), round(y)
        for dx, dy in ((-1, -4), (0, -3), (1, -4), (-1, -3), (1, -3)):
            b.setze(x + dx, y + dy, schleife)


def grosses_z(b, x, y, farbe, r=2):
    """Großes Schlaf-Z um (x, y): r = 2 ist 5×5, r = 1 ist 4×4."""
    x, y = round(x), round(y)
    if r == 1:
        mal(b, x, y + 1, ["zzzz", "..z.", ".z..", "zzzz"], {"z": farbe})
        return
    b.rechteck(x - r, y - r, 2 * r + 1, 1, farbe)
    b.rechteck(x - r, y + r, 2 * r + 1, 1, farbe)
    for k in range(-r, r + 1):
        b.setze(x - k, y + k, farbe)


def funkelstern(b, x, y, farbe=(255, 220, 70), kern=(255, 250, 200)):
    """Kleiner Stern als Kreuz mit hellem Kern, 3×3."""
    x, y = round(x), round(y)
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        b.setze(x + dx, y + dy, farbe)
    b.setze(x, y, kern)


class Welt(Bild):
    """Große Bühne mit eigener Breite und Höhe, auch für negative Zeilen (x0, y0 = linke obere Ecke); für Kamerafahrten mit Zoom."""

    def __init__(self, x0, y0, breit, hoch, grund):
        self.x0, self.y0, self.breit, self.hoch = x0, y0, breit, hoch
        self.px = [[grund] * breit for _ in range(hoch)]

    def setze(self, x, y, farbe):
        x, y = int(round(x)) - self.x0, int(round(y)) - self.y0
        if 0 <= x < self.breit and 0 <= y < self.hoch and farbe is not None:
            self.px[y][x] = farbe

    def hole(self, x, y):
        x, y = int(round(x)) - self.x0, int(round(y)) - self.y0
        return self.px[y][x] if 0 <= x < self.breit and 0 <= y < self.hoch else None


def blick_auf(ziel, welt, mx, my, p=1.0):
    """Zeigt die Welt um den Punkt (mx, my) im Maßstab p auf dem ganzen Bild."""
    for py in range(16):
        for px in range(64):
            c = welt.hole(math.floor(mx + (px - 31.5) / p + 0.5), math.floor(my + (py - 7.5) / p + 0.5))
            if c is not None:
                ziel.px[py][px] = c

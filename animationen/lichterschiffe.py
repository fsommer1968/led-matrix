"""Am dunklen Fluss lässt der kleine Bär ein Papierschiffchen mit einem Licht schwimmen, dann der Hase und zuletzt die Maus, und sie treiben leuchtend hintereinander her. Das der Maus läuft voll Wasser und sinkt, da taucht der Frosch genau darunter auf und trägt es auf dem Kopf weiter, und alle Lichter leuchten zusammen ins neue Jahr."""
import math

from szene import szene
from _allerlei import FROSCH, FROSCHF
from _beiwerk import ausruf, herz
from _buehne import NACHT, weich
from _figurinen import hase
from _form import mal
from _gestalten import huepft, maus
from _raffen import gerafft
from _sammelsurium import baerchen
from _strahlen import strahlen

NAME = "lichterschiffe"
TITEL = "Die Lichterschiffchen"
MODELL = "Opus 5.6"

UFER, WASSER, GLANZ = (226, 232, 250), (14, 44, 124), (44, 92, 190)
# Figur, Platz, Ziel des Schiffchens, Start, Farbe
FLOTTE = ((36, 58, 14, (255, 190, 210)), (20, 44, 44, (190, 235, 200)), (8, 28, 74, (255, 255, 255)))
SINKT, WEG, FROSCH_DA, OBEN, FEST, ENDE = 124, 146, 158, 178, 190, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 10, NACHT)
        b.rechteck(0, 10, 64, 1, UFER)
        b.rechteck(0, 11, 64, 5, WASSER)
    for k in range(5):
        x = (13 * k + f // 5) % 70 - 3
        bild.rechteck(x, 12 + k % 3, 4, 1, GLANZ)


def schiff(b, x, y, farbe, f, licht=1.0):
    """Papierschiffchen mit einem Licht, 7 breit und 4 hoch, unterste Zeile y."""
    x, y = round(x), round(y)
    if licht > 0:
        flackert = (f // 5 + x) % 3 == 0
        b.setze(x, y - 3, (255, 250, 190) if licht > 0.5 else (170, 120, 60))
        b.rechteck(x - 1, y - 2, 3, 1, (255, 190, 60) if licht > 0.5 and not flackert else (255, 160, 40) if licht > 0.5 else (130, 80, 50))
    b.rechteck(x - 3, y - 1, 7, 1, farbe)
    b.setze(x, y - 1, tuple(round(c * 0.75) for c in farbe))
    b.rechteck(x - 2, y, 5, 1, farbe)


def extra(bild, f, leer):
    froh = f >= FEST
    # Feuerwerk zum Schluss, rechts über dem Ufer
    for t, x, c in ((0, 47, ((255, 235, 245), (255, 100, 170))), (12, 58, ((255, 250, 210), (255, 190, 60))), (32, 47, ((225, 245, 255), (90, 170, 255)))):
        strahlen(bild, f, FEST + t, x, 4, c, r=4, grund=NACHT, dauer=30)
    # die drei Freunde am anderen Ufer
    h = huepft(f, 2, 9) if froh else 0
    baerchen(bild, 36, 9 - h, f, froh=froh)
    hase(bild, 20, 9 - h, f, froh=froh)
    maus(bild, 8, 9 - h, f, zu_=froh and (f // 8) % 2)
    if SINKT + 6 <= f < FROSCH_DA:
        ausruf(bild, 13, 0)
    # ihre Schiffchen
    for k, (x0, x1, t, farbe) in enumerate(FLOTTE):
        if f < t:
            continue
        p = min(1, (f - t) / 8)
        if p < 1:                                       # vom Ufer ins Wasser gesetzt
            schiff(bild, x0 + 2 * p, 12 + 2 * p, farbe, f)
            continue
        q = weich(f, t + 8, t + 74) if k < 2 else weich(f, t + 8, SINKT - 4)
        x = x0 + 2 + (x1 - x0 - 2) * q
        y = 14 + (1 if math.sin(f * 0.13 + 2 * k) > 0.6 else 0)
        if k == 2:
            if f >= SINKT:                              # es läuft voll Wasser
                y = 14 + 6 * weich(f, SINKT, WEG)
            if f >= FROSCH_DA:                          # und taucht auf dem Frosch wieder auf
                y = 21 - 11 * weich(f, FROSCH_DA, OBEN)
                fy = y + 9
                z = list(FROSCH)
                if f % 50 < 3 or froh and (f // 9) % 2:
                    z[1] = ".gggg..gggg."
                m = Nass(bild)
                mal(m, x, fy, z, FROSCHF)
                schiff(m, x, y, farbe, f)
                continue
            m = Nass(bild)
            schiff(m, x, y, farbe, f, 1 - weich(f, SINKT + 4, SINKT + 14))
            if SINKT + 6 <= f < FROSCH_DA:              # Blubberblasen
                for j in range(2):
                    bild.setze(x - 1 + 3 * j, 14 - (f // 3 + 2 * j) % 4, (170, 210, 255))
            continue
        schiff(bild, x, y, farbe, f)
    if froh:
        herz(bild, 14, 1 - (f // 10) % 2)


class Nass:
    """Zeichnet nur oberhalb der untersten Zeile des Wassers."""

    def __init__(self, bild):
        self.b = bild

    def setze(self, x, y, farbe):
        if y <= 15:
            self.b.setze(x, y, farbe)

    def rechteck(self, x, y, b, h, farbe):
        for k in range(h):
            if y + k <= 15:
                self.b.rechteck(x, y + k, b, 1, farbe)

    def figur(self, x, y, zeilen, farben, spiegeln=False):
        self.b.figur(x, y, zeilen, farben, spiegeln=spiegeln)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)

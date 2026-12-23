"""Der Bär bekommt eine große Karte, doch sie ist ganz leer, er dreht sie um, und auch auf der anderen Seite steht nichts. Da geht die Maus mit ihrer Laterne hinter die Karte, und im warmen Licht erscheint ein geheimes Bild, der Bär und die Maus mit einem großen Herzen dazwischen."""
import math

from szene import szene
from _beiwerk import baer, frage, herz
from _buehne import draussen, weich
from _form import mal, strich
from _gestalten import huepft, maus
from _raffen import gerafft
from _sammelsurium import BAERCHEN, BCF
from _truhe import MAUSVORN, MVF, Ausschnitt

NAME = "geheimpost"
TITEL = "Die geheime Post"
MODELL = "Opus 5.6"

NACHT = (10, 14, 58)
PAPIER, KANTE = (176, 182, 214), (236, 240, 255)
WARM, WARM_K = (255, 214, 110), (255, 240, 190)
X0, X1, Y0, Y1 = 22, 43, 2, 13                          # die Karte
BX = 11
FRAGT, KIPPT, GEKIPPT, TRAURIG, KOMMT, HINTER, MITTE, HELL, FROH, ENDE = 20, 44, 62, 78, 88, 118, 146, 158, 170, 254


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)


def laterne(b, x, y, f):
    for dx, dy in ((-3, -2), (3, -2), (-2, -4), (2, -4), (-2, 0), (2, 0)):    # ihr Schein
        b.setze(x + dx, y + dy, (130, 100, 60) if (f // 4 + dx) % 2 else (90, 70, 60))
    b.setze(x, y - 6, (236, 80, 80))
    for dx in (-1, 1):
        b.setze(x + dx, y - 5, (236, 80, 80))
    b.rechteck(x - 1, y - 4, 3, 1, (236, 80, 80))
    b.rechteck(x - 1, y - 3, 3, 3, (255, 226, 100))
    b.rechteck(x, y - 2 - (f // 5) % 2, 1, 2, (255, 255, 230))
    b.rechteck(x - 1, y, 3, 1, (236, 80, 80))


def bildchen(b, f):
    """Das geheime Bild auf der Karte: Bär, Herz und Maus."""
    b.rechteck(X0 + 1, Y0 + 1, X1 - X0 - 1, Y1 - Y0, WARM)
    mal(b, 26.5, 10, BAERCHEN[:5], BCF)
    mal(b, 39.5, 10, MAUSVORN, MVF)
    herz(b, 33, 5 - ((f // 9) % 2 if f >= FROH else 0), farbe=(255, 40, 90), gross=True)


class Lichtkreis(Ausschnitt):
    """Zeichnet nur innerhalb der Karte und im Schein der Laterne."""

    def __init__(self, bild, x, y, r):
        super().__init__(bild, X0 + 1, Y0 + 1, X1 - 1, Y1)
        self.k = (x, y, r)

    def setze(self, x, y, farbe):
        x, y = round(x), round(y)
        if math.hypot(x - self.k[0], y - self.k[1]) <= self.k[2]:
            super().setze(x, y, farbe)


def extra(bild, f, leer):
    froh = f >= FROH
    # die Maus kommt mit der Laterne und geht hinter die Karte
    if f >= KOMMT and f < HINTER + 26:
        mx = 72 - 38 * min(1, (f - KOMMT) / (MITTE - KOMMT - 4))
        maus(bild, mx, 13 - (f // 4) % 2, f, links=True)
        if mx > X1 + 3:
            bild.rechteck(round(mx) - 4, 10, 1, 1, (185, 188, 210))
            laterne(bild, round(mx) - 5, 12, f)
    elif f >= HELL:                                     # ohne Laterne kommt sie wieder hervor
        q = weich(f, HELL, HELL + 14)
        maus(bild, 40 + 11 * q, 13 - (huepft(f, 2, 8) if froh else 0), f, links=q >= 1, zu_=froh and (f // 9) % 2)
    # die Karte mit ihrem Luftpostrand; beim Umdrehen wird sie schmal und wieder breit
    p = (f - KIPPT) / (GEKIPPT - KIPPT)
    halb = 11.0
    if 0 < p < 1:
        halb = max(1, 11 * abs(math.cos(math.pi * p)))
    a, e = round(32.5 - halb + 0.01), round(32.5 + halb - 0.99)
    bild.rechteck(a, Y0, e - a + 1, Y1 - Y0 + 1, PAPIER)
    rand = [(x, Y0) for x in range(a, e + 1)] + [(e, y) for y in range(Y0 + 1, Y1)] + [(x, Y1) for x in range(e, a - 1, -1)] + [(a, y) for y in range(Y1 - 1, Y0, -1)]
    for k, (x, y) in enumerate(rand):
        bild.setze(x, y, ((230, 60, 70), KANTE, (60, 110, 230), KANTE)[k // 2 % 4])
    # das Licht scheint hindurch
    if f >= HINTER - 14:
        lx = max(33, 72 - 38 * min(1, (f - KOMMT) / (MITTE - KOMMT - 4)) - 5)
        r = 4.5 + 9 * weich(f, MITTE - 4, HELL)
        kreis = Lichtkreis(bild, lx, 8, r)
        bildchen(kreis, f)
        if f >= HELL:                                   # nun leuchtet auch der Rand
            for k, (x, y) in enumerate(rand):
                bild.setze(x, y, ((255, 70, 80), WARM_K, (70, 120, 255), WARM_K)[k // 2 % 4])
    # der Bär
    dreht = KIPPT - 6 <= f < GEKIPPT + 6
    baer(bild, BX, 13 - (huepft(f, 1, 9) if froh else 0), f, froh=froh, zu_=TRAURIG <= f < HINTER - 6 and (f // 14) % 3 != 0,
         schreck=HINTER + 8 <= f < FROH)
    if dreht:                                           # er fasst sie an
        strich(bild, [(BX + 4, 9), (min(X0 - 2, a - 2), 8)], (190, 114, 54), 2)
    if FRAGT <= f < KIPPT - 6 or GEKIPPT + 6 <= f < TRAURIG:
        frage(bild, BX + 6, 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)

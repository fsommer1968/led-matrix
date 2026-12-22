"""Der Adventskranz hängt an seinen Bändern von der Decke, drei Mäuse halten sich daran fest, da stupst der Kater ihn an. Er dreht sich schneller und schneller, die Mäuse fliegen im Kreis wie im Kettenkarussell, bis dem Kater vom Zuschauen schwindelig wird."""
import math

from szene import eff, sternchen, szene
from _buehne import weich
from _form import strich
from _gestalten import maus
from _raffen import gerafft
from _stell import stell, zimmer

NAME = "kranzkarussell"
TITEL = "Das Kranzkarussell"
MODELL = "Opus 5.6"

WAND = (40, 46, 128)
GRUEN_, GRUEN_D, BAND, WACHS, FLAMME_ = (40, 170, 80), (20, 110, 60), (240, 50, 70), (255, 246, 225), (255, 190, 40)
CX, CY, RX, RY = 36, 4, 9, 1.4
SCHAL = ((255, 215, 60), (90, 200, 255), (130, 240, 130))
STUPS, VOLL, BREMST, STILL, FAELLT, ENDE = 34, 104, 186, 236, 150, 252


def tempo(f):
    """0 = steht, 1 = volle Fahrt."""
    return weich(f, STUPS, VOLL) * (1 - weich(f, BREMST, STILL))


WINKEL = [0.0]
for _f in range(ENDE + 1):
    WINKEL.append(WINKEL[-1] + 0.36 * tempo(_f))


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, boden=(150, 84, 44), dunkel=(90, 46, 26))


def extra(bild, f, leer):
    v, w = tempo(f), WINKEL[f]
    kippt = 1.35 * v                                    # so weit schwingen die Bänder nach außen
    lang = 5 + 4.5 * v
    # erst was hinten ist, dann der Kranz, dann was vorn ist
    plaetze = []
    for n in range(3):
        phi = w + n * 2 * math.pi / 3 + 0.5
        rand = (CX + RX * math.cos(phi), CY + RY * math.sin(phi))
        r = RX + lang * math.sin(kippt)
        x = CX + r * math.cos(phi)
        y = CY + lang * math.cos(kippt) + (RY + 1.6 * v) * math.sin(phi)
        plaetze.append((math.sin(phi), n, rand, x, y))

    def mausdran(tiefe, n, rand, x, y):
        strich(bild, [rand, (x, y)], BAND)
        maus(bild, x, min(13, round(y) + 4), f, math.sin(w + n * 2 * math.pi / 3 + 0.5) > 0, SCHAL[n], versatz=9 * n)

    for m in sorted(plaetze):
        if m[0] < 0:
            mausdran(*m)
    bild.rechteck(CX, 0, 1, 3, BAND)                    # Aufhängung
    for dy, b in ((-1, 7), (0, 9), (1, 8)):
        bild.rechteck(CX - b, CY + dy, 2 * b + 1, 1, GRUEN_ if dy < 1 else GRUEN_D)
    for k in range(4):                                  # Kerzen kreisen mit
        phi = w + k * math.pi / 2 + 0.2
        x = CX + 7 * math.cos(phi)
        y = CY - 1 + round(math.sin(phi))
        bild.rechteck(round(x), y - 1, 2, 2, WACHS)
        bild.setze(round(x) + (f // 4 + k) % 2, y - 2, FLAMME_)
    for m in sorted(plaetze):
        if m[0] >= 0:
            mausdran(*m)
    # der Kater: stupst an, schaut hin und her, kippt um
    if f < STUPS + 8:
        p = weich(f, 4, STUPS - 8)
        x = -8 + 25 * p
        if p < 1:
            stell(bild, "kater", x, 13, "geht", (f // 4) % 2)
        else:
            stell(bild, "kater", x, 13, "tatze", 1 if f >= STUPS - 3 else 0)
    elif f < STUPS + 26:
        p = weich(f, STUPS + 8, STUPS + 26)
        stell(bild, "kater", 17 - 12 * p, 13, "geht", (f // 4) % 2, links=True)
    elif f < FAELLT:
        links = math.cos(w) < 0 and v > 0.2
        stell(bild, "kater", 5 + ((f // 3) % 2 if f > FAELLT - 20 else 0), 13, "sitzt", (f // 9) % 2, links=links)
    else:                                               # liegt platt da, Sternchen kreisen
        stell(bild, "kater", 6, 13, "lauert", (f // 16) % 2)
        for k in range(3):
            a = f * 0.22 + k * 2.09
            x, y = 9 + 5 * math.cos(a), 6 + 1.6 * math.sin(a)
            sternchen(bild, round(x), round(y), farbe=(255, 235, 90))


bilder = gerafft(szene("kammer", [], [eff("herz", BREMST - 20, 20, 60, 3)], ende=ENDE, hinten=hinten, extra=extra), 242)

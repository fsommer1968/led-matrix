"""Das kleine Rentier hat statt eines Geweihs nur zwei winzige Stummel und schaut traurig, da hängt ihm die Maus an jeden eine bunte Kugel. Vor Freude wachsen sie und wachsen, bis das Geweih voller Kugeln über das ganze Bild reicht."""
import math

from szene import eff, szene
from _buehne import draussen, huepft, weich
from _figurinen import bogen, kugel
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import zu

NAME = "geweihgirlande"
TITEL = "Die Geweihgirlande"
MODELL = "Opus 5.6"

NACHT = (12, 18, 78)
FELL, FELL_H, GEWEIH = (186, 112, 58), (238, 190, 140), (250, 214, 150)
KOPF = ["....bbbbbbb....", "bbb.bbbbbbb.bbb", ".bbbbbbbbbbbbb.", "...bkkbbbkkb...", "...bkwbbbkwb...", "...bbooooobb...",
        "...boorrroob...", "...boorrroob...", "....ooooooo....", ".....sssss....."]
F = {"b": FELL, "o": FELL_H, "k": (24, 14, 30), "w": (255, 255, 255), "r": (255, 40, 50), "s": (50, 180, 100)}
CX = 32
FARBEN = ((255, 60, 80), (80, 180, 255), (255, 215, 60), (120, 230, 110), (255, 130, 220))
FOLGE = {-1: (0, 2, 3, 4, 1), 1: (1, 0, 4, 2, 3)}       # Farben der Kugeln von innen nach außen, links und rechts
KUGEL_X = (7, 13, 19, 25, 30)                           # Abstand der Kugeln von der Mitte
ZACKEN = (8, 14, 20, 26)                                # hier wachsen die Zacken nach oben
WURF1, WURF2, FLUG, WACHS, FERTIG, ENDE = 44, 72, 14, 94, 186, 252


def balken(d):
    """Zeile des Geweihs im Abstand d von der Mitte: steigt aus dem Kopf und schwingt nach außen."""
    if d <= 5:
        return 6 - (d - 2)
    return 3 if (d // 3) % 4 != 3 else 4


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=NACHT)
    for b in (bild, leer):
        for x, y in ((3, 11), (60, 11)):
            b.setze(x, y, (120, 135, 215))


def laenge(f):
    """Halbe Spannweite: in Schüben, bei jedem Schub ein Stück weiter."""
    if f < WACHS:
        return 3
    s = 0
    for k in range(5):
        s += weich(f, WACHS + 18 * k, WACHS + 18 * k + 10)
    return 3 + s * 28.4 / 5


def geweih(bild, f):
    lang = laenge(f)
    for s in (-1, 1):
        for d in range(2, int(lang) + 1):
            y = balken(d)
            bild.rechteck(CX + s * d, y, 1, 2 if d < 26 else 1, GEWEIH)
        for z in ZACKEN:
            hoch = min(3, max(0, round((lang - z) / 1.6)))
            for k in range(1, hoch + 1):
                bild.rechteck(CX + s * (z + (1 if k > 1 else 0)), balken(z) - k, 1, 1, GEWEIH)


def haengt(bild, f, k, s, p):
    """Kugel k an ihrem Faden; p wächst von 0 bis 1."""
    x, y = CX + s * KUGEL_X[k], balken(KUGEL_X[k]) + 2
    pendel = round(0.8 * math.sin(f * 0.16 + k * 1.3 + s))
    farbe = FARBEN[FOLGE[s][k]]
    if p < 0.5:
        bild.rechteck(x, y, 1, 2, farbe)
    elif k == 4:
        kugel(bild, x + (0 if s > 0 else 0), y + 2, farbe)
    else:
        kugel(bild, x + pendel, y + 2, farbe)
        hell = f >= FERTIG and ((f // 6) + k + (s > 0)) % 3 == 0
        if hell:
            bild.setze(x + pendel, y + 2, (255, 255, 255))


def extra(bild, f, leer):
    lang = laenge(f)
    froh = f >= WURF1 + FLUG
    jubel = f >= FERTIG
    geweih(bild, f)
    # Kopf
    z = list(KOPF)
    if not froh:                                        # traurig: Blick nach unten
        z[3] = "...bbbbbbbbb..."
        z[4] = "...bkkbbbkkb..."
        z[1], z[2], z[3] = "....bbbbbbb....", ".bbbbbbbbbbbbb.", "bbbbbbbbbbbbbbb"
    elif jubel and (f // 14) % 3 != 2 or zu(f, 47):
        z[3] = "...bkbbbbbkb..."
        z[4] = "...kbkbbbkbk..."
    mal(bild, CX + 0.5, 15, z, F)
    if not froh and f % 26 > 8:                         # eine Träne kullert
        bild.rechteck(CX + 3, 11 + (f % 26 - 8) // 6, 1, 1, (130, 210, 255))
    # die beiden Kugeln der Maus
    for n, (t, s) in enumerate(((WURF1, -1), (WURF2, 1))):
        x1, y1 = CX + s * 4, 7
        if f < WACHS and f >= t + FLUG:                 # hängen erst neben den Ohren an den Stummeln
            kugel(bild, CX + s * 5, 7 - 1, FARBEN[n], False)
        elif t <= f < t + FLUG:
            x, y = bogen((f - t) / FLUG, 13, 9, CX + s * 5, 6, 4)
            kugel(bild, x, max(1, y), FARBEN[n], False)
    if f >= WACHS:
        for k, d in enumerate(KUGEL_X):
            for s in (-1, 1):
                if lang >= d:
                    haengt(bild, f, k, s, min(1, (lang - d) / 3 + (1 if f >= FERTIG else 0)))
    # die Maus
    p = weich(f, 8, 34)
    x = -5 + 15 * p + (round(math.sin(f * 0.35)) if jubel else 0)    # am Ende tanzt sie unter den Kugeln
    y = 13 - ((f // 3) % 2 if 0 < p < 1 else huepft(f, 2, 8) if t_wirft(f) else 0)
    maus(bild, x, y, f)
    if f < WURF1:
        kugel(bild, x + 4, y - 3, FARBEN[0], False)
    elif WURF1 + 10 < f < WURF2:
        kugel(bild, x + 4, y - 3, FARBEN[1], False)


def t_wirft(f):
    return any(t <= f < t + 8 for t in (WURF1, WURF2))


bilder = gerafft(szene("kammer", [], [eff("ausruf", WACHS - 6, 14, 32, 0), eff("herz", FERTIG + 6, 24, 26, 3), eff("herz", FERTIG + 28, 24, 38, 3)], ende=ENDE, hinten=hinten, extra=extra), 236)

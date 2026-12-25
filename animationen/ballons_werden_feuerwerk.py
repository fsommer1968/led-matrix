"""Die Maus hält drei bunte Luftballons fest, und daneben steht eine 3. Sie lässt den ersten los, und er steigt auf und platzt als rote Blume, und da steht eine 2. Der zweite wird ein goldener Stern, und da steht eine 1. Der letzte ist der größte, und bei der Null wird er ein riesiges Herz am Himmel."""
import math

from szene import szene
from _brotdose import ZIFFERN
from _form import oval
from _gestalten import huepft, maus
from _kramkiste import winternacht
from _krimskrams import wegpunkt
from _raffen import gerafft
from _stell import mischen

NAME = "ballons_werden_feuerwerk"
TITEL = "Die Luftballons werden Feuerwerk"
MODELL = "Opus 5.6"

HIMMEL = (22, 32, 104)
GOLD, FADEN = (255, 214, 60), (110, 122, 190)
MX, PLATZ, PLATZ_Y = 6, 39, 7                          # Maus und der Ort, wo es platzt
#        Farbe, Platz an der Leine, Größe, losgelassen, geplatzt
BALLONS = (((255, 70, 90), (22, 4), 1.0, 44, 66), ((255, 206, 50), (16, 3), 1.0, 104, 126), ((255, 90, 170), (9, 4), 1.35, 164, 186))
DAUER, ENDE = 40, 264


def grosse_ziffer(b, z, x, y, c):
    """Ziffer doppelt so groß, 10 breit und 14 hoch, linke obere Ecke (x, y)."""
    for r, zeile in enumerate(ZIFFERN[z]):
        for s, a in enumerate(zeile):
            if a != ".":
                b.rechteck(x + 2 * s, y + 2 * r, 2, 2, c)


def ballon(b, x, y, c, gross):
    x, y = round(x), round(y)
    oval(b, x, y, 2 * gross, 2.6 * gross, c)
    b.setze(x - 1, y - 1, (255, 255, 255))
    b.setze(x, y + round(2.6 * gross) + 1, tuple(v * 3 // 4 for v in c))


def blume(x, y):
    w = math.atan2(y, x)
    r = math.hypot(x, y)
    return r <= 6.6 and (r < 1.8 or abs(math.sin(4 * w + math.pi / 2)) > 0.55 and r <= 6.6)


def stern(x, y):
    w = math.atan2(x, -y)
    s = (w + math.pi) % (2 * math.pi / 5) - math.pi / 5
    r = math.hypot(x, y)
    return r <= 7.4 * 0.42 / (0.42 * math.cos(s) + 0.62 * abs(math.sin(s)) + 1e-6) * 0.98 and r <= 7.6


def herz(x, y):
    y = -(y - 0.6) / 5.6
    x = x / 7.4
    return (x * x + y * y - 0.62) ** 3 - 1.1 * x * x * y ** 3 <= 0


BILD = (blume, stern, herz)
HELL = ((255, 170, 180), (255, 246, 180), (255, 180, 220))


def feuerwerk(b, f, k, u):
    """Aus der Mitte wächst das Bild auf, glitzert und verglüht; das Herz bleibt länger."""
    dauer = DAUER if k < 2 else 999
    if not 0 <= u < dauer:
        return
    r, c = 0.9 * u + 0.5, BALLONS[k][0]
    weg = max(0, (u - dauer + 14) / 14)
    gross = 1.0 if k < 2 else 1.0
    for y in range(-8, 9):
        for x in range(-11, 12):
            if not BILD[k](x / gross, y / gross):
                continue
            d = math.hypot(x, y)
            if d > r or weg > ((x * 7 + y * 13) % 11) / 11 or not 0 <= PLATZ_Y + y < 14:
                continue
            hell = d > r - 2 or (x * 5 + y * 3 + (f // 8) * 7) % 19 == 0
            q = (255, 255, 240) if hell else HELL[k] if d < 2.4 and k < 2 else c
            b.setze(PLATZ + x, PLATZ_Y + y, mischen(HIMMEL, q, 0.7) if weg > 0.5 else q)
    if u < 12:
        for i in range(10):
            w = i * math.pi / 5 + 0.2
            b.setze(PLATZ + (r + 2) * math.cos(w), PLATZ_Y + (r + 2) * 0.8 * math.sin(w), HELL[k])


def extra(bild, f, leer):
    winternacht(bild, leer, ((30, 1), (48, 12), (62, 7)), HIMMEL)
    weg = sum(f >= b[4] for b in BALLONS)
    if f >= 14:
        neu = any(0 <= f - t < 6 for t in (14, BALLONS[0][4], BALLONS[1][4], BALLONS[2][4]))
        grosse_ziffer(bild, "3210"[weg], 51, 0, (255, 250, 200) if neu else GOLD)
    froh = f >= BALLONS[2][4] + 10
    wirft = any(b[3] - 4 <= f < b[3] + 6 for b in BALLONS)
    hop = huepft(f, 2, 10) if froh else 1 if wirft else 0
    pfote = (MX + 4, 11 - hop)
    for k, (c, (bx, by), gross, los, platzt) in enumerate(BALLONS):
        wippt = 0.7 * math.sin(f * 0.13 + 2 * k)
        if f < los:                                     # noch an der Schnur
            y = by + wippt
            unten = y + 2.6 * gross + 1
            bild.linie(round(bx), round(unten) + 1, *pfote, FADEN)
            ballon(bild, bx, y, c, gross)
        elif f < platzt:
            p = wegpunkt(f, ((los, 0), (platzt, 1)))
            x, y = bx + (PLATZ - bx) * p, by + (PLATZ_Y - 1 - by) * p - 6 * p * (1 - p) * (k == 1)
            ballon(bild, x, max(2.6 * gross, y), c, gross)
            for q in range(3):                          # die Schnur weht hinterher
                bild.setze(round(x) - q // 2, round(max(2.6 * gross, y) + 2.6 * gross) + 2 + q, FADEN)
        feuerwerk(bild, f, k, f - platzt)
    maus(bild, MX, 13 - hop, f, schal=(110, 220, 255))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)

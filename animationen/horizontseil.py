"""Da ist nur eine lange weiße Linie, und die Maus steht darauf. Links kommt der Bär und rechts der Kater, sie heben die Linie an beiden Enden hoch und schwingen sie wie ein Springseil. Die Maus hüpft darüber, dann springt auch die kleine Tanne dazu, und zuletzt kommt der Mond vom Himmel und hüpft mit."""
import math

from szene import szene
from _beiwerk import frage
from _buehne import weich
from _figurinen import bogen
from _gestalten import maus
from _krimskrams import schneestaub, wegpunkt
from _raffen import gerafft
from _raritaeten import tannchen
from _sammelsurium import mond
from _truhe import katersitzt
from _wunderkammer import schaubaer

NAME = "horizontseil"
TITEL = "Die Linie zum Hüpfen"
MODELL = "Opus 5.6"

HIMMEL, LINIE, BODEN = (16, 22, 84), (246, 248, 255), (44, 56, 140)
HEBT, SCHWINGT, TAKT = 46, 70, 24                       # ein Schwung dauert 24 Bilder
TANNE, MOND, ENDE = SCHWINGT + 2 * 24 + 4, SCHWINGT + 4 * 24, 270
LX, RX = 10, 53                                         # die Hände


def hinten(bild, f, leer):
    p = 1 if f >= HEBT else 0
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
    leer.rechteck(0, 14, 64, 1, LINIE)
    if not p and f < HEBT:
        bild.rechteck(0, 14, 64, 1, LINIE)
    else:
        bild.rechteck(0, 14, 64, 2, BODEN)


def seil(f):
    """Höhe des Seils in der Mitte: 14 unten, 1 oben."""
    return 7.5 + 6.7 * math.cos(2 * math.pi * (f - SCHWINGT) / TAKT)


def sprung(f, hoch=3):
    """Alle hüpfen genau dann, wenn das Seil unten durchläuft."""
    if f < SCHWINGT + TAKT // 2:
        return 0
    u = ((f - SCHWINGT + 6) % TAKT) / 12
    return round(hoch * math.sin(math.pi * u)) if u < 1 else 0


def zeichne_seil(b, f):
    ly = 14 - 5 * weich(f, HEBT, SCHWINGT)
    mitte = seil(f) if f >= SCHWINGT else 14
    for x in range(LX, RX + 1):
        u = (x - (LX + RX) / 2) / ((RX - LX) / 2)
        y = ly + (mitte - ly) * (1 - u * u) ** 0.8
        b.setze(x, y, LINIE)
        if x > LX:                                      # keine Lücken, wo es steil ist
            u0 = (x - 1 - (LX + RX) / 2) / ((RX - LX) / 2)
            y0 = ly + (mitte - ly) * (1 - u0 * u0) ** 0.8
            for q in range(min(round(y), round(y0)) + 1, max(round(y), round(y0))):
                b.setze(x, q, LINIE)


def extra(bild, f, leer):
    if f >= HEBT:                                       # immer hinter den Figuren, so geht es nie durch ein Gesicht
        zeichne_seil(bild, f)
    # der Mond hängt am Himmel und kommt herunter
    if f < MOND:
        mond(bild, 45, 5, 4.3, f, mund="zu" if f < SCHWINGT else "froh")
    elif f < MOND + 14:
        x, y = bogen((f - MOND) / 14, 45, 5, 43, 9, 0.2)
        mond(bild, x, max(4, y), 4.3, f, mund="o")
    else:
        mond(bild, 43, 9 - sprung(f), 4.3, f, mund="froh")
    # die Tanne springt von oben dazu
    if f >= TANNE:
        u = (f - TANNE) / 9
        tannchen(bild, 21, 13 - sprung(f) if u >= 1 else round(-1 + 14 * u * u), f, augen="froh" if u >= 1 else "auf")
        schneestaub(bild, 21, 13, f - TANNE - 9, 3)
    # die Maus in der Mitte
    mx = wegpunkt(f, ((0, -5), (30, 31)))
    maus(bild, mx, 13 - sprung(f), f, schal=(90, 210, 255), links=24 < f < 40 and (f // 8) % 2 == 1)
    # Bär und Kater fassen die Linie an ihren Enden
    bx = wegpunkt(f, ((10, -6), (HEBT - 6, 5)))
    kx = wegpunkt(f, ((10, 70), (HEBT - 6, 58)))
    hand = round(2 * math.sin(2 * math.pi * (f - SCHWINGT) / TAKT)) if f >= SCHWINGT else 0
    if f < HEBT - 6:
        bild_y = 13 - (f // 4) % 2
    else:
        bild_y = 13
    schaubaer(bild, bx, bild_y, f, blick=1)
    katersitzt(bild, kx, bild_y, f, augen="auf")
    if f >= HEBT:
        ly = round(14 - 5 * weich(f, HEBT, SCHWINGT))
        bild.rechteck(LX - 1, ly - (hand > 0), 2, 2, (235, 180, 115))
        bild.rechteck(RX, ly - (hand > 0), 2, 2, (255, 245, 230))
    if 30 <= f < HEBT + 4:
        frage(bild, 31, 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)

"""Die Maus steht im hellen Schein der Straßenlaterne und muss nach Hause, doch vor ihr ist alles stockdunkel, zitternd kehrt sie um. Da zieht die Laterne ihren Fuß aus dem Schnee und hüpft neben ihr her und leuchtet ihr den ganzen Weg, bis vor die Tür ihres kleinen Hauses."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import draussen, weich
from _figurinen import zittern
from _gestalten import maus
from _raffen import gerafft
from _schmuckkasten import laterne
from _stell import weg

NAME = "laterne_geht_mit"
TITEL = "Die Laterne bringt die Maus heim"
MODELL = "Opus 5.6"

HIMMEL, DUNKEL = (52, 66, 150), (5, 7, 30)
START, HAUS, TUER = 10, 56, 53                          # Platz der Laterne, Haus der Maus
WACH, LOS, SPRUNG, N, ENDE = 92, 116, 15, 6, 254         # sechs Hüpfer
DA = LOS + N * SPRUNG                                   # 206
ZIEL = 42


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def haus(b, licht):
    for k in range(5):
        b.rechteck(HAUS - 2 - k, 3 + k, 5 + 2 * k, 1, (232, 60, 80))
    b.rechteck(HAUS - 5, 8, 11, 6, (255, 206, 130))
    b.rechteck(HAUS - 4, 9, 3, 5, (150, 70, 60) if not licht else (120, 50, 60))
    b.setze(HAUS - 2, 11, (255, 230, 120))
    b.rechteck(HAUS + 1, 9, 3, 3, (255, 240, 120) if licht else (50, 60, 120))


def dunkler(b, x, weit=0):
    """Nur um die Laterne herum ist es hell."""
    for py in range(16):
        for px in range(64):
            d = math.hypot(px - x, (py - 7) * 1.15) - weit
            if d > 12.5:
                p = 0.45 if d < 15.5 else 0.82
                c = b.px[py][px]
                b.px[py][px] = tuple(round((v + (w - v) * p) / 6) * 6 for v, w in zip(c, DUNKEL))


def lampe(f):
    """Ort und Höhe der Laterne."""
    if f < LOS:
        return START, 0
    n, v = divmod(min(f, DA - 1) - LOS, SPRUNG)
    p = min(1, v / (SPRUNG - 4))
    schritt = (ZIEL - START) / N
    if f >= DA:
        return ZIEL, 0
    return START + schritt * (n + p), 2 * math.sin(math.pi * p)


MAUS = ((0, 18), (30, 18), (50, 27), (68, 27), (80, 18), (LOS + 3, 18), (DA + 2, 49), (DA + 6, 49), (DA + 14, TUER))


def extra(bild, f, leer):
    x, hoch = lampe(f)
    licht = f >= DA + 18
    haus(bild, licht)
    if f >= LOS:                                        # Löcher im Schnee, wo ihr Fuß stand
        for k in range(min(N, (f - LOS) // SPRUNG + 1)):
            bild.rechteck(round(START + (ZIEL - START) / N * k) - 1, 14, 3, 1, (150, 166, 214))
    # die Maus
    mx, laeuft, links = weg(f, MAUS)
    bang = 50 <= f < 68
    if f < DA + 14:
        zurueck = links or bang and f > 62
        schaut = 80 <= f < LOS + 4                      # schaut zur Laterne hinauf
        maus(bild, mx + (zittern(f) if bang else 0), 13 - (1 if laeuft and (f // 3) % 2 else 0), f, links=zurueck or schaut)
    dunkler(bild, x, 7 * weich(f, DA + 18, DA + 30))
    for z in leer.px:                                   # Anfang und Ende: Nacht ohne Licht
        for px in range(64):
            z[px] = (12, 18, 54)
    leer.rechteck(0, 14, 64, 2, (42, 48, 78))
    if licht:                                           # das Fenster leuchtet selbst
        bild.rechteck(HAUS + 1, 9, 3, 3, (255, 240, 120))
    if bang and f >= 52:
        ausruf(bild, 29, 3)
    # die Laterne
    if f < WACH:
        augen = "ohne"
    elif f < WACH + 5:
        augen = "zu"
    elif f >= DA + 24:
        augen = "froh"
    else:
        augen = "auf"
    ruck = zittern(f) if LOS - 12 <= f < LOS - 2 else 0
    y = 13 - round(hoch)
    laterne(bild, round(x) + ruck, y, f, augen)
    if LOS - 12 <= f < LOS + 8:                         # Schneekrümel am Fuß
        for k, (dx, dy) in enumerate(((-3, 0), (3, 0), (-4, 1), (-5, 0))):
            bild.setze(START + dx, 13 - dy - (f // 3 + k) % 2, (240, 246, 255))
    if f >= DA + 24:
        herz(bild, 49, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)

"""Das Kind sitzt auf dem Schlitten und hält einen großen Papierdrachen an der Schnur, da kommt ein kräftiger Wind auf, der Drachen steigt, und ab geht die Fahrt über den Schnee. Immer schneller saust es dahin, bis der Drachen oben in einer Tanne hängen bleibt wie ein Weihnachtsstern und das Kind lachend im Schneehaufen landet."""
import math

from szene import szene
from _form import strich, zeichen
from _gestalten import huepft
from _krimskrams import puffchen, wegpunkt
from _neubau import SCHATTEN, SCHNEE, TAG, WEISS, DUNKEL, kind, windstriche
from _raffen import gerafft
from _rappelkiste import rodel
from _setzkasten import herzchen, tanne

NAME = "drachenschlitten"
TITEL = "Der Drachenschlitten"
MODELL = "Opus 5.6"

ROT, GELB, BLAU, GRUEN, FERN = (240, 50, 70), (255, 214, 50), (40, 100, 240), (60, 200, 110), (70, 130, 206)
PUSTET, STEIGT, FAEHRT, WINDIG, TANNE_, HAENGT, LANDET, LACHT, ENDE = 20, 28, 48, 74, 130, 148, 158, 172, 212
KX = 13


def drachen(b, x, y, f, schweif=1):
    """Papierdrachen: Raute in vier Farben, 9 breit und 9 hoch, mit Schleifenschwanz; (x, y) = Mitte."""
    x, y = round(x), round(y)
    for r in range(-4, 5):
        h = 4 - abs(r)
        for q in range(-h, h + 1):
            c = (ROT if q < 0 else GELB) if r < 0 else (GELB if q < 0 else ROT)
            b.setze(x + q, y + r, WEISS if q == 0 or r == 0 else c)
    if schweif:                                         # der Schwanz mit bunten Schleifchen weht nach hinten unten
        for k in range(8):
            sx, sy = x + 0.4 * k + 1.2 * math.sin(k * 0.9 - f * 0.4), y + 5 + k * 0.8
            if sy < 14:
                b.setze(sx, sy, WEISS)
                if k % 3 == 1:
                    b.rechteck(round(sx) - 1, round(sy), 3, 1, (BLAU, GRUEN, ROT)[k // 3])


def fahrt(f):
    """Wie weit die Landschaft vorbeigezogen ist: erst langsam, dann immer schneller, dann bremst sie."""
    if f < FAEHRT:
        return 0
    u = min(f, HAENGT) - FAEHRT
    w = 0.4 * u + 0.0095 * u * u
    v = 0.4 + 0.019 * (HAENGT - FAEHRT)
    if f > HAENGT:
        w += v * 5 * (1 - math.exp(-(f - HAENGT) / 5))
    return w


def landschaft(b, w):
    b.rechteck(0, 0, 64, 13, TAG)
    b.rechteck(0, 13, 64, 3, SCHNEE)
    b.rechteck(0, 15, 64, 1, SCHATTEN)
    for k in range(3):
        tanne(b, round(k * 35 + 18 - w * 0.7) % 105 - 16, 12, FERN, False)
    for k in range(3):
        b.rechteck(round(k * 28 - w) % 84 - 10, 14, 6, 1, SCHATTEN)


def grosse_tanne(b, x):
    for k, h in enumerate((0, 1, 2, 1, 2, 3, 4, 3, 4, 5, 6)):
        b.rechteck(x - h, 2 + k, 2 * h + 1, 1, (0, 140, 80))
        if k in (2, 6, 10):
            b.rechteck(x - h, 2 + k, 2, 1, WEISS)
            b.rechteck(x + h - 1, 2 + k, 2, 1, WEISS)
    b.rechteck(x - 1, 13, 3, 1, (170, 100, 70))


def extra(bild, f, leer):
    w = fahrt(f)
    landschaft(bild, w)
    landschaft(leer, w)
    tx = 48 + (fahrt(ENDE) - w)
    if tx < 74:
        grosse_tanne(bild, round(tx))
    # der Drachen
    if f < HAENGT:
        dx = wegpunkt(f, ((STEIGT, 26), (FAEHRT, 44))) + 1.2 * math.sin(f * 0.21)
        dy = wegpunkt(f, ((STEIGT, 9), (FAEHRT, 4))) + (0.7 * math.sin(f * 0.33) if f > FAEHRT else 0)
        if f > TANNE_:
            dx += (48 - dx) * min(1, (f - TANNE_) / (HAENGT - TANNE_))
        dy = max(4, dy)
    else:
        dx, dy = tx, 4
    kx = KX if f < HAENGT else wegpunkt(f, ((HAENGT, KX), (LANDET, 25)))
    if f < LANDET:                                      # die Schnur von der Hand zum Drachen
        strich(bild, [(kx + 5, 7), (dx, dy)], (250, 250, 220))
    drachen(bild, dx, dy, f, schweif=f >= STEIGT and f < HAENGT)
    # der Schlitten mit dem Kind
    if f < LANDET:
        rumpel = (f // 3) % 2 if FAEHRT < f < HAENGT else 0
        rodel(bild, kx, 13, 13, (200, 90, 40))
        kind(bild, kx - 1, 12 - rumpel, f, beine=False, arme="vor", froh=f > FAEHRT + 10, mund="lacht" if f > FAEHRT + 10 else "")
        if f > FAEHRT + 6:
            for k in range(3):                          # Schnee stiebt hinter dem Schlitten auf
                bild.rechteck(round(kx) - 9 - (f * 2 + 5 * k) % 7, 12 - (f + 2 * k) % 4, 2, 1, WEISS)
        if f > WINDIG:
            windstriche(bild, f, 0, 63, (1, 10), farbe=(200, 228, 255), tempo=3)
    # Schneehaufen, aus dem das Kind herausschaut
    hx = round(24 + (fahrt(ENDE) - w))
    if hx < 76 and f > HAENGT - 14:
        if f >= LANDET:
            rodel(bild, hx - 13, 13, 9, (200, 90, 40))  # der Schlitten bleibt daneben stehen
            puffchen(bild, hx, 9, f - LANDET, WEISS, 13, 16)
            froh = f >= LACHT
            kind(bild, hx, 15 - (huepft(f, 1, 7) if froh else 0), f, beine=False, froh=froh, mund="lacht" if froh else "o", arme="hoch" if froh else "")
        for r, n in enumerate((9, 13, 17, 19)):
            bild.rechteck(hx - n // 2, 10 + r, n, 1, WEISS if r < 2 else SCHNEE)
    if PUSTET <= f < WINDIG:                          # der Wind kommt auf
        windstriche(bild, f, 14, 63, (1, 5), tempo=2.4)
    if f >= LACHT:
        herzchen(bild, 36, 0 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 196)

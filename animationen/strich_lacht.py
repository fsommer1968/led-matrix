"""Da ist nur ein langer weißer Strich, und die Maus spaziert darauf. Er hebt sich an einem Ende, und sie rutscht hinunter, er hängt in der Mitte durch, und sie schaukelt darin wie in einer Hängematte. Da gehen darüber zwei große Augen auf, denn der Strich ist ein Mund, und er lacht sie an, bis sie hüpft."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _form import oval
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _schwenk import flaeche
from _stell import zu

NAME = "strich_lacht"
TITEL = "Nur ein Strich"
MODELL = "Opus 5.6"

GRUND, WEISS, DUNKEL = (20, 34, 122), (255, 255, 255), (24, 14, 50)
X0, X1, M = 9, 54, 31.5                                 # der Strich und seine Mitte
KIPPT, RUTSCHT, GERADE, SINKT, HAENGT, AUGEN, LACHT, ENDE = 36, 48, 80, 92, 110, 152, 176, 256
BLAU = (52, 92, 214)                                    # so blau wird das große runde Gesicht


def hinten(bild, f, leer):
    flaeche(leer, GRUND)
    flaeche(bild, GRUND)
    r = weich(f, AUGEN + 4, AUGEN + 22)                 # um Augen und Mund wächst ein großes rundes Gesicht
    if r > 0:
        oval(bild, M, 6.5, 31 * r, 12 * r, BLAU)
    for k, (x, v) in enumerate(((3, 0.17), (17, 0.13), (29, 0.2), (44, 0.15), (60, 0.18))):  # es schneit ein wenig
        y = (7 * k + f * v) % 18 - 1
        if r < 0.1 or abs(x - M) > 27:
            bild.setze(x + round(math.sin(f * 0.06 + k)), y, (190, 204, 250))


def hoehe(f, x):
    """Zeile des Strichs an der Spalte x."""
    q = (x - M) / (M - X0)
    schraeg = weich(f, KIPPT, RUTSCHT) - weich(f, GERADE - 8, GERADE + 4)
    tief = weich(f, SINKT, HAENGT)
    lach = 0.8 * math.sin((f - LACHT) * 0.7) if f >= LACHT else 0
    y = 12 - 8 * schraeg * (1 - q) / 2
    return y + tief * (1 - 6.4 * q * q + lach * (1 - q * q))


def extra(bild, f, leer):
    ab = max(0, 1 - f / 8)
    for x in range(X0, X1 + 1):
        if (x - X0) / (X1 - X0) <= 1 - ab:              # am Anfang zieht er sich von links nach rechts
            y = round(hoehe(f, x))
            bild.rechteck(x, y, 1, 2, WEISS)
    # die Maus: läuft, rutscht, schaukelt, hüpft
    schaukelt = 6 * math.sin((f - HAENGT) * 0.14) * math.exp(-(f - HAENGT) / 40) if f >= HAENGT else 0
    mx = wegpunkt(f, ((8, X0 + 3), (KIPPT - 6, 22), (RUTSCHT - 2, 20), (GERADE - 8, 49), (SINKT, 47), (HAENGT, M + 1))) + schaukelt
    froh = f >= LACHT + 6
    if f >= 8:
        my = min(hoehe(f, mx - 2), hoehe(f, mx + 1)) - 1
        maus(bild, mx, round(my) - (huepft(f, 2, 9) if froh else 0), f, links=GERADE + 4 <= f < HAENGT or HAENGT <= f < AUGEN and math.cos((f - HAENGT) * 0.14) < 0, schal=(255, 110, 170))
    # zwei Augen gehen auf, und der Strich wird zum Mund
    if f >= AUGEN:
        auf = weich(f, AUGEN, AUGEN + 12)
        for s in (-1, 1):
            ex = round(M + 0.5 + s * 14)
            if auf < 0.3 or zu(f, 60, 50) or froh and (f // 12) % 4 == 3:
                bild.rechteck(ex - 3, 3, 6, 1, WEISS)
            else:
                oval(bild, ex - 0.5, 3, 3, 3 * auf, WEISS)
                bild.rechteck(ex - 1 - s, 3 if auf < 1 else 3, 2, 3 if auf == 1 else 1, DUNKEL)
        if f >= LACHT:                                  # rote Backen
            for x in (X0 - 1, X1 + 1):
                oval(bild, x, 10, 2, 1, (255, 110, 150))
    if AUGEN + 8 <= f < LACHT + 4:
        ausruf(bild, 32, 1)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 210)

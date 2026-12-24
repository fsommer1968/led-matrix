"""Ein Bleistift zieht eine weiße Linie, und die Maus läuft darauf hinterher, bis die Linie einfach aufhört und sie vor dem Nichts steht. Sie stampft auf, da zeichnet der Stift weiter, erst einen Hügel zum Rutschen und dann in lauter Zacken hinauf und wieder herunter, und auf einmal ist es ein Christbaum, und seine Lichter gehen an."""
import math

from szene import szene
from _beiwerk import frage
from _buehne import weich
from _figurinen import stern
from _gestalten import huepft, maus
from _raffen import gerafft
from _setzkasten import herzchen
from _spielkiste import vieleck
from _stell import mischen

NAME = "linienbaum"
TITEL = "Wohin die Linie läuft"
MODELL = "Opus 5.6"

GRUND, LINIE = (28, 52, 120), (255, 255, 255)
WEG = [(-2, 13), (15, 13), (18, 12.4), (21, 10), (24, 7.4), (26, 7), (28, 7.6), (31, 10.4), (34, 12.4), (37, 13), (43, 13),
       (50, 13), (50, 11), (43, 11), (47, 8), (45, 8), (49, 5), (47, 5), (52, 1), (57, 5), (55, 5), (59, 8), (57, 8), (61, 11), (54, 11), (54, 13), (66, 13)]
LAENGEN = [0.0]
for (a, b), (c, d) in zip(WEG, WEG[1:]):
    LAENGEN.append(LAENGEN[-1] + math.hypot(c - a, d - b))
HALT, HUEGEL, BAUM = LAENGEN[1], LAENGEN[9], LAENGEN[-1]
ENDE1, RATLOS, STAMPFT, WEITER, HOCH, LOS, FERTIG, GRUEN, LICHT, ENDE = 40, 56, 72, 96, 122, 126, 178, 182, 198, 254


def ort(s):
    """Punkt auf dem Weg nach der Länge s."""
    s = min(BAUM, max(0, s))
    for k in range(len(WEG) - 1):
        if s <= LAENGEN[k + 1]:
            p = (s - LAENGEN[k]) / (LAENGEN[k + 1] - LAENGEN[k])
            return WEG[k][0] + (WEG[k + 1][0] - WEG[k][0]) * p, WEG[k][1] + (WEG[k + 1][1] - WEG[k][1]) * p
    return WEG[-1]


def hoehe(x):
    """Zeile der Linie an der Spalte x (bis zum Fuß des Baums)."""
    for (a, b), (c, d) in zip(WEG[:10], WEG[1:11]):
        if a <= x <= c:
            return b + (d - b) * (x - a) / (c - a)
    return 13


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, GRUND)


def stift(b, x, y):
    """Bleistift, steil nach oben gehalten, die Spitze bei (x, y)."""
    x, y = round(x), round(y)
    b.setze(x, y, (255, 255, 255))
    for k in range(1, 12):
        c = (255, 224, 176) if k < 3 else (255, 190, 40) if k < 9 else (200, 210, 235) if k == 9 else (255, 130, 160)
        d = (k + 1) // 2
        b.rechteck(x + d, y - k, 1 if k == 1 else 2 if k == 2 else 3, 1, c)
        if 3 <= k < 9:
            b.setze(x + d + 2, y - k, (226, 130, 30))


def extra(bild, f, leer):
    # wie weit ist der Stift?
    if f < WEITER:
        s = HALT * weich(f, 6, ENDE1)
    elif f < LOS:
        s = HALT + (HUEGEL - HALT) * weich(f, WEITER, HOCH)
    else:
        s = HUEGEL + (BAUM - HUEGEL) * weich(f, LOS, FERTIG)
    if f >= GRUEN:                                      # der Umriss füllt sich von unten her mit Grün
        zeile = 11 - 11 * min(1, (f - GRUEN) / 12)
        ecken = [(x, y) for x, y in WEG[12:25]]
        from _fundus import ebene
        e = ebene()
        vieleck(e, ecken, (0, 150, 74))
        for y in range(16):
            for x in range(42, 63):
                if e.px[y][x] and y >= zeile:
                    bild.setze(x, y, e.px[y][x])
    if f >= GRUEN:
        bild.rechteck(51, 12, 3, 2, (196, 116, 70))     # der Stamm
    n = round(s * 2)
    for k in range(n + 1):
        x, y = ort(k / 2)
        bild.setze(x, y, LINIE)
    if f >= LICHT:
        for k, (x, y, c) in enumerate(((47, 10, (255, 80, 90)), (52, 10, (255, 220, 70)), (56, 10, (90, 200, 255)), (49, 7, (255, 130, 220)), (54, 7, (255, 150, 60)), (52, 5, (110, 240, 140)))):
            if f >= LICHT + 4 * k:
                bild.rechteck(x, y - 1, 2, 2, c if (f // 8 + k) % 3 else mischen(c, (255, 255, 255), 0.6))
        if f >= LICHT + 24:
            stern(bild, 52, 2)
    # der Stift: zieht, ruht ein Stück weiter oben, zeichnet weiter und geht
    x, y = ort(s)
    if ENDE1 <= f < WEITER:
        weg = weich(f, ENDE1, ENDE1 + 12) * (1 - weich(f, WEITER - 10, WEITER))
        stift(bild, x + 26 * weg, y - 7 * weg)
    elif f < FERTIG:
        stift(bild, x, y)
    else:
        stift(bild, x + 1.2 * (f - FERTIG), y - 0.6 * (f - FERTIG))
    # die Maus läuft auf der Linie hinterher, steigt auf den Hügel und rutscht hinunter
    if f < WEITER + 8:
        mx = -6 + 18 * weich(f, 12, ENDE1 + 10)
        hops = huepft(f, 2, 6) if STAMPFT <= f < STAMPFT + 18 else 0
        maus(bild, mx, 12 - hops, f)
        if RATLOS <= f < STAMPFT:
            frage(bild, 12, 1)
        if STAMPFT <= f < STAMPFT + 18:
            for d in (-5, 5):
                bild.setze(mx + d, 11 - (f // 3) % 2, (255, 214, 60))
    else:
        mx = 12 + 13 * weich(f, WEITER + 8, LOS + 6) + 13 * weich(f, LOS + 10, LOS + 28)
        froh = f >= LICHT + 26
        maus(bild, mx, round(hoehe(mx)) - 1 - (huepft(f, 2, 10) if froh else 0), f, zu_=froh and (f // 10) % 2 == 0)
        if LOS + 12 <= f < LOS + 24:
            for k in range(3):
                bild.setze(mx - 5 - k * 2, hoehe(mx) - 5 - k, (190, 210, 255))
        if froh:
            herzchen(bild, 40, 0 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)

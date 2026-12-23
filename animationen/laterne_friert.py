"""Die Straßenlaterne zittert vor Kälte und ihr Licht flackert, da wickelt ihr die Maus einen langen Ringelschal um den ganzen Pfahl. Zum Dank beugt sich die Laterne tief hinunter und wärmt die Maus mit ihrem Licht wie mit einem Zelt."""
import math

from szene import szene
from _buehne import draussen, huepft, weich
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _stell import mischen, zu

NAME = "laterne_friert"
TITEL = "Ein Schal für die Laterne"
MODELL = "Opus 5.6"

NACHT = (16, 26, 92)
EISEN, EISEN_H = (110, 122, 186), (170, 182, 236)
GLAS, GLAS_M = (255, 220, 90), (150, 130, 110)
SCHAL = ((240, 50, 70), (255, 250, 245))
FUSS = 24                                               # Spalte des Pfahls
WICKELT, FERTIG, WARM, BEUGT, UNTEN, ENDE = 56, 126, 134, 156, 186, 254
FLOCKEN = tuple(((k * 23) % 64, (k * 7) % 16) for k in range(9))


def bahn(p, t):
    """Punkt auf dem Pfahl: t von 0 (Fuß) bis 1 (Kopf); p = wie weit sich die Laterne nach rechts beugt."""
    if p <= 0.01:
        return FUSS, 13 - 7 * t
    # gerades Stück unten, dann ein Bogen nach rechts
    x = FUSS + 19 * p * t ** 1.7
    y = 13 - 7 * t + p * (1.6 * t ** 4) - 3.2 * p * math.sin(math.pi * t) * 0.6
    return x, y


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for k, (x, y) in enumerate(FLOCKEN):                # ruhiger Schneefall
        yy = (y + f * 0.12) % 15
        if yy < 13.5:
            bild.setze((x + 1.5 * math.sin(f * 0.04 + k)) % 64, yy, (190, 204, 246))


def kopf(b, x, y, f, licht, froh, zittert):
    """Laternenkopf 9 breit, 6 hoch, mit Gesicht; (x, y) = Mitte unten."""
    x, y = round(x), round(y)
    b.rechteck(x - 4, y - 5, 9, 1, EISEN)               # Dach mit Schneehaube
    b.rechteck(x - 3, y - 6, 7, 1, (240, 246, 255))
    c = mischen(GLAS_M, GLAS, licht)
    b.rechteck(x - 3, y - 4, 7, 4, c)
    b.rechteck(x - 2, y, 5, 1, EISEN)
    k = (50, 26, 60)
    if froh and (f // 11) % 2 or zu(f, 50, 11):
        b.rechteck(x - 2, y - 3, 2, 1, k)
        b.rechteck(x + 1, y - 3, 2, 1, k)
    else:
        b.setze(x - 2, y - 3, k)
        b.setze(x + 2, y - 3, k)
    if zittert:                                         # klappernder Mund
        w = (f // 3) % 2
        for q in range(-1, 2):
            b.setze(x + q, y - 1 - (q + w) % 2 * 0, k if (q + w) % 2 else (255, 255, 255))
    elif froh:
        b.setze(x - 2, y - 2, (255, 130, 90))
        b.setze(x + 2, y - 2, (255, 130, 90))
        b.rechteck(x - 1, y - 1, 3, 1, (200, 50, 50))
    else:
        b.rechteck(x - 1, y - 1, 3, 1, k)


def extra(bild, f, leer):
    p = weich(f, BEUGT, UNTEN)
    friert = f < FERTIG
    zittert = friert and f > 8
    dx = (1 if (f // 2) % 2 else 0) if zittert and f % 40 < 26 else 0
    licht = 1.0
    if friert:
        licht = (0.15, 0.7, 0.35, 0.9)[(f // 5) % 4]
    elif f < WARM + 6:
        licht = 0.8
    # der Lichtkegel, zuletzt wie ein Zelt über der Maus
    kx, ky = bahn(p, 1)
    kx += dx
    if f >= WARM:
        weit = 5 if p < 0.5 else 8
        zelt = mischen(NACHT, (255, 214, 100), 0.62)
        for y in range(round(ky) + 1, 14):
            h = 2 + (weit - 2) * (y - ky) / (14 - ky)
            for x in range(round(kx - h), round(kx + h) + 1):
                if p > 0.5 or abs(x - FUSS) > 0:
                    bild.setze(x, y, zelt)
        bild.rechteck(round(kx) - weit, 14, 2 * weit + 1, 1, (255, 244, 200))
    # der Pfahl, vom Schal umwickelt
    gewickelt = 0 if f < WICKELT else min(1, (f - WICKELT) / (FERTIG - WICKELT))
    n = 34
    for k in range(n + 1):
        t = k / n
        x, y = bahn(p, t)
        x += dx * t
        if t <= gewickelt * 0.94 and k > 2:
            hoch = round(13 - 7 * t)
            c = SCHAL[(hoch // 2) % 2]
            bild.rechteck(round(x) - 1, round(y), 3, 1, c)
            if p > 0.3 and t > 0.45:
                bild.rechteck(round(x), round(y) - 1, 2, 3, c)
        else:
            bild.setze(x, y, EISEN if k % 9 else EISEN_H)
    bild.rechteck(FUSS - 2, 13, 5, 1, EISEN)
    if gewickelt >= 1:                                  # ein Zipfel weht
        w = (f // 9) % 2
        ex, ey = bahn(p, 0.5)
        for q in range(4):
            bild.rechteck(round(ex) - 2 - q, round(ey) + 1 + (q + w) % 2 * (q > 1), 1, 2, SCHAL[(q // 2) % 2])
    kopf(bild, kx, ky, f, licht, froh=f >= WARM, zittert=zittert)
    # die Maus
    if f < WICKELT:
        x = 66 - 36 * weich(f, 14, WICKELT)
        y = 13
        links = True
    elif f < FERTIG:                                    # sie läuft um den Pfahl herum nach oben
        g = (f - WICKELT) / (FERTIG - WICKELT)
        w = g * math.pi * 7
        x = FUSS + 6 * math.cos(w)
        y = 13 - 4 * g
        links = math.sin(w) > 0
        if math.sin(w) > 0.2 and abs(math.cos(w)) < 0.8:   # hinter dem Pfahl
            x = None
    elif f < WARM + 8:
        g = (f - FERTIG) / (WARM + 8 - FERTIG)
        x, y, links = FUSS - 6 + 25 * g, 9 + 4 * g - 6 * g * (1 - g), False
    else:
        x, y, links = FUSS + 19, 13, f < UNTEN
    if x is not None:
        if f > UNTEN + 10:
            y -= huepft(f, 1, 10) if f < UNTEN + 30 else 0
        maus(bild, x, y, f, links=links, zu_=f > UNTEN + 30 and (f // 20) % 3 > 0)
        if f < WICKELT:                                 # sie bringt das Wollknäuel mit
            bild.rechteck(round(x) - 6, 11, 3, 3, SCHAL[0])
            bild.setze(round(x) - 5, 12, SCHAL[1])
    if f > UNTEN + 12:
        herzen(bild, f, UNTEN + 12, ((54, 6), (30, 3)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

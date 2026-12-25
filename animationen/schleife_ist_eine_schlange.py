"""Um das große rote Paket ist ein grünes Band mit einer dicken Schleife gebunden, und die Maus zieht daran. Da macht die Schleife zwei Augen auf, und das ganze Band kriecht davon, denn es ist eine lange Schlange. Nun geht der Deckel auf, und darin ist ein riesiger Käse, und die Schlange schaut noch einmal vorbei und freut sich mit der Maus."""
from szene import szene
from _form import zeichen
from _gestalten import huepft, maus, wurf
from _krimskrams import wegpunkt
from _raffen import gerafft
from _rappelkiste import stube
from _setzkasten import herzchen

NAME = "schleife_ist_eine_schlange"
TITEL = "Die Schleife ist eine Schlange"
MODELL = "Opus 5.6"

WAND = (44, 62, 140)
GRUEN, GRUEN_H, GRUEN_D = (60, 214, 96), (170, 255, 150), (20, 130, 70)
KOMMT, ZIEHT, WACH, SCHRECK, KRIECHT, WEG, AUF, KAESE, ZURUECK, DA, ENDE = 8, 40, 70, 80, 100, 186, 192, 202, 218, 240, 304
X0, X1, Y0, Y1 = 22, 40, 5, 13                          # das Paket


def strecke(ecken):
    """Alle Bildpunkte entlang der Ecken, lückenlos."""
    orte = [ecken[0]]
    for (x0, y0), (x1, y1) in zip(ecken, ecken[1:]):
        n = max(abs(x1 - x0), abs(y1 - y0))
        for k in range(1, n + 1):
            orte.append((x0 + round((x1 - x0) * k / n), y0 + round((y1 - y0) * k / n)))
    return orte


#        das Band: quer über das Paket, senkrecht hinauf, oben zwei Schlaufen; der Kopf liegt auf der rechten
BAND = strecke([(22, 9), (39, 9), (31, 9), (31, 12), (31, 4), (28, 1), (25, 1), (25, 4), (31, 4), (34, 1), (37, 1), (38, 3)])
WEGE = BAND + strecke([(38, 3), (43, 6), (43, 12), (130, 12)])[1:]
LANG = len(BAND)


def schlange(b, s, wach):
    """Der Leib liegt auf WEGE[s - LANG … s], zwei Bildpunkte dick; schläft sie, ist sie ein glattes Band."""
    for i in range(max(0, s - LANG), min(s, len(WEGE))):
        x, y = WEGE[i]
        b.rechteck(x, y, 2, 2, GRUEN_H if wach and (i // 2) % 4 == 0 else GRUEN)
    return WEGE[min(len(WEGE), s) - 1]


def kopf(b, x, y, f, links=False, froh=False):
    """Schlangenkopf von der Seite, 6 breit und 5 hoch, linke Spalte x, unterste Zeile y."""
    def p(dx, dy, w, h, c):
        b.rechteck(x + (5 - dx - w + 1 if links else dx), y + dy, w, h, c)
    p(0, -3, 6, 4, GRUEN)
    p(1, -4, 4, 1, GRUEN)
    if f % 50 in (4, 5, 6) or froh and (f // 9) % 2:
        p(2, -2, 2, 1, GRUEN_D)
    else:
        p(2, -3, 2, 2, (255, 255, 255))
        p(3, -3, 1, 2, (20, 14, 40))
    p(3, 0, 3, 1, GRUEN_D)
    if (f // 6) % 3 == 0:
        p(6, -1, 2, 1, (255, 90, 120))


def paket(b, offen):
    b.rechteck(X0, Y0, X1 - X0 + 1, Y1 - Y0 + 1, (206, 40, 66))
    if not offen:
        deckel(b, X0 - 1, Y0)


def deckel(b, x, y):
    b.rechteck(x, y, X1 - X0 + 3, 2, (240, 80, 100))


def extra(bild, f, leer):
    stube(bild, leer, WAND)
    if f >= KAESE - 8:                                  # der Käse schaut heraus
        y = round(wegpunkt(f, ((KAESE - 8, 6), (KAESE + 6, 0))))
        for r in range(7):
            b0 = max(X0 + 2, X0 + 12 - 3 * r)
            bild.rechteck(b0, y + r, X1 - 1 - b0, 1, (255, 214, 60))
        for dx, dy in ((12, 2), (7, 4), (14, 5)):
            bild.rechteck(X0 + dx, y + dy, 2, 1, (220, 146, 30))
    paket(bild, f >= AUF)
    if AUF <= f < AUF + 16:                             # der Deckel fliegt nach hinten weg
        p = (f - AUF) / 16
        x, y = wurf(p, X0 - 1, Y0, X0 + 16, -4, 2)
        deckel(bild, round(x), round(y))
    s = LANG if f < KRIECHT else LANG + round(wegpunkt(f, ((KRIECHT, 0), (WEG, LANG + 40))))
    wach = f >= WACH
    if f < WEG:
        zucken = -1 if ZIEHT <= f < WACH and (f // 4) % 2 else 0
        x, y = schlange(bild, s, wach)
        if zucken:
            bild.rechteck(X0 - 2, 9, 2, 2, GRUEN)       # die Maus zieht das Ende heraus
        if wach:
            kopf(bild, x, y + 1, f)
    mx = wegpunkt(f, ((KOMMT, 2), (ZIEHT - 6, 17), (SCHRECK, 17), (SCHRECK + 14, 9), (KAESE + 14, 9), (KAESE + 26, 16)))
    hop = 0
    if SCHRECK <= f < SCHRECK + 14:
        hop = huepft(f - SCHRECK, 2, 14)
    elif KOMMT <= f < ZIEHT - 6 or KAESE + 14 <= f < KAESE + 26:
        hop = (f // 4) % 2
    elif f >= KAESE:
        hop = huepft(f, 2, 10)
    maus(bild, mx - (1 if ZIEHT <= f < WACH and (f // 4) % 2 else 0), 13 - hop, f, schal=(255, 214, 60))
    zeichen(bild, f, "ausruf", SCHRECK, 18, 8, 0, (255, 230, 90))
    if f >= ZURUECK:                                    # die Schlange schaut noch einmal herein
        x = round(wegpunkt(f, ((ZURUECK, 66), (DA, 48))))
        for dx in range(5, 66 - x):
            bild.rechteck(x + dx, 12, 1, 2, GRUEN_H if (dx // 2) % 4 == 0 else GRUEN)
        kopf(bild, x, 12 - (1 if f >= DA and (f // 7) % 2 else 0), f, links=True, froh=True)
    if f >= DA + 6:
        herzchen(bild, 50, (f // 12) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)

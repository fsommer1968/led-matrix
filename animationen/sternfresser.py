"""Der dicke Mond am Silvesterhimmel hat Hunger und saugt einen Stern nach dem anderen in seinen Mund, bis der Himmel leer ist und seine Backen kugelrund sind. Da bekommt er Schluckauf, und bei jedem Hicks fliegt ein Stern wieder heraus und platzt als buntes Feuerwerk, bis alle wieder an ihrem Platz funkeln."""

from szene import szene
from _brotdose import himmelsfeuer
from _buehne import scheibe
from _neubau import WEISS
from _form import mal
from _stell import zu

NAME = "sternfresser"
TITEL = "Der hungrige Mond"
MODELL = "Opus 5.6"

HIMMEL = (20, 30, 104)
MOND, MOND_D, DUNKEL = (255, 232, 150), (224, 188, 104), (90, 44, 70)
STERNE = ((26, 5), (37, 9), (47, 4), (58, 9))
FRISST = (26, 46, 66, 86)
SATT, HICKS, ENDE = 104, (122, 140, 158, 176), 224
FARBEN = ((255, 90, 110), (110, 220, 255), (130, 240, 130), (255, 130, 220))
ZURUECK = 196
MX, MY = 10, 7


def grosser_stern(b, x, y, farbe=(255, 214, 60)):
    """Funkelnder Stern mit vier langen und vier kurzen Strahlen, 7 breit und 7 hoch, um (x, y)."""
    mal(b, round(x) + 0.5, round(y) + 3, ["...s...", "...s...", "..sss..", "sswwwss", "..sss..", "...s...", "...s..."], {"s": farbe, "w": (255, 250, 210)})


def mond(b, x, y, r, f, augen="auf", mund=0, backen=0.0):
    """Mond von vorn mit Kratern und Gesicht; mund = Höhe des offenen Munds, -1 = lacht; backen 0 bis 1."""
    x, y = round(x), round(y)
    scheibe(b, x, y, r, MOND)
    for dx, dy, q in ((-4, -4, 1), (4, -5, 0), (-5, 2, 0), (3, 5, 1)):  # Krater
        b.rechteck(x + dx, y + dy, 1 + q, 1 + q, MOND_D)
    if backen > 0:                                      # dicke Backen
        for s in (-1, 1):
            scheibe(b, x + s * 5, y + 2, 1 + 1.8 * backen, MOND)
            scheibe(b, x + s * 5, y + 2, 0.6 + 0.8 * backen, (255, 176, 130))
    zu_ = augen == "zu" or augen == "auf" and zu(f, 54, 16)
    for s in (-1, 1):
        ex = x + 2 * s + (s > 0) - (s < 0)
        if zu_ or augen == "froh" and (f // 9) % 2:
            b.rechteck(ex - 1, y - 2, 2, 1, DUNKEL)
        elif augen == "weit":
            b.rechteck(ex - 1, y - 4, 3, 3, WEISS)
            b.rechteck(ex, y - 3, 1, 2, DUNKEL)
        else:
            b.rechteck(ex, y - 3, 1, 2, DUNKEL)
    if mund > 0:
        w = 2 if mund < 3 else 3
        b.rechteck(x - w + 1, y + 1, 2 * w - 1, mund, (190, 40, 70))
        if mund > 2:
            b.rechteck(x - 1, y + mund, 3, 1, (255, 130, 150))
    elif mund < 0:
        b.rechteck(x - 2, y + 2, 5, 1, (190, 40, 70))
        b.setze(x - 3, y + 1, (190, 40, 70))
        b.setze(x + 3, y + 1, (190, 40, 70))
    else:
        b.rechteck(x - 1, y + 2, 3, 1, (190, 40, 70))


def extra(bild, f, leer):
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 16, HIMMEL)
        for x, y in ((21, 14), (33, 1), (43, 13), (62, 2), (51, 15)):
            e.setze(x, y, (110, 130, 210))
        scheibe(e, MX, MY, 9.4, (34, 48, 134))          # sanfter Hof um den Mond
    gefressen = sum(f >= t + 14 for t in FRISST)
    heraus = sum(f >= t for t in HICKS)
    voll = max(0, gefressen - heraus) / 4
    # Sterne am Himmel oder auf dem Weg in den Mund
    for k, (x, y) in enumerate(STERNE):
        t = FRISST[k]
        if f < t:
            grosser_stern(bild, x, y - ((f + 9 * k) // 14) % 2)
        elif f < t + 14:
            p = ((f - t) / 14) ** 1.5
            sx, sy = x + (MX + 1 - x) * p, y + (MY + 3 - y) * p
            if p < 0.6:
                grosser_stern(bild, sx, sy)
            else:                                       # je näher am Mund, desto kleiner
                bild.rechteck(round(sx) - 1, round(sy), 3, 1, (255, 214, 60))
                bild.rechteck(round(sx), round(sy) - 1, 1, 3, (255, 214, 60))
            for q in range(3):                          # der Sog zieht nach links
                qx = sx + 5 + 3 * q
                if qx < 63 and p < 0.8:
                    bild.rechteck(round(qx), round(sy) + (q % 2), 2, 1, (120, 150, 230))
        if f >= ZURUECK:                                # am Schluss funkeln alle wieder an ihrem Platz
            u = f - ZURUECK - 4 * k
            if 0 <= u < 4:
                for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                    bild.setze(x + dx, y + dy, (255, 240, 170))
            elif u >= 4:
                grosser_stern(bild, x, y - ((f + 9 * k) // 14) % 2)
    # der Schluckauf
    hick = next((f - t for t in HICKS if 0 <= f - t < 10), None)
    saugt = any(t - 6 <= f < t + 13 for t in FRISST)
    kaut = any(t + 13 <= f < t + 20 for t in FRISST)
    dy = -1 if hick is not None and hick < 5 else 0
    if f >= ZURUECK:
        mond(bild, MX, MY + dy, 6.6, f, augen="froh", mund=-1)
    elif hick is not None:
        mond(bild, MX, MY + dy, 6.6, f, augen="weit", mund=3 if hick < 6 else 1, backen=voll)
    elif saugt:
        mond(bild, MX, MY, 6.6, f, augen="auf", mund=4, backen=voll)
    else:
        mond(bild, MX, MY, 6.6, f, augen="froh" if SATT <= f < HICKS[0] - 4 else "auf", mund=1 if kaut and (f // 3) % 2 else 0, backen=voll)
    feuer = []
    for k, t in enumerate(HICKS):
        x, y = (57, 47, 37, 27)[k], 6
        u = f - t
        if 0 <= u < 10:                                 # hicks! der Stern schießt aus dem Mund
            p = u / 10
            sx, sy = MX + 6 + (x - MX - 6) * p, MY + 2 + (y - MY - 2) * p
            grosser_stern(bild, sx, sy, FARBEN[k])
        feuer.append((t + 10, x, y, 6, FARBEN[k]))
    himmelsfeuer(bild, f, feuer, HIMMEL)


bilder = szene("kammer", [], [], ende=ENDE, extra=extra)

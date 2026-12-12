"""Der Postsack des Weihnachtsmanns platzt, und Hunderte Wunschzettel wirbeln durch die Luft. Zwei Wichtel flitzen hin und her und sammeln jeden einzelnen wieder ein."""
from szene import L, P, R, eff, fig, szene
from _pfad import pfad

NAME = "briefregen"
TITEL = "Wunschzettel-Regen"
MODELL = "Opus 5.5"

PLATZ = 50
ZIELE = (26, 31, 35, 39, 43, 47, 51, 55, 58, 61, 29, 45)
W1 = [(PLATZ + 40, -4, 0), (PLATZ + 60, 30, 0), (PLATZ + 100, 62, 0), (PLATZ + 118, 40, 0), (210, 20, 0)]
W2 = [(PLATZ + 50, 68, 0), (PLATZ + 76, 44, 0), (PLATZ + 104, 24, 0), (PLATZ + 130, 50, 0), (210, 26, 0)]


def gesammelt(lx, ab):
    for f in range(ab, 240):
        if any(abs(pfad(f, w)[0] - lx) < 2 for w in (W1, W2)):
            return f
    return 999


LANDUNG = [PLATZ + 24 + 3 * i for i in range(len(ZIELE))]
WEG = [gesammelt(x, t) for x, t in zip(ZIELE, LANDUNG)]


def extra(bild, f, leer):
    if f < PLATZ:
        bild.rechteck(19, 7, 6, 6, (200, 180, 140))     # voller Sack
        bild.rechteck(20, 6, 4, 1, (160, 140, 100))
        return
    bild.rechteck(19, 10, 6, 3, (200, 180, 140))        # leerer Sack
    for i, (x2, land, weg) in enumerate(zip(ZIELE, LANDUNG, WEG)):
        if f >= weg:
            continue
        p = min(1, (f - PLATZ) / (land - PLATZ))
        x = round(22 + (x2 - 22) * p + (1 if (f // 3 + i) % 2 and p < 1 else 0))
        y = round(8 + (12 - 8) * p - 10 * p * (1 - p) * (1 + (i % 3) * 0.4))
        bild.rechteck(x, y, 2, 1, (245, 245, 235))
        bild.setze(x + 1, y - 1 if p < 1 else y, (230, 30, 30) if p == 1 else (245, 245, 235))


def p(w, **k):
    return [P(t, x, **k) for t, x, _ in w]


bilder = szene("kammer", [
    fig("weihnachtsmann", P(0, -6, **R), P(PLATZ - 16, 14, **R), P(PLATZ, 14, **R), P(PLATZ + 2, 14, bewegung="wackeln", **R), P(PLATZ + 30, 14, **R), P(212, 14, **R), P(216, 14, haltung="jubelt", **R), P(240, 14, haltung="jubelt", **R)),
    fig("wichtel", *p(W1), P(214, 20, haltung="jubelt"), P(240, 20, haltung="jubelt")),
    fig("wichtel", *p(W2), P(214, 26, haltung="jubelt"), P(240, 26, haltung="jubelt"))],
    [eff("ausruf", PLATZ, 18, 14, 0), eff("herz", 218, 30, 22, 0)],
    ende=240, extra=extra)

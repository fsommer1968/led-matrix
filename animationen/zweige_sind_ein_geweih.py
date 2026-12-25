"""Aus dem Schneehügel schauen zwei kahle Sträucher heraus, und die Maus hängt vergnügt eine bunte Kugel nach der anderen daran. Da wackelt es, und der Schnee rutscht herunter, und unter den Sträuchern kommt ein großes Rentier hervor, das hier geschlafen hat. Es schaut nach links und nach rechts zu seinem geschmückten Geweih und strahlt."""
from szene import szene
from _form import mal, strich, zeichen
from _gestalten import huepft, maus, wurf
from _kramkiste import winternacht
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import SCHNEE, herzchen
from _stell import zu

NAME = "zweige_sind_ein_geweih"
TITEL = "Die Zweige sind ein Geweih"
MODELL = "Opus 5.6"

HIMMEL = (26, 44, 126)
ZWEIG, FELL, OHR, SCHNAUZE, K, WEISS = (236, 200, 146), (206, 132, 68), (240, 190, 140), (246, 208, 160), (36, 18, 40), (255, 255, 255)
MX = 31
#        Ort der Kugel (hängt unter dem Zweig), Farbe
KUGELN = ((-20, 4, (255, 70, 90)), (-13, 5, (255, 214, 60)), (13, 5, (90, 190, 255)), (20, 4, (255, 120, 210)))
WIRFT = (48, 76, 122, 150)
WACKELT, FREI, FROH, ENDE = 172, 206, 236, 312
KOPF = ["oofffffffffoo", ".oofffffffoo.", "..fffffffff..", "..fffffffff..", ".sssssssssss.", ".sssssssssss.", ".sssssssssss.", "..sssssssss.."]


def geweih(b, dx):
    """Zwei kahle Sträucher, die in Wahrheit ein Geweih sind."""
    for s in (-1, 1):
        strich(b, [(MX + dx + 5 * s, 6), (MX + dx + 8 * s, 4), (MX + dx + 15 * s, 3), (MX + dx + 22 * s, 2)], ZWEIG)
        strich(b, [(MX + dx + 5 * s, 5), (MX + dx + 8 * s, 3)], ZWEIG)
        for d, y, h in ((9, 3, 3), (16, 2, 3), (22, 1, 2)):
            b.rechteck(MX + dx + d * s, y - h + 1, 1, h, ZWEIG)
        b.setze(MX + dx + 10 * s, 1, ZWEIG)
        b.setze(MX + dx + 17 * s, 0, ZWEIG)


def kugel(b, x, y, c):
    """Runde Kugel, 4 breit und 4 hoch, oberste Zeile y, mit Glanz."""
    x, y = round(x), round(y)
    b.rechteck(x - 1, y, 2, 4, c)
    b.rechteck(x - 2, y + 1, 4, 2, c)
    b.setze(x - 1, y + 1, WEISS)


def extra(bild, f, leer):
    winternacht(bild, leer, ((3, 2), (54, 0)), HIMMEL)
    ruck = (0, 1, 0, -1)[(f // 2) % 4] if WACKELT <= f < FREI else 0
    p = min(1, max(0, (f - WACKELT - 10) / (FREI - WACKELT - 10)))
    if p > 0:                                           # der Kopf unter dem Schnee
        mal(bild, MX + ruck + 0.5, 13, KOPF, {"f": FELL, "o": OHR, "s": SCHNAUZE})
        bild.rechteck(MX - 1 + ruck, 10, 3, 2, (226, 40, 60))
        if f >= FROH:
            for s in (-1, 1):
                bild.setze(MX + 3 * s, 12, (150, 60, 70))
            bild.rechteck(MX - 2, 13, 5, 1, (150, 60, 70))
        for s in (-1, 1):
            x0 = MX + 3 * s - 1 + ruck
            if f < FREI or zu(f, 58, 20):
                for q, y in ((0, 7), (1, 8), (2, 7)):   # schlafende Lider
                    bild.setze(x0 + q, y, (110, 58, 40))
            else:
                blick = -1 if FREI + 8 <= f < FREI + 20 else 1 if FREI + 20 <= f < FROH else 0
                bild.rechteck(x0, 7, 3, 3, WEISS)
                bild.rechteck(x0 + 1 + blick, 7, 1, 2, K)
    geweih(bild, ruck)
    # der Schneehügel darüber sinkt zusammen
    hoch = round(8 * (1 - p))
    for k in range(hoch):
        h = (17, 16, 15, 14, 12, 10, 8, 5)[k] + round(6 * p)
        bild.rechteck(MX - h + ruck, 13 - k, 2 * h + 1, 1, WEISS if k == hoch - 1 else SCHNEE)
    if 0 < p < 1:                                       # Brocken rutschen nach beiden Seiten
        for k in range(8):
            s, u = (-1 if k % 2 else 1), (f + 3 * k) % 12
            bild.rechteck(round(MX + s * (8 + 0.9 * u + k)), round(7 + u * 0.55), 2, 1, WEISS)
    # Kugeln
    for (dx, y, c), t in zip(KUGELN, WIRFT):
        if f >= t + 12:
            w = (0, 1, 0, -1)[((f - t) // 3) % 4] if f < t + 24 or WACKELT <= f < FREI else 0
            kugel(bild, MX + dx + w, y, c)
    # die Maus wirft erst links, dann läuft sie vor dem Hügel nach rechts
    x = wegpunkt(f, ((12, -6), (34, 4), (54, 4), (68, 25), (84, 25), (104, 37), (128, 37), (140, 58)))
    geht = 12 <= f < 34 or 54 <= f < 68 or 84 <= f < 104 or 128 <= f < 140
    links = 68 <= f < 84 or f >= 140
    wirft = any(t - 2 <= f < t + 4 for t in WIRFT)
    hop = (f // 3) % 2 if geht else 1 if wirft else huepft(f, 2, 12) if WACKELT <= f < WACKELT + 12 else huepft(f, 2, 11) if f >= FROH else 0
    maus(bild, x, 13 - hop, f, links=links, schal=(255, 130, 220))
    for (dx, y, c), t in zip(KUGELN, WIRFT):
        if t <= f < t + 12:
            px, py = wurf((f - t) / 12, x, 4, MX + dx, y, 0.6)
            kugel(bild, px, py, c)
        elif t - 9 <= f < t:                            # sie hält sie hoch
            kugel(bild, x, 4 - hop, c)
    zeichen(bild, f, "ausruf", WACKELT, 24, 58, 0, (255, 230, 90))
    if f >= FROH + 10:
        herzchen(bild, 31, huepft(f, 1, 12))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)

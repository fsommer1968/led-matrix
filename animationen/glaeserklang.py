"""Fünf Gläser stehen auf dem Silvestertisch, die Maus tippt sie der Reihe nach mit dem Löffel an, und aus jedem steigt eine Blase in seiner Farbe. Um Mitternacht läuft sie klingend die ganze Reihe entlang, hebt den Löffel, und alle Blasen zerplatzen zugleich als Feuerwerk."""
import math

from szene import blume, eff, gestalt, szene

NAME = "glaeserklang"
TITEL = "Der Gläserklang"
MODELL = "Opus 5.6"

NACHT, TUCH, SAUM = (8, 12, 52), (120, 16, 44), (76, 8, 28)
GLAS, HELL, LOEFFEL, WEISS = (110, 150, 205), (225, 240, 255), (235, 240, 255), (255, 255, 255)
FARBEN = ((255, 50, 70), (255, 200, 0), (60, 230, 90), (60, 160, 255), (245, 70, 230))
VOLL = (4, 4, 3, 3, 2)                                  # so hoch steht der Saft, jedes Glas klingt ein wenig höher
GX = (11, 23, 35, 47, 59)                               # Mitten der Gläser, sie stehen hinten auf dem Tisch
HOCH = 2                                                # hier schweben die Blasen
MF = {**gestalt("maeuschen")[1], "d": (255, 170, 150)}
MAUS = [gestalt("maeuschen", "geht", k)[0] for k in range(2)]
ERSTE, TAKT = 14, 24                                    # Bild des ersten Klangs, dann alle 24 Bilder
MERKT, LAEUFT, DA, KNALL, NACHKLANG, ENDE = 128, 142, 174, 184, 206, 246


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 11, NACHT)
        b.rechteck(0, 11, 64, 4, TUCH)
        b.rechteck(0, 15, 64, 1, SAUM)


def ort(f):
    """Linke Kante der Maus und Laufrichtung."""
    if f < MERKT:
        k = max(0, (f - ERSTE + 14) // TAKT)
        ziel = GX[min(4, k)] - 10
        if k == 0 or k > 4:
            return ziel, False, False
        u = f - (ERSTE - 14 + k * TAKT)
        p = min(1, u / 10)
        return ziel - 12 * (1 - p), False, p < 1
    if f < LAEUFT:
        return GX[4] - 10, False, False
    if f < DA:
        p = (f - LAEUFT) / (DA - LAEUFT)
        return GX[4] - 10 - 49 * p, True, True
    return 0, False, False


def klingt(f):
    """Bild des letzten Anschlags je Glas."""
    letzte = []
    for k, x in enumerate(GX):
        t = [ERSTE + k * TAKT, LAEUFT + (GX[4] - 6 - x) / 49 * (DA - LAEUFT), KNALL]
        letzte.append(max((a for a in t if a <= f), default=-99))
    return letzte


def glaeser(bild, f):
    for k, (x, t) in enumerate(zip(GX, klingt(f))):
        u = f - t
        dx = (1 if u % 4 < 2 else -1) if u < 7 else 0  # das Glas zittert
        rand = HELL if u < 7 else GLAS
        bild.rechteck(x - 2, 6, 1, 5, rand)
        bild.rechteck(x + 2, 6, 1, 5, rand)
        bild.rechteck(x - 1, 11, 3, 1, rand)
        bild.rechteck(x - 1, 11 - VOLL[k], 3, VOLL[k], FARBEN[k])
        if dx:                                          # und klingt
            for s in (-1, 1):
                bild.setze(x + 4 * s, 7 + dx, WEISS)
                bild.setze(x + 3 * s, 5, WEISS)


def blasen(bild, f):
    for k, x in enumerate(GX):
        u = f - ERSTE - k * TAKT - 3
        if u < 0 or f >= KNALL:
            continue
        if u < 9:                                       # die Blase wächst aus dem Glas
            r, y = u // 4, 6 - u // 4
        else:
            r, y = 2, max(HOCH, 4 - (u - 9) / 6)
            x += round(0.7 * math.sin((f - ERSTE) * 0.13 + k * 1.3)) if u > 24 and f < LAEUFT + 6 else 0       # sie wiegt sich
        if f >= LAEUFT + 6:                             # alle zittern vor Aufregung
            x += (f // 2 + k) % 2 if f >= DA - 6 else (f // 4 + k) % 2
        y, c = round(y), FARBEN[k]
        if r == 0:
            bild.setze(x, y, c)
        elif r == 1:
            for a, b in ((0, -1), (-1, 0), (1, 0), (0, 1)):
                bild.setze(x + a, y + b, c)
        else:
            for a in (-1, 0, 1):
                bild.setze(x + a, y - 2, c)
                bild.setze(x + a, y + 2, c)
                bild.setze(x - 2, y + a, c)
                bild.setze(x + 2, y + a, c)
            bild.setze(x - 1, y - 1, WEISS)


def maus(bild, f):
    x, links, laeuft = ort(f)
    x = round(x)
    froh = f >= KNALL + 4
    y = 14 - (round(2 * abs(math.sin((f - KNALL) * 0.27))) if froh else 0)
    bild.figur(x, y - 5, MAUS[(f // 2) % 2 if laeuft else 0], MF, spiegeln=links)
    # der Löffel: aufrecht getragen, zum Klingen ans Glas geneigt
    u = min((f - ERSTE) % TAKT, 99) if ERSTE - 3 <= f < MERKT else 99
    s = -1 if links else 1
    px = x + (1 if links else 6)
    if ERSTE <= f < MERKT and u < 5 and f < ERSTE + 4 * TAKT + 5:
        teile = ((1, -1), (2, -2))
        kopf = (2, -3)
    else:
        teile = ((0, -1), (0, -2), (0, -3))
        kopf = (0, -5)
    if DA <= f < KNALL:                                 # hoch damit, wie ein Dirigent
        teile, kopf = tuple((0, -b) for b in range(1, 6)), (0, -7)
    for a, b in teile:
        bild.setze(px + s * a, y - 1 + b, LOEFFEL)
    bild.rechteck(px + s * kopf[0] - (1 if links else 0), y - 1 + kopf[1], 2, 2, LOEFFEL)


def extra(bild, f, leer):
    for k, x in enumerate(GX):                          # alle zugleich!
        blume(bild, f, KNALL, x, 3, FARBEN[k], 5)
        if k < 4:                                       # und noch ein kleines Echo dazwischen
            blume(bild, f, NACHKLANG + 4 * k, x + 6, 3, FARBEN[(k + 2) % 5], 3)
    blasen(bild, f)
    glaeser(bild, f)
    maus(bild, f)


bilder = szene("kammer", [], [eff("ausruf", MERKT + 2, 11, 53, 3)], ende=ENDE, hinten=hinten, extra=extra)

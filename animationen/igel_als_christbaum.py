"""Maus, Küken und Hase haben keinen Christbaum, da sehen sie im Schnee einen kleinen stachligen Hügel und werfen ihre Kugeln daran, erst eine rote, dann eine blaue und dann eine goldene, und oben darauf einen Stern. Da macht der Baum die Augen auf und läuft davon, denn es ist der Igel, und alle hüpfen hinter ihrem Baum her."""
import math

from szene import szene
from _beiwerk import ausruf
from _form import mal
from _fundgrube import kueken
from _gestalten import huepft, maus
from _kramkiste import winternacht
from _krimskrams import schneestaub, wegpunkt
from _raffen import gerafft
from _rumpelkammer import spitzenstern
from _spielkiste import haeschen
from _stell import zu

NAME = "igel_als_christbaum"
TITEL = "Der Baum läuft davon"
MODELL = "Opus 5.6"

HIMMEL = (40, 62, 150)


def stachelkugel():
    """Zusammengerollter Igel, 19 breit und 10 hoch: Stacheln in zwei Farben laufen von unten her strahlenförmig auseinander."""
    zeilen = []
    for y in range(10):
        z = ""
        for x in range(19):
            dx, dy = (x - 9) / 1.05, 9.6 - y
            r, k = math.hypot(dx, dy), math.floor(math.atan2(dy, dx) / math.pi * 17)
            z += "." if r > (9.6 if k % 2 == 0 else 7.6) else "s" if k % 2 == 0 else "S"
        zeilen.append(z)
    return zeilen


HUEGEL = stachelkugel()
GESICHT = {3: (13, "ff"), 4: (12, "fffff"), 5: (12, "WkfWkf"), 6: (12, "WkfWkff"), 7: (12, "ffffffnn"), 8: (12, "fffrrf")}
F = {"s": (150, 84, 60), "S": (226, 160, 110), "f": (255, 220, 180), "k": (24, 14, 34), "W": (255, 255, 255), "n": (60, 24, 44), "r": (226, 60, 80)}
KUGELN = ((-6, -4, (255, 64, 84)), (1, -7, (90, 200, 255)), (-1, -3, (255, 224, 80)))
X = 40
PLATZ = (23, 15, 7)                                     # Maus, Küken und Hase stehen in einer Reihe
WIRFT = (44, 70, 96, 128)                               # rote, blaue, goldene Kugel und der Stern
FLUG = 12
AUGEN, LAEUFT, ENDE = 156, 178, 250


def kugel(b, x, y, c):
    x, y = round(x), round(y)
    b.rechteck(x - 1, y - 1, 2, 4, c)
    b.rechteck(x - 2, y, 4, 2, c)
    b.setze(x - 1, y, (255, 255, 255))


def extra(bild, f, leer):
    winternacht(bild, leer, ((29, 5), (57, 2)), HIMMEL)
    x = X if f < LAEUFT else X + (f - LAEUFT) * 0.62
    wach = f >= AUGEN
    laeuft = f >= LAEUFT
    hop = (f // 4) % 2 if laeuft else 0
    ruckt = 1 if AUGEN - 14 <= f < AUGEN and (f // 2) % 2 else 0
    z = list(HUEGEL)
    if wach:                                            # rechts schaut das Gesicht heraus
        for k, (a, muster) in GESICHT.items():
            if zu(f, 40, 20) or f < AUGEN + 4:
                muster = muster.replace("Wk", "ff" if k == 5 else "kk")
            z[k] = z[k][:a] + muster + z[k][a + len(muster):]
        fuesse = (4, 12) if not laeuft or (f // 4) % 2 else (6, 10)
        z[9] = "".join("f" if k in (fuesse[0], fuesse[0] + 1, fuesse[1], fuesse[1] + 1) else "." for k in range(19))
    mal(bild, x + 0.5 + ruckt, 13 - hop, z, F)
    if not wach:                                        # ein wenig Schnee liegt darauf, da sieht er aus wie ein Hügel
        for dx, y in ((-2, 5), (-1, 4), (0, 4), (1, 4), (2, 5), (-4, 6), (4, 6)):
            if f < WIRFT[3] + 18:
                bild.setze(X + dx, y, (246, 249, 255))
    # Maus, Küken und Hase werfen ihre Kugeln der Reihe nach an die Stacheln
    orte = []
    for wer, platz in enumerate(PLATZ):
        if f >= LAEUFT + 6:
            wx, h = platz + (f - LAEUFT - 6) * 0.62, huepft(f + 5 * wer, 2, 8)
        else:
            wx = wegpunkt(f, ((4, platz - 34), (34, platz)))
            h = (f // 3 + wer) % 2 if f < 34 else 2 if AUGEN + 4 <= f < AUGEN + 12 else 0
            for t in WIRFT[wer:wer + 1] + (WIRFT[3:] if wer == 2 else ()):
                if t - 4 <= f < t + 4:                  # ein kleiner Schwung beim Werfen
                    h = 1
        orte.append((wx, 13 - h))
        if wer == 0:
            maus(bild, wx, 13 - h, f, schal=(255, 214, 60))
        elif wer == 1:
            kueken(bild, wx, 13 - h, f)
        else:
            haeschen(bild, wx, 13 - h, f)
    for wer, ((dx, dy, c), t) in enumerate(zip(KUGELN, WIRFT)):
        wx, wy = orte[wer]
        if f < t:
            kugel(bild, wx, wy - (7, 6, 10)[wer], c)
        elif f < t + FLUG:
            p = (f - t) / FLUG
            x0, y0 = wx, wy - (7, 6, 10)[wer]
            kugel(bild, x0 + (X + dx - x0) * p, max(1, y0 + (13 + dy - y0) * p - 8 * p * (1 - p)), c)
        else:
            kugel(bild, x + dx + ruckt, 13 + dy - hop, c)
    if WIRFT[3] - 18 <= f < WIRFT[3]:                   # der Hase zaubert noch einen Stern hervor
        spitzenstern(bild, PLATZ[2], 0)
    elif WIRFT[3] <= f < WIRFT[3] + 18:
        spitzenstern(bild, wegpunkt(f, ((WIRFT[3], PLATZ[2]), (WIRFT[3] + 18, X))), 0)
    elif f >= WIRFT[3] + 18:
        spitzenstern(bild, x + ruckt, 0)
    if AUGEN + 4 <= f < LAEUFT:
        ausruf(bild, 30, 2)
    for k in range(2):                                  # im Laufen stiebt der Schnee
        schneestaub(bild, x - 10, 13, (f - LAEUFT - 7 * k) % 14 if f > LAEUFT + 7 * k else -1, 1, dauer=10)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 208)

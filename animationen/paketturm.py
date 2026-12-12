"""Zwei Wichtel stapeln Pakete zu einem Turm, eins nach dem anderen, immer höher. Beim fünften wackelt der Turm – und alles purzelt durcheinander."""
import math
from szene import L, P, R, eff, fig, szene
from _pfad import pfad

NAME = "paketturm"
TITEL = "Der Paketturm"
MODELL = "Opus 5.5"

FARBEN = ((220, 30, 30), (0, 110, 255), (0, 170, 0), (170, 0, 255), (255, 150, 0))
AB = (30, 58, 86, 114, 142)                            # wann jedes Paket oben liegt
WACKEL, FALL = 150, 176
BODEN = (12, 20, 42, 50, 58)


def weg(i):
    """Weg des Wichtels mit Paket i: von außen zum Turm und zurück."""
    t, aussen = AB[i], (-4 if i % 2 == 0 else 68)
    return [(t - 26, aussen, 0), (t - 2, 26 if i % 2 == 0 else 38, 0), (t + 2, 26 if i % 2 == 0 else 38, 0), (t + 24, aussen, 0)]


def paket(bild, x, y, farbe):
    bild.rechteck(x, y, 6, 3, farbe)
    bild.rechteck(x + 2, y, 2, 3, (255, 210, 0))


def extra(bild, f, leer):
    for i, farbe in enumerate(FARBEN):
        if f < AB[i] - 26:
            continue
        if f < AB[i]:                                   # wird getragen
            x, _ = pfad(f, weg(i))
            paket(bild, round(x) - 3, 3, farbe)
            continue
        x, y = 29, 11 - 3 * i
        if WACKEL <= f < FALL:
            x += round(math.sin(f / 2.5) * i * 0.5)
        if f >= FALL:
            p = min(1, (f - FALL) / (10 + 3 * i))
            x = round(x + (BODEN[i] - x) * p)
            y = round(y + (11 - y) * p - 6 * p * (1 - p) * 2)
        paket(bild, x, y, farbe)


wichtel = []
for i in range(5):
    w = weg(i)
    seite = R if i % 2 == 0 else L
    zurueck = L if i % 2 == 0 else R
    wichtel.append(fig("wichtel", P(w[0][0], w[0][1], **seite), P(w[1][0], w[1][1], **seite), P(w[2][0], w[2][1], **zurueck), P(w[3][0], w[3][1], **zurueck)))
wichtel.append(fig("wichtel", P(AB[4] + 24, -4, **R), P(WACKEL, 16, **R), P(FALL, 16, haltung="jubelt", **R), P(FALL + 2, 16, **R), P(200, 16, haltung="jubelt", bewegung="huepfen"), P(240, 16, haltung="jubelt")))
wichtel.append(fig("wichtel", P(AB[4] + 24, 68, **L), P(WACKEL, 50, **L), P(FALL + 2, 50, **L), P(200, 50, haltung="jubelt", bewegung="huepfen", **L), P(240, 50, haltung="jubelt", **L)))

bilder = szene("kammer", wichtel,
               [eff("ausruf", WACKEL + 6, 20, 16, 0), eff("ausruf", WACKEL + 6, 20, 50, 0), eff("funken", FALL + 14, 14, 32, 10),
                eff("herz", 206, 30, 32, 2)],
               ende=240, extra=extra)

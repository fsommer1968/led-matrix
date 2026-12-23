"""Die Musik spielt, und viele bunte Säulen hüpfen im Takt auf und ab, und auf dreien davon sitzen Mäuse und werden hochgeworfen und wieder aufgefangen. Beim letzten großen Ton schießen alle Säulen bis zum Himmel, und jede Maus holt sich einen Stern."""
import math

from szene import szene
from _figurinen import stern
from _gestalten import maus
from _manege import note
from _raffen import gerafft
from _strahlen import strahlen

NAME = "klangsaeulen"
TITEL = "Mäuse auf den Klangsäulen"
MODELL = "Opus 5.6"

HIMMEL = (12, 16, 60)
FARBEN = ((255, 70, 90), (255, 130, 40), (255, 210, 50), (130, 220, 60), (40, 200, 130), (50, 190, 255), (90, 120, 255), (180, 90, 255), (255, 90, 200))
N, BREIT = 9, 6
SITZE = (1, 4, 7)                                       # auf diesen Säulen sitzen die Mäuse
NOTEN = (2, 6)
TAKT = 16
FINALE, OBEN, ENDE = 178, 188, 254


def mitte(k):
    return 1 + 7 * k + 2.5


def hoehe(k, f):
    """Höhe der Säule k in Zeilen (1 bis 8)."""
    if f < 6:
        return 1.0
    if f < FINALE - 10:
        ein = min(1, (f - 6) / 20)
        schlag = (f - 6 - (k * 5) % TAKT) % TAKT / TAKT  # jede Säule schlägt zu ihrer Zeit
        puls = max(0, 1 - schlag * 1.5) ** 1.2
        welle = 0.5 + 0.5 * math.sin(f / 23 + k * 1.3)
        return 1.2 + ein * (0.4 + 1.0 * welle + 2.6 * puls)
    if f < FINALE:                                      # Luft holen
        return 1.2
    if f < OBEN:
        return 1.2 + 5.8 * min(1, (f - FINALE) / 4)
    return 7 - 1.0 * (0.5 - 0.5 * math.cos((f - OBEN) * math.pi / 14 + (k % 3) * 2.1)) - 2.0 * min(1, (f - OBEN) / 30)


def bahnen():
    """Fällt und wird hochgeworfen: Höhe der Füße über dem Boden für jede Maus und jede Note, Bild für Bild."""
    orte = {}
    for k in SITZE + NOTEN:
        y, v, liste = hoehe(k, 0), 0.0, []
        for f in range(ENDE + 1):
            h, davor = hoehe(k, f), hoehe(k, f - 1) if f else hoehe(k, 0)
            v -= 0.11
            y += v
            if y <= h:                                  # sitzt auf der Säule und nimmt ihren Schwung mit
                y = h
                v = max(0, min(0.62 if k in SITZE and f >= FINALE else 0.5, (h - davor) * 0.5))
            y = min(y, 6.2 if f < FINALE and k in SITZE else 9.4)
            liste.append(y)
        orte[k] = liste
    return orte


BAHN = bahnen()


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
    for k in range(N):
        h, x = hoehe(k, f), 1 + 7 * k
        oben = 15 - round(h)
        c = FARBEN[k]
        for y in range(oben, 16):
            hell = 1 if y == oben else 0.72 if (15 - y) % 2 else 0.5
            bild.rechteck(x, y, BREIT, 1, tuple(round(v * hell) for v in c))


def extra(bild, f, leer):
    for k in NOTEN:                                     # Noten tanzen mit
        if f < FINALE + 4:
            y = 14 - round(BAHN[k][f])
            note(bild, round(mitte(k)) - 1, y - 3, (255, 255, 255))
    for t, x, y, c in ((2, 22, 3, (255, 110, 150)), (14, 43, 3, (110, 200, 255)), (30, 22, 3, (255, 214, 80)), (42, 43, 3, (150, 240, 130))):
        strahlen(bild, f, OBEN + t, x, y, ((255, 250, 220), c), r=3.4, grund=HIMMEL, dauer=22)      # zum Schluss platzen auch Raketen
    for n, k in enumerate(SITZE):
        x = round(mitte(k)) + 0.5
        y = 14 - round(BAHN[k][f])
        hat = f >= OBEN
        if not hat:                                     # die Sterne warten am Himmel
            if (f // 12 + n) % 3 or f >= FINALE - 10:
                stern(bild, x, 1, (255, 226, 90), gross=False)
        else:
            stern(bild, x, max(1, y - 6), (255, 226, 90), gross=False)
        maus(bild, x, max(y, 7) if f >= FINALE else y, f, links=(f // 40 + n) % 2 == 1, versatz=9 * n)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 180)

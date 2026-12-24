"""Dem Christbaum fehlt der Stern, und der hängt noch hoch oben am Himmel. Da nimmt die Maus die große 7 vom Türchen und wirft sie, und sie dreht sich und fliegt wie ein Bumerang im Kreis und kommt leer zurück. Beim zweiten Mal stupst sie den Stern an, der landet genau auf der Spitze, und die 7 hängt wieder an ihrem Türchen."""
import math

from szene import szene
from _beiwerk import frage
from _figurinen import bogen, zittern
from _form import mal
from _gestalten import huepft, maus
from _krimskrams import dreh
from _raffen import gerafft
from _schatulle import SIEBEN, stern5, tafel
from _setzkasten import herzchen, nacht
from _spielkiste import BAUM, BAUMF, baeumchen

NAME = "siebenbumerang"
TITEL = "Die Sieben kommt wieder"
MODELL = "Opus 5.6"

STERNE = ((3, 2), (30, 11), (34, 2))
BLAU = {"y": (120, 220, 255)}
SX, SY = 43, 3                                          # hier hängt der Stern
WURF = ((40, 74, 27), (112, 150, 34))                   # Start, zurück am Türchen, weitester Punkt der Mitte
STUPS, OBEN, ENDE = 130, 146, 240


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def extra(bild, f, leer):
    tafel(bild, 9, 19, 1, 13)
    fertig = f >= OBEN
    if fertig:
        baeumchen(bild, 56, 13, f, licht=True)
        bild.rechteck(54, 2, 5, 3, (14, 22, 84))
        bild.setze(56, 4, BAUMF["g"])
    else:
        mal(bild, 56.5, 13, BAUM, BAUMF)
    # der Stern: erst am Himmel, dann im Bogen auf die Spitze
    if f < STUPS:
        stern5(bild, SX, SY, (255, 240, 150) if (f // 8) % 2 else (255, 214, 60))
    else:
        x, y = bogen((f - STUPS) / (OBEN - STUPS), SX, SY, 56, 2, 0.6)
        stern5(bild, x, max(2, y), (255, 240, 150) if (f // 6) % 2 else (255, 214, 60))
    # die 7 dreht sich auf ihrem Weg hinaus und wieder zurück
    ort, winkel = (14, 7.5), 0
    for t0, t1, weit in WURF:
        if t0 <= f < t1:
            p = (f - t0) / (t1 - t0)
            w = math.pi * p
            ort = (14 + (weit - 14) * math.sin(w) ** 0.8, 7.5 - 2.5 * math.sin(w) ** 0.6 + (1.2 * math.sin(2 * w) * -1))
            winkel = 2 * math.pi * 3 * p
    if any(t0 - 10 <= f < t0 for t0, _, _ in WURF):
        ort = (14 + zittern(f), 7.5)
    dreh(bild, ort[0], max(5.5, ort[1]), SIEBEN, BLAU, round(winkel / (math.pi / 8)) * math.pi / 8)
    for t0, t1, _ in WURF:                              # beim Wiederkommen wackelt das Türchen
        if t1 <= f < t1 + 8:
            for s in (-1, 1):
                bild.rechteck(14 + s * 7, 3 + (f // 3) % 2, 1, 2, (255, 240, 170))
    # die Maus zeigt hinauf und freut sich
    hop = 3 if any(t0 <= f < t0 + 8 for t0, _, _ in WURF) else huepft(f, 2, 9) if fertig else 0
    maus(bild, 4, 13 - hop, f, schal=(255, 110, 170), zu_=78 <= f < 100 and (f // 8) % 2 == 0)
    if 12 <= f < 32:
        frage(bild, 61, 1)
    if fertig and f >= OBEN + 8:
        herzchen(bild, 28, 3 + (f // 10) % 2)
        herzchen(bild, 40, 5 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 210)

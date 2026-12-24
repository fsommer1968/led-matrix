"""Auf dem Teller liegen drei Kekse, da geht das Licht aus, es knuspert, und als es wieder angeht, sind es nur noch zwei. Die Maus schaut den kleinen Bären streng an, doch der schüttelt den Kopf. Wieder wird es dunkel, und wieder fehlt einer, da macht sie beim dritten Mal ganz schnell das Licht an und erwischt den Christbaum mit vollem Mund. Da legt er den letzten verlegen zurück."""
from szene import szene
from _beiwerk import ausruf
from _form import tannenbaum
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import herzchen
from _stell import zimmer
from _wunderkammer import schaubaer
from _zettelkasten import gedimmt

NAME = "kekse_im_dunkeln"
TITEL = "Wer knuspert da im Dunkeln?"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D = (96, 52, 128), (206, 128, 76), (134, 80, 60)
BX = 51                                                 # Mitte des Christbaums
AUS1, AN1, AUS2, AN2, AUS3, AN3, LACHT, ENDE = 34, 62, 98, 126, 160, 184, 212, 266
KUGELN = ((-3, 5, (255, 80, 90)), (3, 5, (90, 180, 255)), (-5, 11, (255, 214, 60)), (6, 11, (255, 120, 220)), (0, 3, (255, 160, 60)))


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, BODEN, BODEN_D)


def baumgesicht(b, wach, voll, f):
    """Augen und Mund im Christbaum; voll = mit vollen Backen."""
    if not wach:
        return
    for s in (-2, 2):
        b.rechteck(BX + s - (s < 0), 7, 2, 2, (255, 255, 255))
        b.setze(BX + s - (s < 0), 8, (20, 14, 40))
    if voll:
        b.rechteck(BX - 2, 10, 5, 2, (150, 40, 50))
        b.rechteck(BX - 1, 10, 3, 1, (246, 184, 100))
    else:
        b.rechteck(BX - 2, 10, 5, 1, (150, 40, 50))
        b.rechteck(BX - 1, 11, 3, 1, (255, 130, 150))


def keks(b, x, y):
    """Runder Keks mit Schokoladenstückchen, 5 breit und 5 hoch, um (x, y)."""
    x, y = round(x), round(y)
    b.rechteck(x - 1, y - 2, 3, 5, (250, 190, 110))
    b.rechteck(x - 2, y - 1, 5, 3, (250, 190, 110))
    for dx, dy in ((-1, -1), (1, 0), (-1, 1), (0, -2)):
        b.setze(x + dx, y + dy, (120, 56, 36))


def extra(bild, f, leer):
    dunkel = AUS1 <= f < AN1 or AUS2 <= f < AN2 or AUS3 <= f < AN3
    # der Christbaum
    tannenbaum(bild, BX, 1, 12)
    for x, y, c in KUGELN:
        bild.rechteck(BX + x, y, 2, 2, c)
    for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
        bild.setze(BX + dx, 1 + dy, (255, 226, 90))
    ertappt = f >= AN3
    if ertappt:
        baumgesicht(bild, True, f < LACHT + 8, f)
    # der Tisch mit dem Teller
    bild.rechteck(22, 10, 20, 1, (255, 176, 90))
    for x in (24, 39):
        bild.rechteck(x, 11, 1, 3, (214, 132, 78))
    bild.rechteck(23, 9, 18, 1, (236, 240, 255))
    weg = (AUS1 + 14, AUS2 + 14, AUS3 + 12)
    for k, x in enumerate((38, 32, 26)):
        if f < weg[k]:
            keks(bild, x, 6)
    if ertappt:                                         # den letzten hält er noch im Zweig, dann legt er ihn zurück
        q = min(1, max(0, (f - LACHT) / 14))
        if f < LACHT + 22:
            bild.rechteck(round(44 - 8 * q), 7, 46 - round(44 - 8 * q), 2, (30, 165, 75))
        keks(bild, 43 - 11 * q, 6)
    # Maus und Bär
    hop = huepft(f, 2, 9) if f >= LACHT else 0
    schuettelt = AN1 + 14 <= f < AN1 + 30 or AN2 + 12 <= f < AN2 + 28
    blick = 1 if f < AUS1 or ertappt else (-1 if (f // 4) % 2 else 1) if schuettelt else -1 if AN1 <= f < AUS2 or AN2 <= f < AUS3 else 1
    mx = wegpunkt(f, ((AUS3, 9), (AUS3 + 10, 4), (AN3, 4), (LACHT, 9)))
    drueckt = AN3 - 8 <= f < AN3 + 4
    schaubaer(bild, 18, 13 - hop, f, blick=blick, staunt=AN3 <= f < LACHT - 6, froh=f >= LACHT)
    bild.rechteck(2, 5, 3, 3, (236, 240, 255))          # der Lichtschalter
    bild.setze(3, 6 if not dunkel else 7, (255, 90, 90))
    maus(bild, mx, 13 - (4 if drueckt else hop), f, links=AUS3 <= f < AN3 + 4, schal=(90, 210, 255))
    if AN1 + 4 <= f < AN1 + 16 or AN2 + 4 <= f < AN2 + 14:
        ausruf(bild, 9, 3)
    if AN3 <= f < AN3 + 18:
        ausruf(bild, 9, 2)
        ausruf(bild, 23, 1)
    if dunkel:
        t0 = AUS1 if f < AN1 else AUS2 if f < AN2 else AUS3
        gedimmt(bild, 1, (12, 8, 40))
        for x, y in ((round(mx) + (1 if f < AUS3 else -2), 11 - (4 if drueckt else 0)), (17, 9), (20, 9)):  # nur noch Augen
            bild.setze(x, y, (255, 255, 255))
        if f >= t0 + 8 and t0 > AUS1:                   # ab dem zweiten Mal leuchten dort noch zwei
            for s in (-2, 2):
                bild.rechteck(BX + s - (s < 0), 7, 2, 2, (255, 255, 255))
                bild.setze(BX + s - (s < 0), 8, (20, 14, 40))
        if t0 + 12 <= f < t0 + 26:                      # es knuspert
            u = f - t0 - 12
            for k, (dx, dy) in enumerate(((-3, -1), (3, -2), (0, -3), (-2, 1), (3, 1))):
                if (u // 3 + k) % 2 == 0:
                    bild.setze(41 + dx * (1 + u / 14), 6 + dy, (255, 206, 120))
    if f >= LACHT + 8:
        herzchen(bild, 24, 0 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)

"""Der riesige Hund verschläft das ganze Fest. Die Maus trommelt, und er schnarcht, sie bläst die Trompete, und er schnarcht, und nicht einmal das größte Feuerwerk weckt ihn auf. Müde setzt sie sich hin und knabbert an einem Keks, ganz leise, und bei diesem kleinen Geräusch ist er sofort hellwach."""
import math

from szene import szene
from _beiwerk import ausruf
from _figurinen import zittern
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _manege import note
from _naehkaestchen import grosses_z
from _raffen import gerafft
from _setzkasten import SCHATTEN, SCHNEE, aufstieg, feuerblume, herzchen
from _wunderkammer import hundekopf, keks4

NAME = "kruemel_weckt"
TITEL = "Nur der Keks weckt den Hund"
MODELL = "Opus 5.6"

HIMMEL = (18, 26, 92)
HX, MX = 42, 9                                          # Mitte des Hundekopfs, Platz der Maus
TROMMEL, TROMPETE, FEUER, STILL, KEKS, KNUSPER, WACH, BITTET, GIBT, ENDE = 20, 62, 100, 150, 160, 172, 192, 206, 224, 270
KNALL = ((112, 7, 3, 3, (255, 90, 150)), (118, 19, 5, 4, (255, 214, 60)), (130, 17, 6, 5, (110, 220, 255)), (138, 5, 3, 3, (140, 240, 130)))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        for x, y in ((3, 2), (18, 1), (60, 1)):
            b.setze(x, y, (190, 200, 250))
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)


def trommel(b, x, y, f, schlaegt):
    """Kleine Trommel, 7 breit und 5 hoch, mit zwei Schlägeln."""
    b.rechteck(x - 3, y - 4, 7, 5, (240, 60, 80))
    b.rechteck(x - 3, y - 4, 7, 1, (255, 244, 220))
    b.rechteck(x - 3, y, 7, 1, (255, 214, 60))
    for k in range(-3, 4, 2):
        b.setze(x + k, y - 2, (255, 214, 60))
    if schlaegt:
        o = (f // 3) % 2
        b.rechteck(x - 2, y - 7 + o, 1, 2, (255, 236, 190))
        b.rechteck(x + 1, y - 6 - o, 1, 2, (255, 236, 190))


def trompete(b, x, y):
    """Goldene Trompete nach rechts, 8 breit."""
    c = (255, 200, 50)
    b.rechteck(x, y, 6, 1, c)
    b.rechteck(x + 1, y + 1, 3, 1, c)
    b.rechteck(x + 6, y - 1, 1, 3, c)
    b.rechteck(x + 7, y - 2, 1, 5, (255, 226, 120))


def extra(bild, f, leer):
    wach = f >= WACH
    # der Hund: sein großer Kopf liegt da und hebt sich beim Atmen
    if not wach:
        y = 9 + (1 if math.sin(f * 0.13) > 0 else 0)
        hundekopf(bild, HX, y, augen="zu", mund="zu")
    else:
        froh = f >= GIBT + 14
        y = 7 if f >= WACH + 2 else 8
        hundekopf(bild, HX, y + ((f // 6) % 2 if froh else 0), augen="froh" if froh and (f // 14) % 3 else "auf", mund="lacht" if f >= BITTET else "zu", blick=-1 if f < GIBT + 14 else 0, zunge=0)
    bild.rechteck(0, 14, 64, 1, SCHNEE)
    bild.rechteck(0, 15, 64, 1, SCHATTEN)
    if not wach:                                        # er schnarcht immer weiter
        u = f % 44
        if u < 36:
            grosses_z(bild, 60, 6 - u // 9, (200, 210, 255), 2 if u > 14 else 1)
    # die Raketen
    for t, x, y, r, c in KNALL:
        aufstieg(bild, f - t + 12, x, y, 13 if x > 12 else 6, 12)
        feuerblume(bild, f - t, x, y, c, r, 26)
    # die Maus macht Krach
    laut = TROMMEL <= f < TROMPETE - 8
    blaest = TROMPETE <= f < FEUER - 6
    hop = 0
    if laut:
        hop = 1 if (f // 3) % 2 else 0
    elif blaest:
        hop = 1 if (f // 6) % 2 else 0
    elif FEUER + 8 <= f < STILL - 8:
        hop = huepft(f, 2, 9)
    elif f >= GIBT + 14:
        hop = huepft(f, 2, 9)
    muede = STILL <= f < STILL + 8
    x = MX - 3 if f < GIBT else wegpunkt(f, ((GIBT, MX - 3), (GIBT + 12, 12)))
    maus(bild, x + (zittern(f) if WACH + 2 <= f < BITTET - 4 else 0), 13 - hop, f, schal=(255, 120, 60), zu_=muede)
    if f < TROMPETE - 6:
        trommel(bild, MX + 6, 13, f, laut)
        if laut:
            note(bild, 6 + (f // 7) % 3, 2 + (f // 5) % 2, (255, 226, 110))
            note(bild, 17 - (f // 9) % 3, 1 + (f // 4) % 2, (255, 150, 200))
    if blaest or TROMPETE - 6 <= f < TROMPETE:
        trompete(bild, x + 4, 10 - hop)
        if blaest:
            for k in range(2):
                u = (f + 9 * k) % 18
                if u < 14:
                    note(bild, 16 + u // 2, 7 - u // 3, ((255, 226, 110), (150, 230, 255))[k])
    # der Keks: er knuspert, und kleine Krümel fallen
    if KEKS <= f < GIBT:
        keks4(bild, x + 5, 12)
        if KNUSPER <= f < WACH:
            for k in range(2):
                bild.setze(x + 4 + 2 * k, 10 + (f // 2 + 2 * k) % 4, (255, 206, 120))
    elif GIBT <= f < GIBT + 14:                         # sie gibt ihn dem Hund
        q = (f - GIBT) / 14
        keks4(bild, 11 + 28 * q, 12 - 1.5 * math.sin(math.pi * q))
    if WACH <= f < WACH + 14:
        ausruf(bild, 22, 1)
    if f >= GIBT + 18:
        herzchen(bild, 14, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

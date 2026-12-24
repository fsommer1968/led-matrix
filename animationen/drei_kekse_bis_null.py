"""Am Himmel steht eine große 3, und auf dem Tisch vor dem Bären liegen drei Kekse. Er isst einen, da steht dort eine 2, und er isst noch einen, da steht dort eine 1. Die Maus hüpft und feuert ihn an, er nimmt den letzten, da wird aus der 1 eine 0, und das Feuerwerk platzt."""
from szene import szene
from _beiwerk import baer
from _form import mal
from _fundstuecke import DREI, ZWEI
from _gestalten import huepft, maus, wurf
from _kramkiste import winternacht
from _raffen import gerafft
from _rumpelkammer import BUNT
from _setzkasten import feuerblume
from _stoeberkiste import EINS, NULL
from _wunderkiste import keks

NAME = "drei_kekse_bis_null"
TITEL = "Noch drei Kekse bis Mitternacht"
MODELL = "Opus 5.6"

GELB = (255, 214, 60)
ISST = (34, 78, 122)                                    # wann der Bär nach dem nächsten Keks greift
FLUG, KAUT, NULLUHR, ENDE = 10, 24, 154, 240
KEKSE = (44, 51, 58)
BX = 33


def hinten(bild, f, leer):
    winternacht(bild, leer, ())


def extra(bild, f, leer):
    fertig = f >= NULLUHR
    # die große Ziffer: sie wechselt, sobald ein Keks im Maul ist
    n = 3 - sum(f >= t + FLUG for t in ISST)
    z = (NULL, EINS, ZWEI, DREI)[n]
    seit = min([f - t - FLUG for t in ISST if f >= t + FLUG] or [99])
    c = (255, 255, 255) if seit < 4 else GELB if not fertig else BUNT[(f // 10) % 6]
    mal(bild, 8 + (0.5 if len(z[0]) % 2 else 0), 11 - (1 if 4 <= seit < 9 else 0), z, {"y": c})
    # der Bär kaut
    kaut = any(t + FLUG <= f < t + KAUT for t in ISST)
    hop = huepft(f, 2, 9) if fertig else 0
    y = 13 - hop
    baer(bild, BX, y, f, froh=fertig, zu_=kaut and (f // 4) % 2 == 0)
    greift = any(t - 4 <= f < t + FLUG for t in ISST)
    if greift:                                          # das Maul geht auf
        bild.rechteck(BX - 1, y - 6, 2, 2, (150, 20, 60))
    if kaut:                                            # dicke Backen und Krümel
        s = (f // 4) % 2
        bild.rechteck(BX - 3 - s, y - 6, 2, 2, (214, 140, 80))
        bild.rechteck(BX + 1 + s, y - 6, 2, 2, (214, 140, 80))
        bild.rechteck(BX - 1, y - 5, 2, 1, (24, 14, 34))
        for k, dx in enumerate((-7, 6)):
            bild.setze(BX + dx, 8 + (f // 2 + 3 * k) % 6, (246, 190, 110))
    # der Tisch mit den Keksen
    bild.rechteck(40, 11, 23, 1, (236, 150, 90))
    bild.rechteck(42, 12, 2, 2, (176, 100, 66))
    bild.rechteck(59, 12, 2, 2, (176, 100, 66))
    for x, t in zip(KEKSE, ISST):
        if f < t:
            keks(bild, x, 8)
        elif f < t + FLUG:
            p = (f - t) / FLUG
            kx, ky = wurf(p, x, 8, BX + 1, 7, 0.9)
            keks(bild, kx, ky)
    # die Maus feuert ihn an
    jubel = fertig or seit < 14
    maus(bild, 20, 13 - (huepft(f, 3 if fertig else 2, 8) if jubel else 0), f, schal=(90, 210, 255))
    # Mitternacht
    for k, (x, yy, t) in enumerate(((50, 4, 4), (58, 4, 20), (45, 4, 34), (55, 4, 50))):
        feuerblume(bild, f - NULLUHR - t, x, yy, BUNT[(k + 2) % 6], 4, 28)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 196)

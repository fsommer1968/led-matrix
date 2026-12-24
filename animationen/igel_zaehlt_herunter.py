"""Am Himmel schweben drei große Luftballons, eine 3, eine 2 und eine 1. Der Igel hüpft hoch, und mit seinen Stacheln macht es peng, und die 3 ist weg, dann peng, die 2, und dann peng, die 1. Die Maus hüpft bei jedem Knall, und als kein Ballon mehr da ist, ist es Mitternacht, und das Feuerwerk platzt."""
import math

from szene import szene
from _form import mal
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _kramkiste import winternacht
from _raffen import gerafft
from _rumpelkammer import BUNT
from _setzkasten import feuerblume, herzchen
from _stell import platzer, zu

NAME = "igel_zaehlt_herunter"
TITEL = "Drei, zwei, eins, peng!"
MODELL = "Opus 5.6"

DREI = [".yyyyy.", "yyyyyyy", ".....yy", "..yyyy.", "..yyyy.", ".....yy", "yyyyyyy", ".yyyyy."]
ZWEI = [".yyyyy.", "yyyyyyy", ".....yy", "...yyy.", ".yyy...", "yyy....", "yyyyyyy", "yyyyyyy"]
EINS = ["..yyy.", ".yyyy.", "yyyyy.", "..yyy.", "..yyy.", "..yyy.", "yyyyyy", "yyyyyy"]
# Muster, Mitte, Farbe, heller Glanz, wann er springt
BALLONS = ((DREI, 13, (255, 70, 90), (255, 190, 200), 40), (ZWEI, 31, (70, 190, 255), (210, 240, 255), 84), (EINS, 49, (255, 206, 50), (255, 246, 200), 128))
IGEL = [".s.s.s.s....", "sSssSssSsg..", ".ssSssSssgkg", "sSssSssSgggn", ".sssssssggg.", "..g....g...."]
IGELF = {"s": (150, 82, 50), "S": (226, 164, 112), "g": (252, 214, 172), "k": (24, 14, 34), "n": (220, 90, 110)}
SPRUNG, NULLUHR, ENDE = 14, 152, 236


def hinten(bild, f, leer):
    winternacht(bild, leer, ())


def igel(b, x, y, f, froh, links=False):
    z = list(IGEL)
    if zu(f, 46, 12) or froh and (f // 9) % 2:
        z[2] = ".ssSssSssggg"
    mal(b, x, y, z, IGELF, links)


def extra(bild, f, leer):
    froh = f >= NULLUHR
    # die drei Ziffern an ihren Schnüren
    for k, (z, x, c, hell, t) in enumerate(BALLONS):
        knall = t + 3                                   # die Stacheln berühren ihn
        if f < knall:
            dy = round(0.5 + 0.5 * math.sin(f * 0.12 + 2 * k))
            mal(bild, x + 0.5, 7 + dy, z, {"y": c})
            bild.setze(x - (2 if k < 2 else 0), 1 + dy, hell)
            bild.setze(x - (1 if k < 2 else 1), 1 + dy, hell)
            for q in range(3):                          # die Schnur
                bild.setze(x + (1 if q == 2 and (f // 9) % 2 else 0), 8 + dy + q, (220, 226, 250))
        else:
            for r, d in ((7, 14), (4, 12)):
                platzer(bild, f, knall, x, 5, c if r == 7 else (255, 255, 255), r, d)
            if f - knall < 4:                           # es blitzt
                bild.rechteck(x - 2, 3, 5, 5, (255, 255, 255))
    # der Igel läuft von einer zur nächsten und springt
    ix = wegpunkt(f, ((0, -8), (34, 13), (54, 13), (80, 31), (98, 31), (124, 49), (NULLUHR, 49), (NULLUHR + 22, 31)))
    hop = 0
    for *_, t in BALLONS:
        u = f - t
        if 0 <= u < SPRUNG:
            hop = round(4 * 5 * u / SPRUNG * (1 - u / SPRUNG))
    laeuft = f < 34 or 54 < f < 80 or 98 < f < 124 or NULLUHR < f < NULLUHR + 22
    if laeuft:
        hop = (f // 3) % 2
    if f >= NULLUHR + 22:
        hop = huepft(f, 2, 9)
    igel(bild, ix, 13 - hop, f, froh, links=NULLUHR + 2 < f < NULLUHR + 22)
    # die Maus hüpft bei jedem Knall
    mhop = huepft(f, 2, 9) if froh else 0
    for *_, t in BALLONS:
        u = f - t - 3
        if 0 <= u < 12:
            mhop = round(4 * 4 * u / 12 * (1 - u / 12))
    maus(bild, 60, 13 - mhop, f, links=True, schal=(120, 230, 130), zu_=mhop > 1 and not froh)
    # Mitternacht
    for k, (x, y, t) in enumerate(((12, 5, 4), (50, 4, 16), (20, 4, 30), (8, 4, 42), (47, 4, 46), (12, 4, 60))):
        feuerblume(bild, f - NULLUHR - t, x, y, BUNT[k % 6], 4, 28)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 192)

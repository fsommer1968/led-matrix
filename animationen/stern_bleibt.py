"""Maus und Bär jubeln über jede bunte Rakete, und der kleine Stern daneben leuchtet, so fest er kann, doch niemand schaut zu ihm. Er wird ganz traurig und blass. Dann ist das Feuerwerk vorbei, und der Himmel ist schwarz und still, nur der kleine Stern ist noch da, und nun schauen alle zu ihm hinauf und winken."""
import math

from szene import szene
from _beiwerk import frage
from _buehne import weich
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _schmuckkasten import gesichtstern
from _setzkasten import SCHATTEN, SCHNEE, aufstieg, feuerblume, herzchen
from _stell import mischen
from _wunderkammer import schaubaer

NAME = "stern_bleibt"
TITEL = "Der kleine Stern bleibt"
MODELL = "Opus 5.6"

HELL, SCHWARZ = (20, 30, 104), (4, 6, 26)
SX, SY = 54, 6                                          # hier steht der kleine Stern
FEUER = ((14, 7, 5, 4, (255, 90, 150)), (26, 18, 5, 5, (255, 214, 60)), (44, 6, 6, 4, (110, 220, 255)), (54, 18, 4, 4, (140, 240, 130)), (72, 8, 5, 5, (230, 120, 255)),
         (82, 20, 6, 4, (255, 150, 60)), (98, 7, 4, 4, (255, 214, 60)), (106, 17, 6, 5, (255, 90, 150)))
STRAHLT, TRAURIG, AUS, DUNKEL, FRAGT, SEHEN, LAUFEN, WINKEN, ENDE = 34, 62, 126, 150, 150, 172, 178, 198, 270


def himmel(f):
    p = round(weich(f, AUS, DUNKEL) * 6) / 6
    return mischen(HELL, SCHWARZ, p)


def hinten(bild, f, leer):
    for b, c in ((leer, HELL), (bild, himmel(f))):
        b.rechteck(0, 0, 64, 14, c)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)


def extra(bild, f, leer):
    for t, x, y, r, c in FEUER:
        aufstieg(bild, f - t + 12, x, y, 13, 12)
        feuerblume(bild, f - t, x, y, c, r, 26)
    # der kleine Stern: strahlt, wird blass und strahlt zuletzt noch viel mehr
    matt = weich(f, TRAURIG, TRAURIG + 24) * (1 - weich(f, SEHEN, SEHEN + 14))
    farbe = mischen((255, 214, 60), (120, 124, 160), round(matt * 5) / 5)
    froh = f >= SEHEN + 6
    bemueht = STRAHLT <= f < TRAURIG
    gross = 5.6 + (0.6 * abs(math.sin(f * 0.3)) if bemueht else 0) + 0.9 * weich(f, SEHEN + 4, WINKEN)
    y = SY + (1 if matt > 0.6 else 0) + (1 if froh and (f // 8) % 2 else 0)
    augen = "froh" if froh and (f // 16) % 3 else "zu" if matt > 0.6 and (f // 14) % 3 == 0 else "auf"
    gesichtstern(bild, SX, y, gross, f, augen=augen, mund="froh" if f < TRAURIG - 4 or froh else "bang", farbe=farbe)
    if bemueht or froh:                                 # kurze Strahlen ringsum
        for k in range(10):
            w = k * math.pi / 5 + math.pi / 5
            q = 8 + (f // 6 + k) % 2
            sx, sy = round(SX - 0.5 + q * math.cos(w)), round(y + q * 0.86 * math.sin(w))
            if sx > 45 and sy < 14:
                bild.setze(sx, sy, (255, 236, 140))
    if matt > 0.6 and f < SEHEN:                        # eine Träne
        u = (f // 3) % 7
        if u < 5:
            bild.setze(SX - 3, y + 1 + u, (150, 215, 255))
    # Maus und Bär jubeln und schauen dann ratlos in den dunklen Himmel
    jubelt = 20 <= f < AUS
    bx = wegpunkt(f, ((LAUFEN, 38), (WINKEN, 39)))
    mx = wegpunkt(f, ((LAUFEN - 4, 29), (WINKEN - 2, 31)))
    winkt = f >= WINKEN
    if FRAGT <= f < SEHEN:
        blick = -1 if (f // 9) % 2 else 1
    else:
        blick = 0 if f < 20 else -1 if f < AUS + 6 else 1
    schaubaer(bild, bx, 13 - (huepft(f, 2, 9) if jubelt or winkt else 0), f, blick=blick, froh=winkt, staunt=SEHEN + 2 <= f < WINKEN - 4)
    maus(bild, mx, 13 - (huepft(f + 4, 2, 9) if jubelt or winkt else 0), f, links=f < AUS + 6 and f >= 20 or FRAGT <= f < SEHEN and (f // 11) % 2 == 1, schal=(90, 210, 255))
    if FRAGT + 2 <= f < SEHEN:
        frage(bild, 32, 2)
    if winkt and f >= WINKEN + 10:
        herzchen(bild, 32, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)

"""Die Maus sitzt in der kalten Nacht oben auf einem Schneehügel und zittert, da kommt unten eine dicke Schnecke vorbei. In ihrem Haus geht ein Licht an, und dort ist ein Fenster, und die Maus hüpft hinüber und schlüpft hinein. Nun kriecht die Schnecke gemütlich weiter, und die Maus schaut warm zum Fenster heraus."""
import math

from szene import szene
from _gestalten import maus
from _knopfdose import mauskopf
from _kramkiste import winternacht
from _raffen import gerafft
from _setzkasten import herzchen
from _wunderbeutel import hausschnecke

NAME = "schnecke_nimmt_sie_mit"
TITEL = "Zimmer frei bei der Schnecke"
MODELL = "Opus 5.6"

HIMMEL, HUEGEL, HUEGEL_H = (16, 24, 92), (92, 116, 196), (170, 190, 240)
MX = 47                                                 # der Platz der Maus auf dem Hügel
HOCH = 7                                                # oberste Zeile vom Hügel
HAELT, LICHT, SPRUNG, DRAUF, DRIN, WEITER, ENDE = 122, 138, 162, 182, 194, 210, 300
SX = 26                                                 # hier hält die Schnecke


def huegel(b):
    for x in range(34, 64):
        y = HOCH + round(abs(x - 50) ** 2.2 * 0.018)
        if y < 14:
            b.rechteck(x, y, 1, 14 - y, HUEGEL)
            b.setze(x, y, HUEGEL_H)


def extra(bild, f, leer):
    winternacht(bild, leer, ((5, 2), (20, 4), (33, 1), (60, 2)), HIMMEL)
    huegel(bild)
    huegel(leer)
    # die Schnecke kriecht vor dem Hügel vorbei
    if f < WEITER:
        x = -16 + (SX + 16) * min(1, f / HAELT)
    else:
        x = SX + (f - WEITER) * 0.27
    kriecht = f < HAELT or f >= WEITER
    licht = f >= LICHT and (f >= LICHT + 6 or f % 2)
    drin = f >= DRIN
    hausschnecke(bild, x, 14, f, licht=licht, gast=(lambda b, gx, gy: mauskopf(b, gx, gy, f, (255, 90, 120))) if drin else None, kriecht=kriecht)
    # die Maus
    if not drin:
        zittert = (f // 2) % 2 if f < LICHT and f % 50 < 32 else 0
        if f < SPRUNG:
            maus(bild, MX + zittert, HOCH - 1, f, links=True, schal=(255, 90, 120), zu_=f < LICHT and f % 50 < 32)
            if zittert:                                 # kleine Zitterstriche
                for s in (-1, 1):
                    bild.rechteck(MX + 5 * s, 2, 1, 2, (150, 200, 255))
                    bild.rechteck(MX + 5 * s, 5, 1, 2, (150, 200, 255))
        elif f < DRAUF:
            p = (f - SPRUNG) / (DRAUF - SPRUNG)
            maus(bild, MX + (SX - MX) * p, round(HOCH - 1 - 2 * p - 1.2 * math.sin(math.pi * p)), f, links=True, schal=(255, 90, 120))
        else:                                           # sie rutscht vom Haus herunter ins Fenster
            zeilen = [list(z) for z in bild.px]
            y = round(4 + 5 * (f - DRAUF) / (DRIN - DRAUF)) if f > DRAUF + 4 else 4
            maus(bild, SX, y, f, links=True, schal=(255, 90, 120))
            for yy in range(5, 16):
                bild.px[yy] = zeilen[yy]
    if f >= WEITER + 14:
        herzchen(bild, round(x) - 9, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 212)

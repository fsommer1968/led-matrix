"""Vier Pinguine stehen dicht nebeneinander auf dem Eis, da rutscht von links einer heran und stößt an, und ganz rechts saust der letzte davon. Er kommt zurück, stößt an, und links saust einer los, immer hin und her, bis der dicke Bär angerutscht kommt, und da fliegen alle auf einmal davon, und er steht allein da."""
import math

from szene import szene
from _beiwerk import baer, frage
from _buehne import weich
from _raffen import gerafft
from _setzkasten import pingu

NAME = "pinguinstoss"
TITEL = "Klack, klack, klack"
MODELL = "Opus 5.6"

HIMMEL, BERG, GIPFEL, EIS, EIS_D = (40, 84, 190), (92, 128, 220), (240, 246, 255), (216, 238, 255), (150, 196, 246)
PLATZ = (20, 28, 36, 44)
LOS, SCHWUNG, BAERKOMMT, BUMS, STEHT, RUECK, ENDE = 14, ((34, 30), (64, 28), (92, 24), (116, 22)), 142, 158, 186, 210, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, HIMMEL)
        for x, h in ((8, 6), (30, 4), (52, 7)):
            for r in range(h):
                b.rechteck(x - 2 * r, 13 - h + r, 4 * r + 1, 1, GIPFEL if r < 2 else BERG)
                if r == 2:                              # Schneezungen am Gipfel
                    for dx in (-3, 0, 3):
                        b.rechteck(x + dx, 13 - h + r, 1, 1, GIPFEL)
        b.rechteck(0, 13, 64, 2, EIS)
        b.rechteck(0, 15, 64, 1, EIS_D)


def stoss(b, u, x, y=9):
    """Kleiner Stern dort, wo zwei zusammenstoßen."""
    if 0 <= u < 9:
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)) + (((2, -2), (-2, -2)) if u > 1 else ()):
            b.setze(x + dx, y - 5 + dy, (255, 236, 120))


SCHALS = ((255, 70, 90), (255, 214, 60), (90, 220, 110), (255, 130, 210))    # jeder hat seinen eigenen Schal


def rutscht(b, x, f, links, k):
    """Pinguin im Rutschen, mit zwei Streifen hinter sich."""
    pingu(b, x, 13, f, links=links, froh=True, schal=SCHALS[k])
    s = 1 if links else -1
    for k in (0, 3):
        b.rechteck(round(x + s * 5) + (0 if s > 0 else -2), 9 + k, 3, 1, (255, 255, 255))


def extra(bild, f, leer):
    orte = list(PLATZ)
    schaut = [False] * 4
    unterwegs = None
    # der fünfte kommt von links, dann geht es hin und her: ganz rechts hinaus, ganz links hinaus
    for n, (t, d) in enumerate(SCHWUNG):
        if t <= f < t + d:
            p = (f - t) / d
            unterwegs = (3 if n % 2 == 0 else 0, 15 * math.sin(p * math.pi) * (1 if n % 2 == 0 else -1), p)
    if f < LOS + 20:                                    # der Neue rutscht heran; die Reihe rückt gleich um einen Platz weiter
        p = min(1, max(0, (f - LOS) / 20))
        alt = [28, 36, 44]
        for k, x in enumerate(alt):
            pingu(bild, x, 13, f, links=True, versatz=11 * k, schal=SCHALS[k + 1])
        rutscht(bild, -8 + 28 * p, f, False, 0) if f >= LOS else None
        return
    for n, (t, _) in enumerate(SCHWUNG):
        stoss(bild, f - t, 40 if n % 2 == 0 else 24)
    if f < BUMS:
        for k, x in enumerate(orte):
            if unterwegs and unterwegs[0] == k:
                raus = unterwegs[2] < 0.5
                rutscht(bild, x + unterwegs[1], f, (unterwegs[1] > 0) != raus, k)
            else:
                pingu(bild, x, 13, f, links=f >= BAERKOMMT or f % 40 < 20, versatz=11 * k, schal=SCHALS[k])
    # der Bär
    if f >= BAERKOMMT:
        u = (f - BAERKOMMT) / (BUMS - BAERKOMMT)
        bx = -8 + 18 * u if f < BUMS else 10 + 22 * weich(f, BUMS, STEHT)
        weg = 0
        if f >= RUECK + 8:                              # die Rückkehrer schieben ihn hinaus
            weg = 48 * ((f - RUECK - 8) / 24) ** 1.2
        if bx - weg > -8:
            baer(bild, bx - weg, 13, f, froh=f < BUMS, schreck=RUECK + 8 <= f)
        stoss(bild, f - BUMS, 19, 8)
        if STEHT <= f < RUECK + 4:
            frage(bild, 40, 1)
    if BUMS <= f < RUECK:                               # alle auf einmal davon
        v = (f - BUMS) * 2.4
        for k, x in enumerate(orte):
            if x + v + 1.5 * k < 72:
                rutscht(bild, x + v + 1.5 * k * min(1, v / 8), f, False, k)
    if f >= RUECK:                                      # und gemeinsam wieder zurück
        p = min(1, (f - RUECK) / 26)
        s = 44 * (1 - p) ** 1.3
        for k, x in enumerate(orte):
            if x + s < 72:
                if p < 1:
                    rutscht(bild, x + s, f, True, k)
                else:
                    pingu(bild, x, 13, f, links=True, froh=True, versatz=5 * k, schal=SCHALS[k])
        stoss(bild, f - RUECK - 8, 41, 8)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)

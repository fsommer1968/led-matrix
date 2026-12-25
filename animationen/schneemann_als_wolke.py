"""Die Sonne scheint, und der Schneemann wird kleiner und kleiner, bis nur noch eine Pfütze mit seinem Hut da ist, und die Maus weint. Da steigt der Dampf nach oben und wird eine Wolke mit demselben Hut und derselben Möhrennase. Sie schneit und schneit, und als unten der Bauch fertig ist, setzt sie sich als Kopf darauf."""
import math

from szene import szene
from _form import anteil
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _rappelkiste import lachsonne
from _setzkasten import herzchen
from _stell import mischen, zu
from _zettelkasten import tropfen_rollt

NAME = "schneemann_als_wolke"
TITEL = "Der Schneemann kommt wieder"
MODELL = "Opus 5.6"

TAG, GRAU_TAG = (64, 136, 226), (74, 104, 172)
SCHNEE, SCHATTEN, WASSER = (244, 248, 255), (178, 198, 244), (40, 104, 220)
KOHLE, MOEHRE, SCHAL, MUND, HUT = (26, 22, 60), (255, 130, 30), (240, 50, 80), (60, 44, 100), (70, 50, 130)
SX = 40
LEIB = (3, 4, 5, 5, 5, 4)                               # halbe Breite vom Schal bis zum Boden
SCHMILZT, KOPF, PFUETZE, STEIGT, WOLKE, SCHNEIT, FERTIG, SITZT, FROH, ENDE = 26, 62, 84, 104, 146, 154, 206, 230, 234, 294


def leib(b, zeilen, schal=True):
    """Die untersten Zeilen vom Bauch; ist er ganz da, trägt er den Schal."""
    n = round(zeilen)
    for k in range(n):
        h = LEIB[5 - k] if n > 5 else min(5, LEIB[5 - k] + (6 - n) // 3)
        b.rechteck(SX - h, 13 - k, 2 * h + 1, 1, SCHAL if k == 5 and schal else SCHNEE)
        if k < 5:
            b.setze(SX + h, 13 - k, SCHATTEN)
    if n >= 5:
        b.setze(SX, 10, KOHLE)
        b.setze(SX, 12, KOHLE)


def kopf(b, unten, hoch, breit, wolkig, f, froh, traurig):
    """Kopf mit Hut: unterste Zeile unten, hoch Zeilen hoch, halbe Breite breit; wolkig 0 bis 1 macht ihn zur Wolke. Hut, Augen, Möhre und Mund gehören dazu."""
    unten, hoch, breit = round(unten), round(hoch), round(breit)
    mitte = unten - hoch / 2 + 0.5
    if wolkig > 0.1:
        for dx, dy, r in ((-6, 0.9, 2.2), (6, 0.9, 2.2), (-3, 0.2, 3.0), (3, 0.2, 3.0), (0, 0.4, 3.2)):
            rr = 1.6 + (r - 1.6) * wolkig
            for py in range(16):
                for px in range(64):
                    if math.hypot(px - SX - dx * wolkig, py - mitte - dy) <= rr + 0.2:
                        b.setze(px, py, SCHNEE)
    for k in range(hoch):
        h = breit - (1 if hoch >= 5 and k in (0, hoch - 1) and wolkig > 0.1 else 0)
        b.rechteck(SX - h, unten - k, 2 * h + 1, 1, SCHNEE)
    oben = unten - hoch + 1
    b.rechteck(SX - 3, oben - 1, 7, 1, HUT)              # der Hut
    b.rechteck(SX - 2, oben - 3, 5, 2, HUT)
    ya = oben + (1 if hoch >= 3 else 0)
    lid = zu(f, 50, 18) or froh and (f // 9) % 2
    for s in (-1, 1):
        b.setze(SX + 2 * s, ya, (160, 172, 216) if lid else KOHLE)
    b.rechteck(SX, min(unten, ya + 1), 4, 1, MOEHRE)
    if hoch >= 5:                                       # Mund: Winkel oben lacht, Winkel unten ist traurig
        b.rechteck(SX - 1, unten - traurig, 3, 1, MUND)
        for s in (-1, 1):
            b.setze(SX + 2 * s, unten - (not traurig), MUND)


def extra(bild, f, leer):
    trueb = wegpunkt(f, ((WOLKE - 20, 0), (SCHNEIT, 1), (FERTIG, 1), (FROH + 10, 0)))
    himmel = mischen(TAG, GRAU_TAG, round(trueb * 4) / 4)
    for b, c in ((bild, himmel), (leer, TAG)):
        b.rechteck(0, 0, 64, 14, c)
        b.rechteck(0, 14, 64, 1, (226, 234, 255))
        b.rechteck(0, 15, 64, 1, (160, 180, 234))
    sy = wegpunkt(f, ((WOLKE - 20, 5), (WOLKE, -8), (FERTIG, -8), (FROH + 6, 5)))
    if sy > -7:
        lachsonne(bild, 8, sy, f)
    froh = f >= FROH
    weint = KOPF - 6 <= f < WOLKE - 6
    # die Pfütze
    w = round(wegpunkt(f, ((SCHMILZT, 0), (PFUETZE, 11), (STEIGT, 11), (WOLKE - 6, 0))))
    if w:
        bild.rechteck(SX - w, 14, 2 * w + 1, 1, WASSER)
        bild.rechteck(SX - w + 2, 15, 2 * w - 3, 1, WASSER)
    if f < STEIGT:                                      # erst schmilzt der Bauch, dann der Kopf
        hb = wegpunkt(f, ((SCHMILZT, 6), (KOPF, 0)))
        hoch = wegpunkt(f, ((KOPF, 5), (PFUETZE, 1)))
        leib(bild, hb)
        kopf(bild, 13 - round(hb), hoch, 3 + (5 - round(hoch)) * 0.5, 0, f, False, f >= SCHMILZT + 12)
        if SCHMILZT <= f < PFUETZE:
            for s in (-1, 1):
                u = (f + 5 * (s > 0)) % 12
                bild.setze(SX + s * 6, 9 + u // 2, WASSER)
    else:
        q = wegpunkt(f, ((STEIGT, 0), (WOLKE, 1)))
        r = wegpunkt(f, ((FERTIG, 0), (SITZT, 1)))
        hb = 6 * anteil(f, SCHNEIT + 8, FERTIG - 2)
        if f >= SCHNEIT:
            leib(bild, hb, f >= SITZT - 4)
        if q < 1:                                       # Dampf
            for k in range(7):
                u = (f * 0.4 + 2.3 * k) % 9
                y = 13 - u
                if y > 13 - 6 * q + 1:
                    bild.rechteck(round(SX - 8 + 2.6 * k), round(y), 2, 1, (206, 226, 255))
        if SCHNEIT <= f < FERTIG:                       # dicke Flocken
            for k in range(10):
                u = (f * 0.5 + 3.1 * k) % 8
                y, x = 8 + u, SX - 7 + (k * 5) % 15
                if y < 14 - round(hb) or abs(x - SX) > 5 and y < 14:
                    bild.setze(x, y, (255, 255, 255))
        wolkig = q * (1 - r)
        unten = 13 - 6 * q if r == 0 else 7
        kopf(bild, unten, 1 + 4 * q, 5 - 2 * q, wolkig, f, froh, False)
    # die Maus
    hop = huepft(f, 2, 9) if froh else 0
    maus(bild, 20, 13 - hop, f, schal=(255, 214, 60), zu_=weint and (f // 20) % 2 == 0)
    if weint:
        tropfen_rollt(bild, 22, 11, f)
    if f >= FROH + 10:
        herzchen(bild, 27, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 212)

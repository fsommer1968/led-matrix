"""Es schneit dicke Flocken, und die Maus sitzt im Schnee und wird immer weißer. Da kommt das Eichhörnchen und hält seinen großen buschigen Schwanz über sie wie einen Schirm. Oben türmt sich der Schnee, und darunter sitzen sie trocken und warm nebeneinander."""
import math

from szene import szene
from _form import anteil, mal, strich
from _gestalten import huepft, maus
from _krabbelkiste import eichhoernchen
from _krimskrams import wegpunkt
from _raffen import gerafft
from _rumpelkammer import maus_verschneit
from _setzkasten import SCHATTEN, SCHNEE, herzchen
from _stell import zu

NAME = "schwanz_als_schirm"
TITEL = "Ein Schirm aus Schwanz"
MODELL = "Opus 5.6"

HIMMEL, FLOCKE = (36, 62, 142), (250, 252, 255)
ROT, ROT_H = (214, 92, 34), (250, 140, 60)
#        Eichhörnchen ohne Schwanz, schaut nach links
LEIB = [".o.o..", "oooo..", "okooo.", "oooooo", ".wwooo", "wwwooo", ".wwooo", ".oo.oo"]
LF = {"o": (240, 128, 48), "w": (255, 226, 190), "k": (24, 12, 30)}
MX, EX = 24, 37                                         # Maus und Eichhörnchen
KOMMT, DA, HEBT, DRUEBER, SCHUETTELT, FROH, ENDE = 74, 112, 120, 146, 156, 190, 280


def schwanz(b, p, f):
    """Der Schwanz steigt hinter dem Rücken auf und legt sich über beide; p = 0 bis 1."""
    wippt = round(0.6 * math.sin(f / 13)) if p >= 1 else 0
    bogen = [(EX + 4, 12), (EX + 7, 9), (EX + 8, 6), (EX + 6, 4), (EX + 1, 3 + wippt), (EX - 6, 3 + wippt), (EX - 13, 3 + wippt), (EX - 19, 4 + wippt), (EX - 21, 5 + wippt)]
    n = 2 + p * (len(bogen) - 3)
    teil = bogen[:int(n) + 1]
    if int(n) + 1 < len(bogen):
        (x0, y0), (x1, y1) = bogen[int(n)], bogen[int(n) + 1]
        q = n - int(n)
        teil.append((x0 + (x1 - x0) * q, y0 + (y1 - y0) * q))
    strich(b, [(x - 1, y - 1) for x, y in teil], ROT, 4)
    strich(b, [(x, y) for x, y in teil[1:]], ROT_H, 1)
    for k, (x, y) in enumerate(teil[2:]):               # struppige Haare am Rand
        b.setze(x - 1, y + 3, ROT)
        b.setze(x + 3, y + 3, ROT)
    x, y = teil[-1]                                     # das Ende ist besonders buschig
    b.rechteck(round(x) - 2, round(y) - 1, 5, 4, ROT)
    b.rechteck(round(x) - 1, round(y) - 2, 3, 6, ROT)
    return wippt


def extra(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
    p = anteil(f, HEBT, DRUEBER)
    dach = f >= HEBT
    ende = EX + 8 - 30 * p                              # so weit nach links reicht das Dach schon
    # die Flocken, unter dem Dach fallen keine
    for k in range(16):
        y = (f * 0.42 + 5.3 * k) % 16 - 1
        x = (k * 19 + 7 * (k % 4)) % 64 + (f // 12 + k) % 2
        if y < 14 and not (dach and ende - 1 <= x <= EX + 9 and y > 1):
            bild.setze(x, y, FLOCKE)
    froh = f >= FROH
    if HEBT <= f:
        w = schwanz(bild, p, f)
        if p >= 1:                                      # oben türmt sich der Schnee
            n = round(2 * anteil(f, DRUEBER + 6, ENDE - 70))
            for k in range(n):
                x0, x1 = ((17, 42), (20, 40), (24, 37))[k]
                y = 1 - k + w
                if y >= 0:
                    bild.rechteck(x0, y, x1 - x0, 1, FLOCKE)
    # das Eichhörnchen
    hop = huepft(f, 1, 10) if froh else 0
    if f < HEBT and f >= KOMMT:
        x = wegpunkt(f, ((KOMMT, 72), (DA, EX + 2)))
        eichhoernchen(bild, x, 13 - (abs(round(2 * math.sin(f * math.pi / 8))) if f < DA else 0), f, links=True)
    elif f >= HEBT:
        z = list(LEIB)
        if zu(f, 48, 14):
            z[2] = "obooo."
        mal(bild, EX, 13 - hop, z, {**LF, "b": (140, 66, 40)})
    # die Maus wird weiß, unter dem Dach schüttelt sie sich
    voll = anteil(f, 14, 70)
    if f < SCHUETTELT:
        zittert = (f // 2) % 2 if 40 < f < DA else 0
        if voll >= 1:
            maus_verschneit(bild, MX + zittert, 13, f)
            bild.rechteck(MX - 4 + zittert, 13, 8, 1, FLOCKE)
            bild.rechteck(MX - 1 + zittert, 8, 3, 1, FLOCKE)
        else:
            maus(bild, MX + zittert, 13, f, schal=(90, 200, 255))
            if voll > 0.3:
                bild.rechteck(MX - 2 + zittert, 9, 3, 1, FLOCKE)
            if voll > 0.55:
                bild.rechteck(MX - 2 + zittert, 10, 3, 1, FLOCKE)
                bild.rechteck(MX - 4, 13, 2, 1, FLOCKE)
            if voll > 0.8:
                bild.rechteck(MX - 3 + zittert, 11, 3, 2, FLOCKE)
    else:
        u = f - SCHUETTELT
        maus(bild, MX + ((u // 2) % 2 if u < 14 else 0) + round(wegpunkt(f, ((FROH - 14, 0), (FROH, 5)))), 13 - hop, f, schal=(90, 200, 255))
        if u < 14:
            for k in range(6):
                s = -1 if k % 2 else 1
                bild.setze(MX + s * (4 + u * (0.25 + 0.1 * k)), 10 + (k * 5) % 7 // 2 - 2 * (u < 7) + u // 5, FLOCKE)
    if f >= FROH + 10:
        herzchen(bild, 10, 4 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 205)
